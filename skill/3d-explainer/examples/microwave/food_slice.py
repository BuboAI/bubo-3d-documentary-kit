# Food, sliced: a block of lasagne on a plate, sliced; the cut face shows a hot outer layer (warm orange glow, ~1.4 cm)
# and a cold blue middle. HEAT env 0..1 = how far heat has crept in (anim ramps it). usage: python food_slice.py out/food [anim]
import bpy, sys, math, os
from mathutils import Vector
ARGS = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else sys.argv[1:]   # works with "python file.py ..." and with "blender -b --python file.py -- ..."
out = os.path.abspath(ARGS[0]); os.makedirs(os.path.dirname(out), exist_ok=True); ANIM = len(ARGS) > 1 and ARGS[1] == "anim"
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def hexc(h): h=h.lstrip('#'); return tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))
def mat(n, c, r=0.5):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(*c,1); b.inputs["Roughness"].default_value=r; return m
# food half-block (we see the cut face toward -y). size 12 x 8 x 5 cm (scene units = metres)
Wd, Dp, Ht = 0.12, 0.04, 0.05
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, Dp/2, Ht/2)); food=bpy.context.object; food.scale=(Wd, Dp, Ht)
bev=food.modifiers.new("b","BEVEL"); bev.width=0.006; bev.segments=4
crust=mat("crust", hexc('#c8743a'), 0.6); food.data.materials.append(crust)
# cut face = separate thin plane with a heat-map shader: distance to the outside edge -> hot (orange glow) near edges, cold (blue) inside
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, -0.0005, Ht/2), rotation=(math.pi/2,0,0)); face=bpy.context.object; face.scale=(Wd-0.003, Ht-0.003, 1)
m=bpy.data.materials.new("heat"); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links; b=N["Principled BSDF"]
tc=N.new("ShaderNodeTexCoord"); sep=N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["UV"], sep.inputs[0])
# distance to nearest edge in cm: min(u*W, (1-u)*W, v*H) (top edge too)
def mth(op, a, b_=None):
    n_=N.new("ShaderNodeMath"); n_.operation=op
    for i,x in enumerate((a,b_)):
        if x is None: continue
        if isinstance(x,(int,float)): n_.inputs[i].default_value=x
        else: L.new(x, n_.inputs[i])
    return n_.outputs[0]
du=mth('MULTIPLY', sep.outputs["X"], Wd*100); du2=mth('MULTIPLY', mth('SUBTRACT', 1.0, sep.outputs["X"]), Wd*100)
dv=mth('MULTIPLY', sep.outputs["Y"], Ht*100); dv2=mth('MULTIPLY', mth('SUBTRACT', 1.0, sep.outputs["Y"]), Ht*100)
d=mth('MINIMUM', mth('MINIMUM', du, du2), mth('MINIMUM', dv, dv2))
heat=N.new("ShaderNodeValue"); heat.name="HEAT"; heat.outputs[0].default_value=float(os.environ.get("HEAT","1"))
depth=mth('ADD', mth('MULTIPLY', heat.outputs[0], 1.4), 0.05)       # hot depth grows to 1.4 cm
fac=mth('SUBTRACT', 1.0, mth('DIVIDE', d, depth)); fac=mth('MAXIMUM', fac, 0.0)
ramp=N.new("ShaderNodeValToRGB"); L.new(fac, ramp.inputs[0])
e=ramp.color_ramp.elements; e[0].position=0.0; e[0].color=(*hexc('#3b78c8'),1); e[1].position=0.35; e[1].color=(*hexc('#ff7a3c'),1)
e.new(1.0).color=(*hexc('#ffd27a'),1)
L.new(ramp.outputs[0], b.inputs["Base Color"]); L.new(ramp.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value=0.25; b.inputs["Roughness"].default_value=0.7
face.data.materials.append(m)
plate=mat("plate", hexc('#f2efe8'), 0.3)
bpy.ops.mesh.primitive_cylinder_add(radius=0.14, depth=0.008, location=(0,0.02,-0.004), vertices=96); bpy.context.object.data.materials.append(plate); bpy.ops.object.shade_smooth()
w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(*hexc('#102844'),1)
def area(loc, size, power, col=(1,1,1)):
    bpy.ops.object.light_add(type='AREA', location=loc); l=bpy.context.object; l.data.size=size; l.data.energy=power; l.data.color=col
    l.rotation_euler=(Vector((0,0,0.02))-l.location).to_track_quat('-Z','Y').to_euler()
area((-0.3,-0.35,0.35), 0.4, 5, (1,0.95,0.9)); area((0.35,-0.2,0.15), 0.4, 2, (0.75,0.85,1)); area((0,0.4,0.3), 0.3, 3)
bpy.ops.object.camera_add(location=(0.09,-0.24,0.11)); cam=bpy.context.object; cam.data.lens=50; sc.camera=cam
tgt=Vector((0,0,0.025)); cam.rotation_euler=(tgt-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.dof.use_dof=True; cam.data.dof.focus_distance=(tgt-cam.location).length; cam.data.dof.aperture_fstop=4
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
if not ANIM:
    sc.render.engine='CYCLES'; sc.cycles.samples=int(os.environ.get("SAMPLES","48")); sc.cycles.use_denoising=True
    sc.render.resolution_x, sc.render.resolution_y=1280,720; sc.render.filepath=out
    bpy.ops.render.render(write_still=True); print("wrote", out); sys.exit(0)
sc.render.fps=60; sc.frame_start=1; sc.frame_end=240
start=cam.location.copy(); end=tgt+(start-tgt)*0.8
def ss(x): return x*x*x*(x*(x*6-15)+10)
for f in range(1,241):
    cam.location=start.lerp(end, ss((f-1)/239)); cam.rotation_euler=(tgt-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.data.dof.focus_distance=(tgt-cam.location).length
    for k in ("location","rotation_euler"): cam.keyframe_insert(k, frame=f)
    cam.data.dof.keyframe_insert("focus_distance", frame=f)
    heat.outputs[0].default_value = ss(min(1,max(0,((f-1)/60-0.5)/2.5))); heat.outputs[0].keyframe_insert("default_value", frame=f)
try: sc.render.engine='BLENDER_EEVEE_NEXT'
except Exception: sc.render.engine='BLENDER_EEVEE'
sc.eevee.taa_render_samples=64; sc.render.resolution_x, sc.render.resolution_y=1920,1080
sc.render.image_settings.file_format='PNG'; sc.render.filepath=out+"_"
bpy.ops.render.render(animation=True); print("wrote anim", out)
