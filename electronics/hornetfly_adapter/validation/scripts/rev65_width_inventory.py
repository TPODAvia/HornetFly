"""Count segments against the explicit Rev64 width rules beyond the native report limit."""
from collections import Counter
import json
from pathlib import Path
import sys
import pcbnew as k

path=Path(sys.argv[1]).resolve()
project=json.loads(Path(sys.argv[2]).read_text())
board=k.LoadBoard(str(path))
widths={
    'Battery Power':(1.30,2.60),'Main Power':(.75,1.50),
    'Servo Power':(.35,.70),'LTE Power':(.35,.70),'Orange Pi Power':(.40,.75),
    'Sensor Power':(.25,.25),'Propulsion Review':(4.,8.),'Switched 5V':(.75,1.50),
    'Switched 3V3':(.30,.30),'Airspeed Power':(.25,.40),
}
assigned={r['pattern']:r['netclass'] for r in project['net_settings']['netclass_patterns']}
counts=Counter()
for track in board.GetTracks():
    if isinstance(track,k.PCB_VIA):
        continue
    layer=track.GetLayer()
    if layer==k.In1_Cu:
        continue
    net=track.GetNetname()
    required=widths.get(assigned.get(net),(.20,.20))[layer==k.In2_Cu]
    if track.GetWidth()<k.FromMM(required):
        counts[net]+=1
print(json.dumps({'total':counts.total(),'by_net':dict(counts.most_common())},indent=2))
