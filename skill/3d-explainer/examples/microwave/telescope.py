# A radio telescope at dusk (generic dish, not a replica): white dish on a tower, dark ground, navy-to-teal sky,
# glowing burst arcs travel in from a small kitchen building toward the dish. BURST env 0..1. usage: python telescope.py out/telescope [anim]
import bpy, sys, math, os
from mathutils import Vector
ARGS = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else sys.argv[1:]   # works with "python file.py ..." and with "blender -b --python file.py -- ..."
out = os.path.abspath(ARGS[0]); os.makedirs(os.path.dirname(out), exist_ok=True); ANIM = len(ARGS) > 1 and ARGS[1] == "anim"
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def hexc(h): h=h.lstrip('#'); return tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))
def mat(n, c, r=0.5, emit=None, a=1.0):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(*c,1); b.inputs["Roughness"].default_value=r
    if emit: b.inputs["Emission Color"].default_value=(*emit[0],1); b.inputs["Emission Strength"].default_value=emit[1]
    if a<1:
        b.inputs["Alpha"].default_value=a
        if hasattr(m,'surface_render_method'): m.surface_render_method='BLENDED'
    return m
white=mat("white", hexc('#e9e3d6'), 0.45); dark=mat("dark", hexc('#1c2633'), 0.5); ground=mat("ground", hexc('#2a3a2c'), 0.9)
win=mat("win", hexc('#ffd27a'), 0.4, (hexc('#ffc060'), 4)); burst=mat("burst", hexc('#3fe6d6'), 0.3, (hexc('#2fd9c9'), 3.0), 0.8)
bpy.ops.mesh.primitive_plane_add(size=600, location=(0,0,0)); bpy.context.object.data.materials.append(ground)
# dish: paraboloid shell from a UV sphere cap
bpy.ops.mesh.primitive_uv_sphere_add(radius=6, location=(0,0,0), segments=96, ring_count=48); d=bpy.context.object
bpy.ops.object.mode_set(mode='EDIT'); import bmesh; bm=bmesh.from_edit_mesh(d.data)
for v in [v for v in bm.verts if v.co.z > -4.2]: bm.verts.remove(v)
for v in bm.verts: v.co.z += 5.1
bmesh.update_edit_mesh(d.data); bpy.ops.object.mode_set(mode='OBJECT')
sol=d.modifiers.new("s","SOLIDIFY"); sol.thickness=0.12; d.data.materials.append(white); bpy.ops.object.shade_smooth()
d.location=(0,0,8.6); d.rotation_euler=(math.radians(38),0,math.radians(-35))
bpy.ops.mesh.primitive_cylinder_add(radius=1.1, depth=6, location=(0,0,3), vertices=48); bpy.context.object.data.materials.append(white)
bpy.ops.mesh.primitive_cylinder_add(radius=2.2, depth=1.2, location=(0,0,6.4), vertices=48); bpy.context.object.data.materials.append(dark)
def rod(a_, b_, r, m, parent):
    a_, b_ = Vector(a_), Vector(b_); mid=(a_+b_)/2; dv=b_-a_
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=dv.length, location=mid, vertices=12); o=bpy.context.object
    o.rotation_euler=dv.to_track_quat('Z','Y').to_euler(); o.data.materials.append(m)
    bpy.context.view_layer.update(); mw=o.matrix_world.copy(); o.parent=parent; o.matrix_world=parent.matrix_world @ mw; return o
bpy.context.view_layer.update()
for k in range(4):   # feed legs from the rim up to the focus cabin (dish-local coords)
    a=k*math.pi/2+math.pi/4; rod((3.6*math.cos(a), 3.6*math.sin(a), 0.75), (0,0,3.4), 0.07, white, d)
bpy.ops.mesh.primitive_cube_add(size=0.7, location=(0,0,3.55)); cab=bpy.context.object; cab.data.materials.append(white)
mw=cab.matrix_world.copy(); cab.parent=d; cab.matrix_world=d.matrix_world @ mw
# small staff building with a lit window (the kitchen)
bpy.ops.mesh.primitive_cube_add(size=1, location=(-11,-6,1.2)); b=bpy.context.object; b.scale=(5,3,2.4); b.data.materials.append(white)
bpy.ops.mesh.primitive_cube_add(size=1, location=(-11,-7.52,1.4)); w_=bpy.context.object; w_.scale=(1.2,0.05,0.8); w_.data.materials.append(win)
# burst arcs: expanding rings from the window toward the dish
rings=[]
for k in range(4):
    bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=0.03, location=(-11,-7.6,1.4), rotation=(math.pi/2,0,math.radians(-55)))
    o=bpy.context.object; o.data.materials.append(burst); rings.append(o)
def pose(t):
    on = float(os.environ.get("BURST","1")) if not ANIM else (1.0 if t > 1.2 else 0.0)
    for k,o in enumerate(rings):
        u=((t*0.8 + k*0.25) % 1.0); s=0.5+u*7*on; o.scale=(s,s,s*0.6); o.hide_render = (on == 0)
pose(float(os.environ.get("T","1.5")))
w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes["Background"]
gr=nt.nodes.new("ShaderNodeTexGradient"); tc=nt.nodes.new("ShaderNodeTexCoord"); mp=nt.nodes.new("ShaderNodeMapping")
mp.inputs["Rotation"].default_value=(0,math.pi/2,0); nt.links.new(tc.outputs["Generated"], mp.inputs[0]); nt.links.new(mp.outputs[0], gr.inputs[0])
cr=nt.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color=(*hexc('#1d5a6a'),1); cr.color_ramp.elements[1].color=(*hexc('#0b1a30'),1)
nt.links.new(gr.outputs[0], cr.inputs[0]); nt.links.new(cr.outputs[0], bg.inputs[0]); bg.inputs[1].default_value=1.0
bpy.ops.object.light_add(type='SUN', location=(0,0,20)); s_=bpy.context.object; s_.data.energy=1.2; s_.data.color=(0.85,0.9,1); s_.rotation_euler=(math.radians(60),0,math.radians(30))
bpy.ops.object.camera_add(location=(-36,-46,9)); cam=bpy.context.object; cam.data.lens=38; sc.camera=cam
tgt=Vector((-4,0,6.5)); cam.rotation_euler=(tgt-cam.location).to_track_quat('-Z','Y').to_euler()
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
if not ANIM:
    sc.render.engine='CYCLES'; sc.cycles.samples=int(os.environ.get("SAMPLES","48")); sc.cycles.use_denoising=True
    sc.render.resolution_x, sc.render.resolution_y=1280,720; sc.render.filepath=out
    bpy.ops.render.render(write_still=True); print("wrote", out); sys.exit(0)
sc.render.fps=60; sc.frame_start=1; sc.frame_end=240
start=cam.location.copy(); end=tgt+(start-tgt)*0.82
def ss(x): return x*x*x*(x*(x*6-15)+10)
for f in range(1,241):
    cam.location=start.lerp(end, ss((f-1)/239)); cam.rotation_euler=(tgt-cam.location).to_track_quat('-Z','Y').to_euler()
    for k in ("location","rotation_euler"): cam.keyframe_insert(k, frame=f)
bpy.app.handlers.frame_change_pre.append(lambda s,*a: pose((s.frame_current-1)/60))
try: sc.render.engine='BLENDER_EEVEE_NEXT'
except Exception: sc.render.engine='BLENDER_EEVEE'
sc.eevee.taa_render_samples=64; sc.render.resolution_x, sc.render.resolution_y=1920,1080
sc.render.image_settings.file_format='PNG'; sc.render.filepath=out+"_"
bpy.ops.render.render(animation=True); print("wrote anim", out)
