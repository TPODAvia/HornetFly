from pathlib import Path
import sys,json
import cadquery as cq
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

path,out,render=map(Path,sys.argv[1:4])
revision=sys.argv[4] if len(sys.argv)>4 else "64"
orig=cq.Assembly.add
def dedup(self,obj,*args,**kwargs):
    name=kwargs.get('name',getattr(obj,'name','object'))
    new=name
    i=1
    while new in self.objects:
        i+=1
        new=f'{name}_{i}'
    kwargs['name']=new
    return orig(self,obj,*args,**kwargs)
cq.Assembly.add=dedup
assembly=cq.Assembly.load(str(path))
labels=('Carrier and soldered parts','Flight controller','Orange Pi','LTE module','Cooling and holder','Mating harness references','Radar and pressure sensor')
buckets=[cq.Assembly(name=label) for label in labels]
def bucket(name):
    if name.startswith(('MicoAir','REV47_MicoAir')):return 1
    if name.startswith(('Orange_Pi','OPI_2x20')):return 2
    if name.startswith(('Waveshare','Rev25_LTE')):return 3
    if name.startswith(('Pi5_Active','REV56_Blower')) or name in ('H5','H6'):return 4
    if name.startswith('REV47_'):return 5
    if name.startswith(('XM125','TE_MS4525')):return 6
    return 0
for part in assembly.children:buckets[bucket(part.name)].add(part)
final=cq.Assembly(name=f'HornetFly Rev{revision}')
for part in buckets:
    assert part.children
    final.add(part)
final.export(str(out))
colors=['#356b65','#676b7c','#6a8350','#537eac','#304052','#a97548','#318794']
shifts=[(0,0,0),(-15,0,30),(10,0,-28),(26,0,29),(-16,0,17),(0,-16,11),(18,13,16)]
fig=plt.figure(figsize=(14,9),facecolor='#f5f7fa')
ax=fig.add_subplot(111,projection='3d',computed_zorder=True,facecolor='#f5f7fa')
for g,part in enumerate(buckets):
    vertices,triangles=part.toCompound().translate(shifts[g]).tessellate(.35,.25)
    polygons=[[vertices[i].toTuple() for i in tri] for tri in triangles]
    ax.add_collection3d(Poly3DCollection(polygons,facecolor=colors[g],edgecolor='none',alpha=.95))
ax.set(xlim=(74,242),ylim=(-150,-67),zlim=(-40,55))
ax.set_box_aspect((168,83,95))
ax.view_init(elev=27,azim=-59)
ax.set_axis_off()
fig.suptitle(f'HornetFly Rev{revision} · exploded engineering assembly',fontsize=20)
fig.savefig(render,dpi=155,bbox_inches='tight',pad_inches=.18)
print(json.dumps({a.name:len(a.children) for a in buckets},indent=2))
