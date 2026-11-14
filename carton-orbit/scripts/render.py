import bpy,sys,math
from pathlib import Path
from mathutils import Vector, Matrix, Quaternion
s=bpy.context.scene
out,x,y,z,width,top_roll,bottom_roll=sys.argv[sys.argv.index("--")+1:]
out=Path(out)
out.mkdir(exist_ok=False)
cam=s.camera
target=Vector(tuple(map(float,(x,y,z))))
s.render.resolution_x=1920
s.render.resolution_y=1080
cam.data.ortho_scale=float(width)
s.render.resolution_percentage=100
s.render.image_settings.file_format="PNG"
s.render.use_file_extension=True
for i in range(288):
    if i<144:
        u=2*math.pi*i/144
        a=u-.12*math.sin(4*u)
        offset=Vector((.8*math.sin(a),-.8*math.cos(a),0))
        up=Vector((0,0,1))
    else:
        e=2*math.pi*(i-144)/144
        offset=Vector((0,-.8*math.cos(e),.8*math.sin(e)))
        up=Vector((0,math.sin(e),math.cos(e)))
    cam.location=target+offset

    back=offset.normalized()
    right=up.cross(back).normalized()
    q=Matrix((right,back.cross(right),back)).transposed().to_quaternion()
    roll=0 if i<144 else math.radians(float(top_roll if math.sin(e)>=0 else bottom_roll))*math.sin(e)**2
    cam.rotation_euler=(q@Quaternion((0,0,1),roll)).to_euler()
    s.render.filepath=str(out/f"frame_{i:04}.png")
    bpy.ops.render.render(write_still=True)



