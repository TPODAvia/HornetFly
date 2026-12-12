import cadquery as c
import pathlib,json,math,argparse

# Standalone design: no PCB or STEP input required. All lengths are mm.
parser=argparse.ArgumentParser(description="Regenerate two independent cooling duct solids")
parser.add_argument("--out",type=pathlib.Path,default=pathlib.Path("generated"))
parser.add_argument("--clearance",type=float,default=0.30,help="Port fit allowance per side (mm)")
args=parser.parse_args()
assert 0.1 <= args.clearance <= 0.8
DATA=pathlib.Path(__file__).with_name("fixed_clearances.json")
relief_data=json.loads(DATA.read_text())
D=args.out; D.mkdir(parents=True,exist_ok=True)
C=args.clearance
records=[]
def bounds(b):return tuple(round(v,3) for v in [b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax])
V=c.Vector
H=[(142,-90.5),(142,-117.5)]
H7=(210,-111)
CASE=[(103,-83),(103,-125),(210,-83),(210,-125)]
CASE_CLEARANCE_RADIUS=3.3
FC=[(x,y) for x in (106.25,131.75) for y in (-90.25,-115.75)]
def box(x0,x1,y0,y1,z0,z1):return c.Solid.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0))
def cyl(x,y,r,z0,z1):return c.Solid.makeCylinder(r,z1-z0,V(x,y,z0))
def cone(x,y,r0,r1,z0,z1):return c.Solid.makeCone(r0,r1,z1-z0,V(x,y,z0))
def rrxy(x0,x1,y0,y1,z0,z1,r):
 return c.Workplane('XY').box(x1-x0,y1-y0,z1-z0,centered=(True,True,False)).edges('|Z').fillet(r).translate(((x0+x1)/2,(y0+y1)/2,z0)).val()
def polyxz(points,y0,y1,r):
 w=c.Wire.makePolygon([V(x,y0,z) for x,z in points]+[V(points[0][0],y0,points[0][1])]);w=w.fillet2D(r,w.Vertices());return c.Solid.extrudeLinear(w,[],V(0,y1-y0,0))
def capsule(a,b,w,z0,z1):
 x,y=a;xx,yy=b;d=math.hypot(xx-x,yy-y);ang=math.degrees(math.atan2(yy-y,xx-x));return c.Workplane('XY').slot2D(d+w,w,ang).extrude(z1-z0).translate(((x+xx)/2,(y+yy)/2,z0)).val()
def loft(sections):
 wires=[]
 for x,y0,y1,z0,z1,r in sections:
  w=c.Wire.makePolygon([V(x,y0,z0),V(x,y1,z0),V(x,y1,z1),V(x,y0,z1),V(x,y0,z0)]);w=w.fillet2D(r,w.Vertices());wires.append(w)
 return c.Solid.makeLoft(wires,False)
def fuse(a,*ss):
 for s in ss:a=a.fuse(s)
 return a.clean()
def report(q,n):print(n,q.isValid(),len(q.Solids()),round(q.Volume(),2),bounds(q.BoundingBox()),flush=True)

# Fixed body clearance envelopes from the existing reference layout. They are
# dimensions, not shape links or external references. Edit fixed_clearances.json
# if the component placement or clearance requirement changes.
def apply_reliefs(q, name):
    tools=[rrxy(x0,x1,y0,y1,z0,z1,r) for _,_,x0,x1,y0,y1,z0,z1,r in relief_data[name]]
    if name=='FC':
        for tool in tools: q=q.cut(tool).clean()
    elif tools: q=q.cut(*tools,tol=1e-5).clean()
    if len(q.Solids())!=1: raise RuntimeError(f'{name} relief fragmented')
    report(q,name+' fixed reliefs')
    return q

# Ports: named connector/plug dimensions, transverse axis centers, insertion
# direction and axial start/end. The cross section is held constant along the
# insertion axis (unlike the Rev59 six-edge rounded clearance boxes).
# Plug body dimensions are SLIM PLUG assumptions, not measured cable models.
# Full size = nominal plus 2*C (both sides). Each port can be edited separately.
PORTS={
 'FC':[
  ('FC USB-C','Y',112.20,10.525,10.0,4.6,-86.8,-70,.65),
  ('FC GPS JST','X',-108.60,10.275,8.0,3.2,135,153,.35),
  ('FC UART1/UART6 JST','X',-108.60,5.725,8.0,3.2,135,153,.35),
  ('FC DJI VTX JST','Y',125.30,10.275,8.0,3.2,-136,-118,.35),
  ('FC UART4 JST','Y',113.50,5.725,6.0,3.2,-88,-72,.35),
  ('FC BOOT tool access','Z',127.70,-93.00,3.4,3.4,10.2,22,1.65),
  ('FC microSD service','Z',127.50,-101.60,6.0,12.0,10.0,22,.55),
  ('OPI microSD slide extension','X',-101.00,-14.02,11.3,1.4,122,142.8,.30),
 ],
 'exhaust':[
  ('OPI USB-C power','Y',149.00,-10.51,10.0,4.6,-86.2,-68,.65),
  ('OPI USB-C DP','Y',163.20,-10.51,10.0,4.6,-86.2,-68,.65),
  ('OPI mini-HDMI','Y',194.00,-10.56,11.8,4.8,-86.2,-68,.65),
  ('OPI LCD FPC latch and ribbon','Z',172.50,-89.00,22.0,4.0,-24,-13.6,.35),
  ('OPI CSI1 FPC latch and ribbon','Z',162.50,-113.10,13.5,4.0,-24,-13.6,.35),
  ('OPI CSI2 FPC latch and ribbon','Z',178.50,-113.10,13.5,4.0,-24,-13.6,.35),
  ('OPI PCIe FPC latch and ribbon','Z',201.50,-99.80,4.0,13.0,-24,-13.6,.35),
  ('OPI fan plug','Z',149.50,-111.00,4.5,3.5,-24,-12.9,.35),
  ('OPI microSD underside service','Z',146.20,-101.00,9.0,11.3,-24,-13.2,.65),
  ('OPI antenna coax access','Z',143.50,-107.70,3.4,3.4,-24,-9.5,1.65),
  ('OPI POWER_ON test pads','Z',144.50,-91.00,3.0,1.8,-24,-13.1,.4),
  ('OPI BOOT test pads','Z',149.50,-89.00,3.0,1.8,-24,-13.1,.4),
  ('OPI microSD slide','X',-101.00,-14.02,11.3,1.4,122,142.8,.30),
 ]}

def port_solid(axis,u,v,w,h,start,end,r):
    w+=2*C; h+=2*C; r=min(r,w/2-.01,h/2-.01)
    q=rrxy(-w/2,w/2,-h/2,h/2,0,end-start,r)
    # rotate local XY cross section into global transverse plane
    if axis=='Z':return q.translate((u,v,start))
    if axis=='Y':return q.rotate((0,0,0),(1,0,0),-90).translate((u,start,v))
    if axis=='X':return q.rotate((0,0,0),(1,1,1),120).translate((start,u,v))
    raise ValueError(axis)

def apply_ports(q,name):
    for port,axis,u,v,w,h,start,end,r in PORTS[name]:
        tool=port_solid(axis,u,v,w,h,start,end,r)
        before=q.Volume(); after=q.cut(tool).clean()
        if not after.isValid() or len(after.Solids())!=1: raise RuntimeError(f'{port}: invalid or fragmented')
        removed=before-after.Volume(); q=after
        print(port,round(removed,3),flush=True)
        records.append(dict(part=name,port=port,axis=axis,center=[u,v],opening_mm=[w+2*C,h+2*C],allowance_per_side_mm=C,axial_extent_mm=[start,end],removed_mm3=round(removed,3)))
    return q

# Nominal insulated wire ODs from existing reference layout, not conductor sizes.
# Group labels are geometric reference names, not verified ESC channel numbering.
WIRE_PORTS = [
    *[(f'M1 phase {i}',(x,-120.0,9.635),(0,-1,0),1.6,8.0) for i,x in enumerate((117.6,114.0,110.4),1)],
    *[(f'M2 phase {i}',(x,-86.0,9.635),(0,1,0),1.6,8.0) for i,x in enumerate((127.7,124.1,120.5),1)],
    *[(f'M3 phase {i}',(136.0,y,9.635),(1,0,0),1.6,10.5) for i,y in enumerate((-94.1,-97.7,-101.3),1)],
    *[(f'M4 phase {i}',(102.0,y,9.635),(-1,0,0),1.6,13.0) for i,y in enumerate((-105.4,-109.0,-112.6),1)],
    ('FC GND lead',(102.1,-94.8,10.435),(-1,0,0),3.2,13.0),
    ('FC VBAT lead',(102.1,-99.7,10.435),(-1,0,0),3.2,13.0),
]
def wire_tool(origin,direction,od,length):
    return c.Solid.makeCylinder(od/2+C,length,V(*origin),V(*direction))
def apply_wire_ports(q):
    for name,origin,direction,od,length in WIRE_PORTS:
        tool=wire_tool(origin,direction,od,length)
        before=q.Volume(); q=q.cut(tool).clean()
        assert q.isValid() and len(q.Solids())==1,name
        removed=before-q.Volume()
        remaining=sum(s.Volume() for s in q.intersect(tool).Solids())
        assert remaining<1e-5,(name,remaining)
        records.append(dict(part='FC',port=name,origin=origin,direction=direction,wire_od_mm=od,bore_mm=od+2*C,length_mm=length,removed_mm3=round(removed,4),obstruction_mm3=remaining))
        print(name,'bore',od+2*C,'removed',round(removed,4),flush=True)
    return q

def export(q,name,anchor):
    report(q,name)
    assert q.isValid() and len(q.Solids())==1
    c.exporters.export(q,str(D/(name+'.step')))
    c.exporters.export(q.translate(tuple(-x for x in anchor)),str(D/('Rev62_'+name+'.step')))
    # BREP is also independent of any upstream reference files.
    q.exportBrep(str(D/(name+'.brep')))
    (D/'port_report.json').write_text(json.dumps(records,indent=2))

outer=polyxz([(91.8,-9.6),(98.2,-16.2),(132.6,-16.2),(132.6,-8.92),(102.4,-8.92),(99.5,-6.8),(99.5,2.8),(106.4,2.8),(106.4,15.6),(98.2,15.6),(91.8,9.2)],-117.8,-87.0,1.9)
inner=polyxz([(93.6,-9),(99,-14.4),(130.8,-14.4),(130.8,-10.65),(101.5,-10.65),(97.7,-7.2),(97.7,4.6),(109,4.6),(109,13.8),(99,13.8),(93.6,8.5)],-116,-88.8,1.1)
a=outer.cut(inner).cut(cyl(119.6,-102.4,10.6,-11.2,-8.7)).clean()
hood=rrxy(100.3,140,-123.2,-82.8,3.55,15.6,3.0)
try:hood=c.Workplane(obj=hood).edges('>Z').fillet(1.25).val()
except Exception as e:print('hood fillet skipped',e)
void=rrxy(101.9,138.2,-121.4,-84.6,2.0,13.8,1.7)
hood=hood.cut(void)
# Controlled upper/lower air inlets replace the open right end.
for yc,w in [(-95.5,15.0),(-117.6,6.0)]:
    for zc,h in [(11.1,2.6),(5.4,2.3)]:
        hood=hood.cut(port_solid('X',yc,zc,w,h,137.6,141,.55)).clean()
a=fuse(a,hood).cut(box(100.05,103.1,-115.8,-89,4.65,13.65)).clean()
a=fuse(a,rrxy(97.9,100.95,-116.1,-88.7,7.18,8.8,.65))
for x,y in FC:
 sy=-122.0 if y<-103 else -84.0
 a=fuse(a,cyl(x,y,3.2,4.4,7.15),cone(x,y,3.7,3.2,3.55,4.4),capsule((x,y),(x,sy),5.0,3.55,5.1))
for x,y in H:
 tx=min(max(x,103),138);ty=-121.9 if y<-103 else -84.1
 a=fuse(a,cyl(x,y,3.25,.04,13.65),cone(x,y,3.25,3.8,13.65,15.6),capsule((x,y),(tx,ty),5.3,12.0,15.25))
for x,y in H+FC:a=a.cut(cyl(x,y,1.65,-17,17))
for x,y in FC:a=a.cut(cyl(x,y,3.65,12.75,16))
# Unfastened nose rests take compression without occupying a case bolt hole.
for y in (-92,-110):
 a=fuse(a,capsule((98.4,y),(101.5,y),3.2,.05,3.8))
a=apply_reliefs(a,'FC'); a=apply_ports(a,'FC')
for x,y in CASE:a=a.cut(cyl(x,y,CASE_CLEARANCE_RADIUS,-25,25)).clean()
a=apply_wire_ports(a)
export(a,'FC_Holder_Suction_Duct',(142,-90.5,0))

outer_sections=[(134.3,-113.5,-90.2,-11.0,-3.3,1.5),(137,-116.7,-87.6,-14.35,-3.0,2.0),(141,-119.5,-82.5,-17.35,-2.05,2.2),(149,-120.0,-81.9,-17.7,-2.0,2.4),(174,-120.0,-81.9,-17.6,-2.0,2.4),(202,-119.9,-82.0,-17.6,-2.0,2.4),(208,-118.8,-83.0,-17.25,-2.3,2.2)]
inner_sections=[(133.9,-111.7,-92.0,-9.2,-4.95,.65),(137,-114.9,-89.4,-12.55,-4.7,1.1),(141,-117.7,-84.3,-15.55,1.0,1.3),(149,-118.2,-83.7,-15.9,1.0,1.5),(174,-118.2,-83.7,-15.8,1.0,1.5),(202,-118.1,-83.8,-15.8,1.0,1.5),(208.4,-117.0,-84.8,-15.45,1.0,1.3)]
b=loft(outer_sections[:4]).fuse(loft(outer_sections[3:])).clean();b=b.cut(loft(inner_sections[:4]).fuse(loft(inner_sections[3:])).clean()).clean()
# Two center bosses share the FC holder screws, one isolated tail boss
# supports the exhaust without touching the chassis holes.
for x,y in H:
 target=(x,-83.3 if y>-103 else -118.5)
 b=fuse(b,cyl(x,y,3.25,-5.7,-1.64),capsule((x,y),target,5.0,-5.8,-3.9))
 b=b.cut(cyl(x,y,1.65,-19,0))
x,y=H7
b=fuse(b,cyl(x,y,3.0,-17.25,-1.64),capsule((205.8,y),(x,y),5.0,-17.25,-15.65))
b=b.cut(cyl(x,y,1.65,-20,1)).clean()
for y in [-108.7,-96.8]:b=fuse(b,capsule((151,y),(194,y),1.6,-16.1,-15.45))
b=apply_reliefs(b,'exhaust'); b=apply_ports(b,'exhaust')
for x,y in CASE:b=b.cut(cyl(x,y,CASE_CLEARANCE_RADIUS,-25,25)).clean()
export(b,'OrangePi_Exhaust_Duct',(142,-117.5,0))
