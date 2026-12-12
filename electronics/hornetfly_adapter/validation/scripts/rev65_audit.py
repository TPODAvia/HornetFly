"""Write native DRC attribution and missing-connection inventories."""
import csv
import json
from pathlib import Path
import re
import sys
import subprocess
import tempfile
import pcbnew as k

root = Path(__file__).resolve().parents[2]
out = root / 'validation/current/rev65'
stage = sys.argv[1]
pcb_path = root / 'hardware/HornetFly_Adapter.kicad_pcb'
if stage == 'baseline':
    with tempfile.TemporaryDirectory() as work:
        source = Path(work) / pcb_path.name
        source.write_bytes(subprocess.check_output(
            ['git','show','68fdadc5c555261a1eb0a98bd7bf2b55dbba2e5d:hardware/HornetFly_Adapter.kicad_pcb'],
            cwd=root))
        board = k.LoadBoard(str(source))
else:
    board = k.LoadBoard(str(pcb_path))
data = json.loads((out / stage / 'drc.json').read_text())
old = json.loads((root / 'validation/current/rev64/baseline_drc.json').read_text())
held = set('VBAT_RAW CELL_MID PACK_FET_SRC FC_SW_VBAT VBAT_PROTECTED VBAT_SERVO_PROTECTED VBAT_FUSED PACK_GATE PACK_EN PACK_G_Q11 PACK_G_Q13 PACK_VCAP'.split())
by_id = {}
pads_by_net = {}
ref_layers = {}
for fp in board.GetFootprints():
    ref_layers[fp.GetReference()] = board.GetLayerName(fp.GetLayer())
    by_id[fp.m_Uuid.AsString()] = (fp.GetReference(), '', board.GetLayerName(fp.GetLayer()))
    for pad in fp.Pads():
        point = pad.GetPosition()
        pads_by_net.setdefault(pad.GetNetname(), []).append((k.ToMM(point.x), k.ToMM(point.y),
                                                            f'{fp.GetReference()}.{pad.GetNumber()}'))
        by_id[pad.m_Uuid.AsString()] = (f'{fp.GetReference()}.{pad.GetNumber()}', pad.GetNetname(),
                                      '+'.join(board.GetLayerName(layer) for layer in pad.GetLayerSet().CuStack()))
def objects(item):
    if item['uuid'] in by_id:
        return by_id[item['uuid']]
    desc = item['description']
    net = re.search(r'(?:Via|Track) \[([^]]+)\]', desc)
    layer = re.search(r' on ([^,]+)', desc)
    name = net[1] if net else ''
    candidates = pads_by_net.get(name, ()) if net else ()
    x,y = item['pos']['x'],item['pos']['y']
    near = min(candidates, key=lambda p:(p[0]-x)**2+(p[1]-y)**2)[2] if candidates else ''
    if desc.startswith('Reference field of '):
        near = desc.rsplit(' ',1)[-1]
    return (f'Near {near}' if near and net else near, name,
            layer[1] if layer else ('through copper' if desc.startswith('Via') else ref_layers.get(near,'')))
def stable(row):
    return row['type'], tuple(sorted((i['description'].split(', length')[0],
                   round(i['pos']['x'], 3), round(i['pos']['y'], 3)) for i in row['items']))
def ids(row):
    return row['type'], tuple(sorted(i['uuid'] for i in row['items']))
old_ids = {ids(r) for r in old['violations']}
old_geo = {stable(r) for r in old['violations']}
causes = {
 'track_width':'Copper segment below applicable width. Escape, fanout or distribution geometry requires review.',
 'courtyards_overlap':'Two native courtyards intersect. Verify hardware envelope against component solid and solder geometry.',
 'lib_footprint_mismatch':'Placed geometry or properties differ from footprint library. Compare instance to controlled land pattern.',
 'text_height':'Native text is below configured minimum. Check available screen printing area.',
 'track_dangling':'Track endpoint lacks a native connection. Determine whether it is part of an unfinished path before trimming.',
 'via_dangling':'Via lacks connections on separate copper layers. Check zone effects before removing.',
}
def subsystem(net):
    if net in held:
        return 'Held power and gate control'
    for needles, label in [
        (('SPI','LIDAR'),'SPI / LiDAR'), (('I2C','ASPD'),'I²C / airspeed'),
        (('I2S',),'I²S audio'), (('UART','FC_TX','FC_RX','LTE'),'UART / module service'),
        (('PWM','SERVO'),'Servo distribution/control'), (('SLEEP',),'Standby control'),
        (('BQ_','PACK_','CELL','EF_'),'Protection sense/control'), (('RADAR',),'Radar interface')]:
        if any(s in net for s in needles):
            return label
    return 'Peripheral power / GPIO'
def details(row):
    found = [objects(i) for i in row['items']]
    return ['; '.join(dict.fromkeys(x for x in col if x)) for col in zip(*found)]
def endpoints(row):
    return ' | '.join(f"{i['description']} @ ({i['pos']['x']}, {i['pos']['y']}) mm [{i['uuid']}]" for i in row['items'])
def writer(filename):
    return (out / stage / filename).open('w', newline='')
with writer('categorized_drc.csv') as file:
    rows=csv.writer(file, lineterminator='\n')
    rows.writerow(['severity','type','components','nets','layers','objects and locations','native detail','cause / review',
                   'Rev63 match','Rev64 provenance','held power dependency'])
    for row in data['violations']:
        ref, net, layer = details(row)
        match = 'Identity' if ids(row) in old_ids else 'Geometry' if stable(row) in old_geo else 'Unmatched'
        provenance = 'Present in Rev63' if match != 'Unmatched' else (
            'First observed in Rev64 or geometry replaced' if stage == 'baseline' else 'No direct Rev63 match')
        dep = 'Yes' if held.intersection(net.split('; ')) else (
            'Sizing requires operating load; geometric cleanup can be independent' if row['type']=='track_width' else 'No direct dependency')
        rows.writerow([row['severity'],row['type'],ref,net,layer,endpoints(row),row['description'],
                       causes.get(row['type'],'Inspect implicated native geometry'),match,provenance,dep])
def disposition(net):
    if net in held:
        return 'Held pending load, fault, thermal and geometry review'
    if stage == 'baseline':
        return 'Unfinished native copper path. Assess local routing constraints independently.'
    if net == 'OP_I2C0_SCL':
        return 'Trial internal shortcut violated H5 chassis-only rule. Outer-layer trial did not close the gap.'
    if net == 'OP_I2C0_SDA':
        return 'Outer-layer retry did not close the XM125 area gap.'
    if net == 'V_SERVO':
        return 'No accepted closure at applicable power constraints. Load/copper review and local layout remain open.'
    if subsystem(net) == 'Protection sense/control':
        return 'Constrained attempt left a gap. Review protection timing and placement before changing adjacent power copper.'
    if subsystem(net) == 'Standby control':
        return 'Constrained attempt left a gap. Preserve bench enable and existing power-stage inhibit.'
    return 'Constrained attempt left a gap. Needs local channel, escape or via relocation review.'
with writer('unconnected.csv') as file:
    rows=csv.writer(file, lineterminator='\n')
    rows.writerow(['net','subsystem','native endpoints','disposition'])
    for row in data['unconnected_items']:
        _,net,_=details(row)
        rows.writerow([net,subsystem(net),endpoints(row),disposition(net)])
