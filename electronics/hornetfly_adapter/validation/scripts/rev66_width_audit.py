"""Reconcile KiCad width markers with track geometry and named custom rules."""
import collections
import csv
import json
from pathlib import Path
import re
import sys
import pcbnew as k

HOLD = set('VBAT_RAW CELL_MID PACK_FET_SRC FC_SW_VBAT VBAT_PROTECTED VBAT_SERVO_PROTECTED VBAT_FUSED PACK_GATE PACK_EN PACK_G_Q11 PACK_G_Q13 PACK_VCAP'.split())
def subsystem(name):
    for fragment, region in (
        ('BEC_', 'Regulation'), ('SERVO', 'Servo distribution'), ('LIDAR', 'SPI peripherals'),
        ('SPI', 'SPI peripherals'), ('RADAR', 'Radar'), ('PERIPH', 'Switched distribution'),
        ('ASPD', 'Airspeed'), ('LTE', 'LTE interfaces'), ('OP_5V', 'Orange Pi power'),
        ('I2C', 'I²C peripherals'), ('I2S', 'Digital audio'), ('UART', 'UART / GPIO'),
        ('SLEEP', 'Standby'), ('FC_', 'Flight-controller interfaces')):
        if fragment in name:
            return region
    return 'Input protection' if name in HOLD else 'Auxiliary'
def evaluate(pcb, project):
    board = k.LoadBoard(str(pcb))
    cfg = json.loads(project.read_text())
    assignments = collections.defaultdict(set)
    for row in cfg['net_settings']['netclass_patterns']:
        assignments[row['pattern']].add(row['netclass'])
    rules = []
    for block in project.with_suffix('.kicad_dru').read_text().split('(rule ')[1:]:
        cls = re.search(r"hasNetclass\('([^']+)'\)", block)
        limit = re.search(r'constraint track_width \(min ([0-9.]+)mm\)', block)
        if cls and limit:
            rules.append((re.search(r'^"([^"]+)"', block)[1], cls[1],
                          re.findall(r"A.Layer == '([^']+)'", block), float(limit[1])))
    pads = collections.defaultdict(list)
    for fp in board.GetFootprints():
        for pad in fp.Pads():
            p = pad.GetPosition()
            pads[pad.GetNetname()].append((pad.GetNetname(), fp.GetReference(), pad.GetNumber(), p.x,p.y))
    rows = []
    for item in board.GetTracks():
        if isinstance(item,k.PCB_VIA):
            continue
        net = item.GetNetname()
        layer = board.GetLayerName(item.GetLayer())
        classes = assignments.get(net,set())
        minimum, rule = cfg['board']['design_settings']['rules']['min_track_width'], 'Board setup minimum'
        for title,cls,layers,value in rules:
            if cls in classes and (not layers or layer in layers):
                rule, minimum = title,value
        if item.GetWidth() >= k.FromMM(minimum):
            continue
        a,b = item.GetStart(),item.GetEnd()
        near = set()
        for endpoint in (a,b):
            choices = pads[net]
            if choices:
                _,ref,num,_,_ = min(choices,key=lambda p:(p[3]-endpoint.x)**2+(p[4]-endpoint.y)**2)
                near.add(f'{ref}.{num}')
        rows.append(dict(net=net,net_classes='; '.join(sorted(classes)) or 'Default',layer=layer,
                         actual_mm=k.ToMM(item.GetWidth()),required_mm=minimum,rule=rule,
                         start_x_mm=k.ToMM(a.x),start_y_mm=k.ToMM(a.y),
                         end_x_mm=k.ToMM(b.x),end_y_mm=k.ToMM(b.y),uuid=item.m_Uuid.AsString(),
                         nearest_same_net_pads='; '.join(sorted(near)),
                         net_pad_membership='; '.join(sorted({f'{p[1]}.{p[2]}' for p in pads[net]})),
                         subsystem=subsystem(net),held=net in HOLD,
                         independent='Held pending engineering' if net in HOLD else
                         'Review native copper clearance and package escape; current qualification separate'))
    return rows
if __name__ == '__main__':
    pcb,project,out = map(Path,sys.argv[1:4])
    rows = evaluate(pcb.resolve(),project)
    native = json.loads((out/'drc.json').read_text())
    markers = {x['items'][0]['uuid']:x['description'] for x in native['violations'] if x['type']=='track_width'}
    for row in rows:
        row['native_marker'] = markers.get(row['uuid'],'')
        if row['native_marker']:
            limits = re.search(r'min width ([0-9.]+) mm; actual ([0-9.]+) mm',row['native_marker'])
            assert limits and abs(float(limits[1])-row['required_mm'])<.0001 and abs(float(limits[2])-row['actual_mm'])<.0001,row
    missing = sorted(set(markers)-{r['uuid'] for r in rows})
    assert not missing,missing
    with (out/'track_widths.csv').open('w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames='net net_classes layer actual_mm required_mm rule start_x_mm start_y_mm end_x_mm end_y_mm uuid nearest_same_net_pads net_pad_membership subsystem held independent native_marker'.split(),lineterminator='\n')
        writer.writeheader()
        writer.writerows(sorted(rows,key=lambda r:(r['net'],r['layer'],r['uuid'])))
    grouped = collections.Counter((x['net'],x['layer'],x['subsystem'],x['rule']) for x in rows)
    with (out/'track_width_groups.csv').open('w',newline='') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow(['net','layer','subsystem','rule','undersized segments'])
        for key,count in sorted(grouped.items()):
            writer.writerow([*key,count])
    print(f'{len(rows)} source segments, {len(markers)} native markers, {len(rows)-len(markers)} additional source rows')
