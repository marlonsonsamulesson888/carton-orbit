import bpy,sys,json,hashlib
from pathlib import Path
from mathutils import Vector
args=sys.argv[sys.argv.index('--')+1:]
script,frames,top,bottom=args
scene=bpy.context.scene
if scene.camera is None or scene.camera.data.type!='ORTHO':
    raise ValueError('An orthographic review camera is required')
# Keep the approved pose fixed. Only the camera moves; no scene timeline changes.
scene.camera.animation_data_clear()
dg=bpy.context.evaluated_depsgraph_get()
objects=[o for o in scene.objects if o.type=='MESH' and not o.hide_render]
def geometry_digest():
    dg.update()
    data=[]
    for base in objects:
        obj=base.evaluated_get(dg)
        mesh=obj.to_mesh()
        data.append((base.name,[[round(c,9) for c in (obj.matrix_world@v.co)] for v in mesh.vertices], [list(p.vertices) for p in mesh.polygons]))
        obj.to_mesh_clear()
    return hashlib.sha256(json.dumps(data,sort_keys=True).encode()).hexdigest()
initial=geometry_digest()
points=[obj.matrix_world@Vector(c) for base in objects for obj in [base.evaluated_get(dg)] for c in obj.bound_box]
if not points: raise ValueError('No visible carton mesh')
lo=Vector(tuple(min(p[i] for p in points) for i in range(3)))
hi=Vector(tuple(max(p[i] for p in points) for i in range(3)))
center=(lo+hi)/2
width=(hi-lo).length*16/9*1.15
records=[]
def verify_pose(*_):
    digest=geometry_digest()
    if digest!=initial: raise RuntimeError('Carton geometry moved during orbit')
    records.append({'index':len(records),'geometry_sha256':digest})
bpy.app.handlers.render_pre.append(verify_pose)
sys.argv=[script,'--',frames,*map(str,center),str(width),top,bottom]
exec(compile(open(script,encoding='utf-8-sig').read(),script,'exec'),{'__name__':'__main__'})
if len(records)!=288: raise RuntimeError('Incomplete closed pose verification')
Path(frames).parent.joinpath('closed-pose.json').write_text(json.dumps({'frame_count':288,'geometry_static':True,'size_m':list(hi-lo),'frames':records},indent=2),encoding='utf-8')
