"""Draw annotated track maps from native boards and width inventory UUIDs."""
import csv
from html import escape
from pathlib import Path
import sys
import pcbnew as k

pcb, inventory, output=map(Path,sys.argv[1:4])
b=k.LoadBoard(str(pcb.resolve()))
bad={r['uuid'] for r in csv.DictReader(inventory.open())}
colors={k.F_Cu:'#b74b4d',k.In1_Cu:'#599055',k.In2_Cu:'#946d27',k.B_Cu:'#326ea1'}
regions=[
    ('Flight-controller interfaces','J5',7,8),
    ('Orange Pi GPIO breakout','J4',67,61),
    ('SPI peripherals','J9',119,62),
    ('Shared I²C','U14',133,21),
    ('Digital audio','J22',34,6),
    ('LTE interfaces','J25',15,61),
    ('Fan and miscellaneous GPIO','J1',33,68),
    ('Airspeed sensor','U11',135,10),
    ('Current and temperature monitoring','U17',128,42),
    ('Voltage regulation','U4',85,7),
    ('Input protection and held power','U23',0,48),
]
def pos(v):return k.ToMM(v.x)-91,k.ToMM(v.y)-72
def line(a,b,stroke,width,alpha=1):
    return f'<path d="M {a[0]:.3f} {a[1]:.3f} L {b[0]:.3f} {b[1]:.3f}" stroke="{stroke}" stroke-width="{width}" opacity="{alpha}"/>'
out=['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="760" viewBox="0 0 160 76">',
     '<rect width="160" height="76" fill="#f3f5f6"/>',
     '<rect x="9" y="8" width="113" height="48" rx="3" fill="#ffffff" stroke="#394852" stroke-width=".2"/>',
     '<rect x="55" y="14" width="5" height="36" fill="#a88bad" opacity=".27"/>',
     '<g fill="none" stroke-linecap="round">']
marks=[]
for t in b.GetTracks():
    if isinstance(t,k.PCB_VIA):continue
    a,z=pos(t.GetStart()),pos(t.GetEnd())
    wid=k.ToMM(t.GetWidth())
    out.append(line(a,z,colors.get(t.GetLayer(),'#565656'),max(.10,wid*.42),.50))
    if t.m_Uuid.AsString() in bad: marks.append(line(a,z,'#d72b45',max(.24,wid*.5),.95))
out+=marks+['</g>']
for index,(name,ref,x,y) in enumerate(regions,1):
    a=pos(b.FindFootprintByReference(ref).GetPosition())
    out.extend([line((x+1.6,y-1),a,'#253b4c',.16,.85),
                f'<circle cx="{a[0]}" cy="{a[1]}" r=".52" fill="#253b4c"/>',
                f'<text x="{x}" y="{y}" font-family="sans-serif" font-size="2.05" fill="#122d46">{index}. {escape(name)}</text>'])
out+=['<text x="2" y="74" font-family="sans-serif" font-size="2" fill="#364455">Red highlight: undersized segments • Purple band: midpoint planning corridor on In2.Cu • Layer traces shown together</text>','</svg>']
output.write_text('\n'.join(out)+'\n')
