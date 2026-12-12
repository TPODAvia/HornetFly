"""Export every native ratline and the physical net terminals it represents."""
import csv
import json
from pathlib import Path
import re
import sys
import pcbnew as k
from rev66_width_audit import HOLD, subsystem

pcb, stage=map(Path,sys.argv[1:3])
b=k.LoadBoard(str(pcb.resolve()))
r=json.loads((stage/'drc.json').read_text())
members={}
for f in b.GetFootprints():
    for pad in f.Pads():
        members.setdefault(pad.GetNetname(),[]).append(f'{f.GetReference()}.{pad.GetNumber()}')
with (stage/'unconnected.csv').open('w',newline='') as stream:
    w=csv.writer(stream,lineterminator='\n')
    w.writerow(['net','region','endpoint A','endpoint B','source and destination terminals','electrical constraints',
                'candidate regions','mechanical constraints','disposition'])
    for row in r['unconnected_items']:
        a,c=row['items'][:2]
        net=re.search(r'\[([^]]+)\]',a['description'])[1]
        region=subsystem(net)
        hashold=net in HOLD
        constraints='Existing review width; current and fault envelope open' if hashold else '0.20 mm global minimum and applicable class rule; preserve polarity and reference path'
        if net.startswith(('SPI','LIDAR_CS')):
            constraints+='; preserve shared branches and check edge rate and MISO ownership'
        if net.startswith('OP_I2C'):
            constraints+='; preserve pull-up domain and powered-off isolation'
        if hashold:
            why='Engineering hold: load, fault energy, thermal ceiling, interconnect and protection validation'
        elif net.startswith('OP_I2C'):
            why='Shared-bus reconstruction incurred additional opens. H5 and sensor escape alternatives need relocation or a different layer path.'
        elif net.startswith(('SPI','LIDAR_CS')):
            why='Shared-bus replacement regressed branches. Retained validated branches; local congested escape remains.'
        elif net=='FC_RX5':
            why='Direct reconnect violated a circular Edge.Cuts clearance; clearance-aware alternate did not close the gap.'
        elif 'EF_' in net or net.startswith(('CELL','PACK','BQ_')):
            why='Open protection support path. Review local fanout without modifying held copper, timing or population.'
        else:
            why='Existing native gap; reconstruction or local clearance screening did not produce a verified closure.'
        def endpoint(item):
            return f"{item['description']} @ ({item['pos']['x']}, {item['pos']['y']}) mm [{item['uuid']}]"
        w.writerow([net,region,endpoint(a),endpoint(c),', '.join(sorted(set(members.get(net,[])))),constraints,
                    'Reserved power corridor; review alternative qualified interconnect' if hashold else 'Outer escapes to In3.Cu or clear In2.Cu areas. Preserve In4.Cu GND and In1.Cu restrictions',
                    'Preserve mounting/duct/aperture keepouts, connector access and midpoint corridor',why])
