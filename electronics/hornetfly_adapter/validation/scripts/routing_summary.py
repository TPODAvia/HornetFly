"""Generate native geometry and diagnostic deltas for the selected Rev64 checkpoint."""
import collections
import csv
import json
from pathlib import Path
import subprocess
import tempfile
import pcbnew as k

root = Path(__file__).resolve().parents[2]
readouts = root / 'validation/current/rev64'
source = root / 'hardware/HornetFly_Adapter.kicad_pcb'
baseline_blob = subprocess.check_output(
    ['git', 'show', 'rev63-baseline:hardware/HornetFly_Adapter.kicad_pcb'], cwd=root)
with tempfile.TemporaryDirectory() as work:
    initial = Path(work) / source.name
    initial.write_bytes(baseline_blob)
    before, after = [k.LoadBoard(str(p)) for p in (initial, source)]

def position(point):
    return [k.ToMM(point.x), k.ToMM(point.y)]

def footprint_map(board):
    return {f.GetReference(): f for f in board.GetFootprints()}

def diagnostic(name):
    report = json.loads((readouts / name).read_text())
    return {
        'severity_counts': dict(collections.Counter(row['severity'] for row in report['violations'])),
        'unconnected_items': len(report['unconnected_items']),
        'unconnected_by_net': dict(collections.Counter(
            row['items'][0]['description'].split('[', 1)[-1].split(']', 1)[0]
            for row in report['unconnected_items'])),
        'parity': len(report['schematic_parity']),
        'violations': dict(collections.Counter(
            f"{row['severity']}/{row['type']}" for row in report['violations']))
    }

def geometry(board):
    tracks = list(board.GetTracks())
    seg = [t for t in tracks if not isinstance(t, k.PCB_VIA)]
    layers = collections.Counter()
    for t in seg:
        layers[board.GetLayerName(t.GetLayer())] += 1
    zones = []
    for z in board.Zones():
        if z.GetIsRuleArea():
            continue
        cu = z.GetFilledPolysList(z.GetLayer())
        zones.append({'name': z.GetZoneName(), 'net': z.GetNetname(),
                      'area_mm2': round(cu.Area()/1e12, 3), 'polygons': cu.OutlineCount()})
    monitored = ('VBAT_RAW', 'CELL_MID', 'PACK_FET_SRC', 'FC_SW_VBAT', 'VBAT_PROTECTED',
                 'VBAT_SERVO_PROTECTED', 'VBAT_FUSED', 'BEC_5V', 'V_SERVO', 'OP_5V',
                 'OP_5V_SENSED', 'V_LTE', 'V_LTE_SENSED', 'V_RADAR', 'RADAR_1V8',
                 'V_LIDAR', 'ASPD_SUPPLY', 'PERIPH_5V', 'PERIPH_3V3', 'GND', 'CHASSIS_GND')
    power = {}
    for net in monitored:
        conductors = [item for item in seg if item.GetNetname() == net]
        widths = [k.ToMM(item.GetWidth()) for item in conductors]
        power[net] = {
            'segment_count': len(conductors),
            'segment_sum_mm': round(sum(k.ToMM(item.GetLength()) for item in conductors), 3),
            'width_mm_minimum': min(widths, default=None),
            'width_mm_maximum': max(widths, default=None),
            'via_count': sum(isinstance(item, k.PCB_VIA) and item.GetNetname() == net for item in tracks)
        }
    edge_bounds = board.GetBoardEdgesBoundingBox()
    return {
        'dimensions_mm': [round(k.ToMM(edge_bounds.GetWidth()), 3), round(k.ToMM(edge_bounds.GetHeight()), 3)],
        'footprints': len(footprint_map(board)),
        'nets': len(board.GetNetInfo().NetsByNetcode()) - 1,
        'signal_layers': board.GetCopperLayerCount(),
        'traces': len(seg), 'vias': len(tracks) - len(seg),
        'track_length_mm': round(sum(k.ToMM(s.GetLength()) for s in seg), 3),
        'track_counts_by_layer': dict(layers),
        'fills': zones,
        'power_copper_inventory': power,
        'USB_segment_sum_mm': {n: round(sum(k.ToMM(s.GetLength()) for s in seg if s.GetNetname() == n), 3)
                               for n in ('FC_USB_DP', 'FC_USB_DM')},
    }

def edges(board):
    return sorted((d.m_Uuid.AsString(), d.GetShapeStr(), tuple(position(d.GetStart())),
                   tuple(position(d.GetEnd())), tuple(position(d.GetArcMid())) if d.GetShape()==k.SHAPE_T_ARC else ())
                  for d in board.GetDrawings() if isinstance(d, k.PCB_SHAPE) and
                  d.GetLayer() == k.Edge_Cuts)

old_footprints, new_footprints = map(footprint_map, (before, after))
def placement(f):
    return (*position(f.GetPosition()), f.GetOrientationDegrees(), f.GetLayer())
moves = [r for r in sorted(old_footprints) if placement(old_footprints[r]) != placement(new_footprints[r])]
pop = [r for r in old_footprints if (old_footprints[r].GetAttributes() ^ new_footprints[r].GetAttributes()) & k.FP_DNP]
assert edges(before) == edges(after) and not pop
assert not any(r.startswith(('H', 'J', 'MECH')) for r in moves)

with (readouts/'placement_changes.csv').open('w', newline='') as out:
    table = csv.writer(out, lineterminator="\n")
    table.writerow(['Reference','Old X','Old Y','Old angle','Old layer','New X','New Y','New angle','New layer'])
    for ref in moves:
        table.writerow([ref, *placement(old_footprints[ref]), *placement(new_footprints[ref])])
def model_pad_map(board):
    return {f.GetReference(): sorted((p.GetNumber(), tuple(position(p.GetPosition())), tuple(position(p.GetSize())),
                                     tuple(position(p.GetDrillSize()))) for p in f.Pads())
            for f in board.GetFootprints()}
assert model_pad_map(before) == model_pad_map(after)
def vectors(r):
    return r.x,r.y,r.z
def models(board):
    return {f.GetReference(): [(m.m_Filename,vectors(m.m_Offset),vectors(m.m_Rotation),vectors(m.m_Scale),m.m_Show)
                               for m in f.Models()] for f in board.GetFootprints()}
assert models(before)==models(after)
def connector_map(footprints):
    return {f.GetReference(): sorted((p.GetNumber(), p.GetNetname()) for p in f.Pads())
            for f in footprints.values() if f.GetReference().startswith(('J', 'H'))}
assert connector_map(old_footprints) == connector_map(new_footprints)
model_root = source.parent
missing_models = sorted({entry[0] for entries in models(after).values()
                         for entry in entries if entry[0].startswith(r'${KIPRJMOD}/')
                         and not (model_root / entry[0].split('/', 1)[1]).exists()})
dispositions = {
    'track_width': 'Open: meet the native width rule or substantiate an exact pad escape after stackup confirmation',
    'courtyards_overlap': 'Open: validate the footprint courtyard against the actual mounted assembly',
    'lib_footprint_mismatch': 'Open: check the instance against the controlled land pattern and documented overrides',
    'text_height': 'Open: establish readability and a supported screen-stroke process for this label',
    'track_dangling': 'Open: finish routing or remove the stub and revalidate connectivity after zone refill',
    'via_dangling': 'Open: finish the transition or remove it and revalidate connectivity after zone refill',
    'unconnected_items': 'Open: complete the circuit within the applicable power and hardware constraints',
}
report=json.loads((readouts/'drc.json').read_text())
with (readouts/'drc_findings.csv').open('w',newline='') as stream:
    writer=csv.writer(stream, lineterminator="\n")
    writer.writerow(['Severity','KiCad rule','Description','Affected objects and coordinates','Disposition'])
    for item in report['violations']+report['unconnected_items']+report['schematic_parity']:
        affected=' | '.join(f"{e['description']} ({e['pos']['x']}, {e['pos']['y']})" for e in item['items'])
        writer.writerow([item['severity'],item['type'],item['description'],affected,dispositions.get(item['type'],'Open: engineering review required')])
summary = {'baseline': geometry(before), 'Rev64': geometry(after), 'placement_changes': moves,
           'population_changes': pop, 'edge_cuts_match': True, 'native_pad_geometry_match': True,
           'connector_and_mount_net_map_match': True, 'missing_project_model_paths': missing_models,
           'baseline_native': diagnostic('baseline_drc.json'), 'final_native': diagnostic('drc.json')}
for stage, name in [('baseline', 'baseline_erc.json'), ('final', 'erc.json')]:
    path = readouts / name
    if path.exists():
        erc = json.loads(path.read_text())
        summary[f'{stage}_erc'] = dict(collections.Counter(
            row['severity'] for sheet in erc['sheets'] for row in sheet['violations']))
(readouts/'routing_summary.json').write_text(json.dumps(summary, indent=2)+'\n')

with (root/'docs/hardware/connector_pinout.csv').open('w', newline='') as out:
    table = csv.writer(out, lineterminator="\n")
    table.writerow(['Reference','Side','Footprint value','Pad','PCB net','Footprint origin X (mm)','Footprint origin Y (mm)'])
    for ref in sorted((r for r in new_footprints if r.startswith('J') and r[1:].isdigit()), key=lambda r:int(r[1:])):
        p = new_footprints[ref]
        for pad in sorted(p.Pads(), key=lambda q:(not q.GetNumber().isdigit(),
                         int(q.GetNumber()) if q.GetNumber().isdigit() else q.GetNumber())):
            table.writerow([ref, after.GetLayerName(p.GetLayer()), p.GetValue(), pad.GetNumber(),
                            pad.GetNetname(), *position(p.GetPosition())])
