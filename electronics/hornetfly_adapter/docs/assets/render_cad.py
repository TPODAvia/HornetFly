import cadquery as c, vtk, numpy as np, pathlib, sys
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray
from collections import defaultdict
p=pathlib.Path(sys.argv[1]); out=pathlib.Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
a=c.Assembly.importStep(str(p)); print('loaded',flush=True)
groups=defaultdict(list)
for shape,name,loc,col in a:
    top=name.split('/')[1]; color=tuple(round(x,3) for x in (col.toTuple()[:3] if col else (.55,.56,.58)))
    if 'Rev62_FC_Holder' in top: group='fc_duct'; color=(.21,.25,.29)
    elif 'Rev62_OrangePi_Exhaust' in top:group='exhaust';color=(.21,.25,.29)
    elif top.startswith('MECH1_'): group='orange'
    elif top.startswith('MECH2_'): group='fc'
    elif top.startswith('MECH3_'): group='fan'
    elif top.startswith('U7_'): group='lte'
    else: group='board'
    try:
        v,t=shape.moved(loc).tessellate(.16,.18)
        if not t: continue
        groups[(group,color)].append((np.array([x.toTuple() for x in v],dtype=np.float32),np.array(t,dtype=np.int64)))
    except Exception as e: print('mesh error',name,e,flush=True)
print('meshed',len(groups),flush=True)
meshes={}
for (group,color),parts in groups.items():
    vs=[];ts=[];n=0
    for v,t in parts: vs.append(v);ts.append(t+n);n+=len(v)
    v=np.concatenate(vs);t=np.concatenate(ts); pts=vtk.vtkPoints();pts.SetData(numpy_to_vtk(v,deep=True));cells=vtk.vtkCellArray();cells.SetData(numpy_to_vtkIdTypeArray(np.arange(0,(len(t)+1)*3,3,dtype=np.int64),deep=True),numpy_to_vtkIdTypeArray(t.ravel(),deep=True));poly=vtk.vtkPolyData();poly.SetPoints(pts);poly.SetPolys(cells)
    normals=vtk.vtkPolyDataNormals();normals.SetInputData(poly);normals.ComputePointNormalsOn();normals.ComputeCellNormalsOn();normals.SetFeatureAngle(40);normals.Update();meshes[(group,color)]=normals.GetOutput()
def render(name, direction, hide=(), explode=None, scale=65, size=(1600,1050)):
    ren=vtk.vtkRenderer();ren.SetBackground(.96,.97,.98);ren.SetBackground2(.87,.90,.93);ren.GradientBackgroundOn()
    rw=vtk.vtkRenderWindow();rw.SetOffScreenRendering(1);rw.SetSize(*size);rw.SetMultiSamples(8);rw.AddRenderer(ren)
    for (group,color),poly in meshes.items():
        if group in hide:continue
        mapper=vtk.vtkPolyDataMapper();mapper.SetInputData(poly);actor=vtk.vtkActor();actor.SetMapper(mapper);actor.GetProperty().SetColor(*color);actor.GetProperty().SetAmbient(.29);actor.GetProperty().SetDiffuse(.75);actor.GetProperty().SetSpecular(.18);actor.GetProperty().SetSpecularPower(25)
        if explode and group in explode:actor.SetPosition(*explode[group])
        ren.AddActor(actor)
    bounds=ren.ComputeVisiblePropBounds();center=np.array([(bounds[i]+bounds[i+1])/2 for i in [0,2,4]]);cam=ren.GetActiveCamera();cam.SetFocalPoint(*center);cam.SetPosition(*(center+np.array(direction)*200));cam.SetViewUp(0,0,1);cam.ParallelProjectionOn();cam.SetParallelScale(scale);ren.ResetCameraClippingRange();rw.Render();w=vtk.vtkWindowToImageFilter();w.SetInput(rw);w.Update();writer=vtk.vtkPNGWriter();writer.SetFileName(str(out/name));writer.SetInputConnection(w.GetOutputPort());writer.Write();rw.Finalize();print('render',name,flush=True)
render('hornetfly_hero.png',(0.55,-0.85,.72),scale=49)
render('hornetfly_underside.png',(.5,-.85,-.75),scale=49)
render('hornetfly_carrier_top.png',(.3,-.6,.88),hide=('fc_duct','exhaust','orange','fc','fan','lte'),scale=45)
render('hornetfly_carrier_bottom.png',(.3,-.6,-.88),hide=('fc_duct','exhaust','orange','fc','fan','lte'),scale=45)
render('hornetfly_exploded.png',(.6,-.9,.55),explode={'fc_duct':(0,0,40),'fc':(0,0,18),'lte':(0,0,18),'orange':(0,0,-18),'fan':(0,0,-18),'exhaust':(0,0,-38)},scale=72)
