# The door mesh from close by: dark perforated metal sheet (round holes via shader), a big teal microwave ribbon hits it and bounces back,
# thin warm light rays pass straight through the holes. usage: python door_mesh.py out/mesh [anim]
import bpy, sys, math, os
from mathutils import Vector
ARGS = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else sys.argv[1:]   # works with "python file.py ..." and with "blender -b --python file.py -- ..."
out = os.path.abspath(ARGS[0]); os.makedirs(os.path.dirname(out), exist_ok=True); ANIM = len(ARGS) > 1 and ARGS[1] == "anim"
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def hexc(h): h=h.lstrip('#'); return tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))
# perforated sheet: plane in XZ, holes from UV grid
bpy.ops.mesh.primitive_plane_add(size=1, location=(0,0,0), rotation=(math.pi/2,0,0)); sh=bpy.context.object; sh.scale=(1.6,1.0,1)
m=bpy.data.materials.new("perf"); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; Lk=nt.links
b=N["Principled BSDF"]; b.inputs["Base Color"].default_value=(*hexc('#2a3440'),1); b.inputs["Metallic"].default_value=0.8; b.inputs["Roughness"].default_value=0.35
tc=N.new("ShaderNodeTexCoord"); mp=N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value=(13*1.6,13,1)
Lk.new(tc.outputs["UV"], mp.inputs[0])
fr=N.new("ShaderNodeVectorMath"); fr.operation='FRACTION'; Lk.new(mp.outputs[0], fr.inputs[0])
sub=N.new("ShaderNodeVectorMath"); sub.operation='SUBTRACT'; sub.inputs[1].default_value=(0.5,0.5,0); Lk.new(fr.outputs[0], sub.inputs[0])
ln=N.new("ShaderNodeVectorMath"); ln.operation='LENGTH'; Lk.new(sub.outputs[0], ln.inputs[0])
gt=N.new("ShaderNodeMath"); gt.operation='GREATER_THAN'; gt.inputs[1].default_value=0.33; Lk.new(ln.outputs["Value"], gt.inputs[0])
Lk.new(gt.outputs[0], b.inputs["Alpha"])
if hasattr(m,'surface_render_method'): m.surface_render_method='DITHERED'
sh.data.materials.append(m)
def emat(n, c, s, a=1.0):
    mm=bpy.data.materials.new(n); mm.use_nodes=True; bb=mm.node_tree.nodes["Principled BSDF"]
    bb.inputs["Base Color"].default_value=(*c,1); bb.inputs["Emission Color"].default_value=(*c,1); bb.inputs["Emission Strength"].default_value=s
    if a<1:
        bb.inputs["Alpha"].default_value=a
        if hasattr(mm,'surface_render_method'): mm.surface_render_method='BLENDED'
    return mm
teal=emat("teal", hexc('#2fd9c9'), 2.2, 0.8); warm=emat("light", hexc('#fff1c9'), 2.2, 0.55)
def curve(name, m, ext=0.0, bev=0.0):
    cu=bpy.data.curves.new(name,"CURVE"); cu.dimensions='3D'; cu.extrude=ext; cu.bevel_depth=bev; cu.bevel_resolution=3
    sp=cu.splines.new('POLY'); sp.points.add(119); o=bpy.data.objects.new(name,cu); sc.collection.objects.link(o); o.data.materials.append(m); return o
wave=curve("wave", teal, ext=0.035)
rays=[curve(f"ray{k}", warm, bev=0.0018) for k in range(5)]
def pose(t):
    # wave comes from the back (y>0), reaches the sheet, reflects (front part never crosses y<0)
    head = -0.05 + ((t*0.55) % 1.4)       # travel 0..1.35 along the path
    pts=wave.data.splines[0].points
    for i,p in enumerate(pts):
        u=i/119; s=head - (1-u)*0.9            # arc length position, tail behind head
        y = 0.6*(0.9 - s if s < 0.9 else (s-0.9))    # in toward sheet then back out (mirror)
        y = max(y, 0.02)
        p.co=(-0.3+u*0.6, y+0.03, 0.06*math.sin(u*math.pi*7 - t*8), 1)
    for k,o in enumerate(rays):              # light: straight lines through the holes, moving forward
        pts=o.data.splines[0].points; x=-0.45+k*0.22; z=-0.25+k*0.11
        ph=((t*0.7 + k*0.23) % 1.0)
        for i,p in enumerate(pts):
            u=i/119; y=1.1-(u*0.45+ph*1.9)
            p.co=(x, y, z, 1)
pose(0)
w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(*hexc('#102844'),1)
def area(loc, size, power, col=(1,1,1)):
    bpy.ops.object.light_add(type='AREA', location=loc); l=bpy.context.object; l.data.size=size; l.data.energy=power; l.data.color=col
    l.rotation_euler=(Vector((0,0,0))-l.location).to_track_quat('-Z','Y').to_euler()
area((-1.0,-1.2,1.0), 1.4, 120, (1,0.95,0.9)); area((1.2,-0.4,0.3), 1.4, 60, (0.75,0.85,1)); area((0,1.6,0.6), 1.2, 60, (0.8,0.9,1)); area((-0.8,1.4,1.0), 1.2, 90, (1,0.95,0.9))
bpy.ops.object.camera_add(location=(1.55,1.75,0.55)); cam=bpy.context.object; cam.data.lens=46; sc.camera=cam
tgt=Vector((-0.05,0.15,0)); cam.rotation_euler=(tgt-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.dof.use_dof=True; cam.data.dof.focus_distance=(Vector((0,0,0))-cam.location).length; cam.data.dof.aperture_fstop=2.8
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
if not ANIM:
    pose(float(os.environ.get("T","0.9")))
    sc.render.engine='CYCLES'; sc.cycles.samples=int(os.environ.get("SAMPLES","48")); sc.cycles.use_denoising=True
    sc.render.resolution_x, sc.render.resolution_y=1280,720; sc.render.filepath=out
    bpy.ops.render.render(write_still=True); print("wrote", out); sys.exit(0)
sc.render.fps=60; sc.frame_start=1; sc.frame_end=240
start=cam.location.copy(); end=tgt+(start-tgt)*0.8
def ss(x): return x*x*x*(x*(x*6-15)+10)
for f in range(1,241):
    cam.location=start.lerp(end, ss((f-1)/239)); cam.rotation_euler=(tgt-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.data.dof.focus_distance=(Vector((0,0,0))-cam.location).length
    cam.keyframe_insert("location",frame=f); cam.keyframe_insert("rotation_euler",frame=f); cam.data.dof.keyframe_insert("focus_distance",frame=f)
bpy.app.handlers.frame_change_pre.append(lambda s,*a: pose((s.frame_current-1)/60))
try: sc.render.engine='BLENDER_EEVEE_NEXT'
except Exception: sc.render.engine='BLENDER_EEVEE'
sc.eevee.taa_render_samples=64; sc.render.resolution_x, sc.render.resolution_y=1920,1080
sc.render.image_settings.file_format='PNG'; sc.render.filepath=out+"_"
bpy.ops.render.render(animation=True); print("wrote anim", out)
