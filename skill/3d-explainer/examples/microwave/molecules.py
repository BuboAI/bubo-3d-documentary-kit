# Water molecules close-up: navy void, V-shaped H2O (red O, white H), they twist back and forth as the field flips; teal field ribbons sweep through.
# usage: python molecules.py out/molecules [anim]   (still = 1280x720 Cycles; anim = 240 frames, 1920x1080, 60 a second, EEVEE)
import bpy, sys, math, random, os
from mathutils import Vector, Euler
ARGS = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else sys.argv[1:]   # works with "python file.py ..." and with "blender -b --python file.py -- ..."
out = os.path.abspath(ARGS[0]); os.makedirs(os.path.dirname(out), exist_ok=True); ANIM = len(ARGS) > 1 and ARGS[1] == "anim"
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def hexc(h): h=h.lstrip('#'); return tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))
def mat(n, c, r=0.35, emit=None, alpha=1.0):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value=(*c,1); b.inputs["Roughness"].default_value=r
    if emit: b.inputs["Emission Color"].default_value=(*emit[0],1); b.inputs["Emission Strength"].default_value=emit[1]
    if alpha<1:
        b.inputs["Alpha"].default_value=alpha
        if hasattr(m,'surface_render_method'): m.surface_render_method='BLENDED'
    return m
O=mat("O", hexc('#e5603a'), 0.3); Hm=mat("H", hexc('#f2efe8'), 0.3); bond=mat("bond", hexc('#c9c4ba'), 0.4)
teal=mat("teal", hexc('#3fe6d6'), 0.3, (hexc('#2fd9c9'), 1.2), 0.3)
random.seed(3); mols=[]
def sphere(r, loc, m):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=48, ring_count=24); o=bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
ang = math.radians(104.5/2); L = 0.096
for i in range(13):
    p = Vector((random.uniform(-0.9,0.9), random.uniform(0.05,1.7), random.uniform(-0.45,0.45)))
    bpy.ops.object.empty_add(location=p); e = bpy.context.object
    for o in (sphere(0.066,(0,0,0),O),):
        o.parent = e
    for s in (-1,1):
        h = sphere(0.04, (s*L*math.sin(ang), 0, -L*math.cos(ang)), Hm); h.parent = e
        bpy.ops.mesh.primitive_cylinder_add(radius=0.012, depth=L, location=(s*L*math.sin(ang)/2, 0, -L*math.cos(ang)/2), rotation=(0, -s*ang, 0))
        c = bpy.context.object; c.data.materials.append(bond); c.parent = e
    base = Euler((random.uniform(0,6.28), random.uniform(0,6.28), random.uniform(0,6.28)))
    e.rotation_euler = base; mols.append((e, base, random.uniform(0,6.28)))
# teal field ribbons sweeping through (sine sheets)
ribs=[]
def ribbon(z, ph):
    cu = bpy.data.curves.new("r","CURVE"); cu.dimensions='3D'; cu.extrude=0.014
    sp = cu.splines.new('BEZIER'); n=50; sp.bezier_points.add(n)
    for i,p in enumerate(sp.bezier_points): p.handle_left_type=p.handle_right_type='AUTO'
    o = bpy.data.objects.new("rib", cu); sc.collection.objects.link(o); o.data.materials.append(teal); ribs.append((o, z, ph)); return o
for k in range(3): ribbon(-0.35+k*0.35, k*1.3)
def pose(t):
    for e, base, ph in mols:   # twist back and forth with the field (exaggerated, slowed for the eye)
        w = 0.55*math.sin(t*2*math.pi*1.1 + ph*0.15)
        e.rotation_euler = (base.x, base.y + w, base.z + 0.4*w)
    for o, z, ph in ribs:
        for i,p in enumerate(o.data.splines[0].bezier_points):
            u=i/50; x=-1.4+u*2.8; p.co=(x, 1.0+0.2*math.sin(u*3+ph), z+0.08*math.sin(u*math.pi*6 - t*7 + ph))
pose(0)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(*hexc('#102844'),1)
def area(loc, size, power, col=(1,1,1)):
    bpy.ops.object.light_add(type='AREA', location=loc); l=bpy.context.object; l.data.size=size; l.data.energy=power; l.data.color=col
    l.rotation_euler=(Vector((0,0.5,0))-l.location).to_track_quat('-Z','Y').to_euler()
area((-1.2,-1.4,1.4), 1.6, 160, (1,0.95,0.9)); area((1.6,-0.6,0.4), 1.6, 60, (0.75,0.85,1)); area((0,2.4,1.2), 1.2, 80, (0.8,0.9,1))
bpy.ops.object.camera_add(location=(0.2,-1.7,0.26)); cam=bpy.context.object; cam.data.lens=42; sc.camera=cam
tgt=Vector((0,0.35,0)); cam.rotation_euler=(tgt-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.dof.use_dof=True; cam.data.dof.focus_distance=(tgt-cam.location).length; cam.data.dof.aperture_fstop=2.4
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
if not ANIM:
    sc.render.engine='CYCLES'; sc.cycles.samples=int(os.environ.get("SAMPLES","48")); sc.cycles.use_denoising=True
    sc.render.resolution_x, sc.render.resolution_y = 1280, 720; sc.render.filepath=out
    bpy.ops.render.render(write_still=True); print("wrote", out); sys.exit(0)
sc.render.fps=60; sc.frame_start=1; sc.frame_end=240
start=cam.location.copy(); end=tgt+(start-tgt)*0.78
def ss(x): return x*x*x*(x*(x*6-15)+10)
for f in range(1,241):
    cam.location=start.lerp(end, ss((f-1)/239)); cam.rotation_euler=(tgt-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.data.dof.focus_distance=(tgt-cam.location).length
    cam.keyframe_insert("location",frame=f); cam.keyframe_insert("rotation_euler",frame=f); cam.data.dof.keyframe_insert("focus_distance",frame=f)
bpy.app.handlers.frame_change_pre.append(lambda s,*a: pose((s.frame_current-1)/60))
try: sc.render.engine='BLENDER_EEVEE_NEXT'
except Exception: sc.render.engine='BLENDER_EEVEE'
sc.eevee.taa_render_samples=64; sc.render.resolution_x, sc.render.resolution_y=1920,1080
sc.render.image_settings.file_format='PNG'; sc.render.filepath=out+"_"
bpy.ops.render.render(animation=True); print("wrote anim", out)
