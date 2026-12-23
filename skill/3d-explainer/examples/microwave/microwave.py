# modes: closed | cutaway | xray (see-through shell) | context (on a kitchen counter). Same camera in the first three, so the reveals line up.
# usage: python microwave.py out/shot.png [mode]          one still picture, 1280 x 720
#        python microwave.py out/shot01 [mode] anim       240 frames, 1920 x 1080, 60 a second
# Bubo's microwave: dark blue background, orange cut faces, teal waves.
import bpy, sys, math, json, os
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
ARGS = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else sys.argv[1:]   # works with "python file.py ..." and with "blender -b --python file.py -- ..."
out = os.path.abspath(ARGS[0]); os.makedirs(os.path.dirname(out), exist_ok=True); mode = ARGS[1] if len(ARGS) > 1 else "cutaway"
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
def hexc(h): h=h.lstrip('#'); return tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))
def mat(name, col, rough=0.5, metal=0.0, emit=None, trans=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if trans: b.inputs["Transmission Weight"].default_value = trans
    if emit: b.inputs["Emission Color"].default_value = (*emit[0], 1); b.inputs["Emission Strength"].default_value = emit[1]
    return m
M = dict(
 shell=mat("shell", hexc('#e9e3d6'), 0.45), cut=mat("cut", hexc('#e5603a'), 0.55),
 dark=mat("dark", hexc('#1c2633'), 0.35), glass=mat("glass", hexc('#0d141c'), 0.22),
 metal=mat("metal", hexc('#9aa3ab'), 0.3, 0.85), cav=mat("cav", hexc('#c9cdd0'), 0.5),
 copper=mat("copper", hexc('#c77a3a'), 0.35, 0.8), plate=mat("plate", hexc('#bfe3e6'), 0.25),
 mug=mat("mug", hexc('#3f6fa8'), 0.4), disp=mat("disp", (0,0,0), 0.3, emit=(hexc('#5ff0e0'), 4)),
 teal=mat("teal", hexc('#1fb8ac'), 0.4, emit=(hexc('#25d5c4'), 2.2)),
 wood=None, wall=mat("wall", hexc('#cdb89a'), 0.9), coil=mat("coil", hexc('#b5651d'), 0.4, 0.7))
def box(name, size, loc, m, bevel=0.004, segs=3):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    if bevel: bv = o.modifiers.new("b","BEVEL"); bv.width = bevel; bv.segments = segs; bv.limit_method='ANGLE'
    o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def cyl(name, r, d, loc, m, rot=(0,0,0), v=48):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, location=loc, rotation=rot, vertices=v)
    o = bpy.context.object; o.name = name; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def boolean(o, cutter, op='DIFFERENCE'):
    md = o.modifiers.new("cut","BOOLEAN"); md.operation = op; md.object = cutter; md.solver='EXACT'; md.material_mode='TRANSFER'
    bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier=md.name)

W, D, H, z0 = 0.50, 0.38, 0.30, 0.02
cw = W*0.64; cx = -W/2+0.02+cw/2; ew = W-cw-0.05; ex = W/2-0.02-ew/2
# hollow shell
shell = box("shell", (W, D, H), (0,0,z0+H/2), M['shell'], 0.012, 4)
bpy.context.view_layer.objects.active = shell; bpy.ops.object.modifier_apply(modifier="b")
inner = box("inner", (W-0.024, D-0.024, H-0.024), (0,0,z0+H/2), M['cav'], 0); boolean(shell, inner); bpy.data.objects.remove(inner)
# cavity liner + divider wall
liner = box("liner", (cw, D-0.05, H-0.06), (cx, 0.0, z0+H/2), M['cav'], 0)
inn2 = box("inn2", (cw-0.012, D-0.062, H-0.072), (cx, -0.006, z0+H/2), M['cav'], 0); boolean(liner, inn2); bpy.data.objects.remove(inn2)
# open mouth through shell + liner front so the door window looks into the cavity
mouth = box("mouth", (cw-0.014, 0.06, H-0.074), (cx, -D/2+0.01, z0+H/2), M['cav'], 0)  # full cavity opening, no liner slivers
for o in (shell, liner): boolean(o, mouth)
bpy.data.objects.remove(mouth)
# front: door + panel
door = box("door", (cw+0.03, 0.022, H-0.016), (cx, -D/2-0.011, z0+H/2), M['dark'], 0.006)
win = box("window", (cw-0.07, 0.03, H-0.09), (cx-0.01, -D/2-0.011, z0+H/2), M['dark'], 0); boolean(door, win); bpy.data.objects.remove(win)
glass_o = box("glass", (cw-0.07, 0.004, H-0.09), (cx-0.01, -D/2-0.006, z0+H/2), M['glass'], 0)
box("handle", (0.016, 0.03, H*0.62), (cx+cw/2-0.012, -D/2-0.038, z0+H/2), M['metal'], 0.006)
panel = box("panel", (ew+0.01, 0.022, H-0.016), (ex, -D/2-0.011, z0+H/2), M['dark'], 0.005)
box("display", (ew*0.72, 0.004, 0.032), (ex, -D/2-0.023, z0+H-0.055), M['disp'], 0.002)
for i in range(3):
    for j in range(3): box(f"btn{i}{j}", (0.017,0.006,0.013), (ex-0.024+j*0.024, -D/2-0.024, z0+H-0.105-i*0.024), M['shell'], 0.003)
cyl("knob", 0.021, 0.02, (ex, -D/2-0.032, z0+0.065), M['metal'], rot=(math.pi/2,0,0))
for fx in (-1,1):
    for fy in (-1,1): cyl("foot", 0.012, 0.02, (fx*(W/2-0.04), fy*(D/2-0.04), 0.01), M['dark'])
# inside: electronics bay (right) + cavity contents
mx = ex
parts = {}
parts['magnetron'] = cyl("magnetron", 0.03, 0.06, (mx, 0.05, z0+H-0.085), M['metal'])
for k in range(7): box(f"fin{k}", (0.085,0.085,0.0025), (mx, 0.05, z0+H-0.11+k*0.009), M['metal'], 0)
cyl("magnet_top", 0.032, 0.012, (mx, 0.05, z0+H-0.045), M['dark']); cyl("magnet_bot", 0.032, 0.012, (mx, 0.05, z0+H-0.125), M['dark'])
parts['waveguide'] = box("waveguide", (0.13, 0.07, 0.035), (mx-0.075, 0.05, z0+H-0.04), M['metal'], 0.003)
parts['transformer'] = box("transformer", (0.075, 0.085, 0.075), (mx, -0.07, z0+0.06), M['dark'], 0.004)
cyl("coil", 0.03, 0.05, (mx, -0.07, z0+0.06), M['coil'], rot=(0,math.pi/2,0))
parts['capacitor'] = cyl("capacitor", 0.018, 0.075, (mx+0.005, 0.12, z0+0.045), M['metal'], rot=(math.pi/2,0,0))
parts['fan'] = cyl("fan", 0.04, 0.01, (mx, D/2-0.03, z0+H/2-0.02), M['dark'], rot=(math.pi/2,0,0))
# wires
def wire(pts, m, r=0.003):
    cu = bpy.data.curves.new("w","CURVE"); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=4
    sp = cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts)-1)
    for p,c in zip(sp.bezier_points, pts): p.co=c; p.handle_left_type=p.handle_right_type='AUTO'
    o = bpy.data.objects.new("wire", cu); sc.collection.objects.link(o); o.data.materials.append(m); return o
wire([(mx+0.03,-0.07,z0+0.09),(mx+0.04,0.0,z0+0.15),(mx+0.02,0.05,z0+H-0.13)], M['copper'])
wire([(mx-0.03,-0.07,z0+0.09),(mx-0.035,0.06,z0+0.06),(mx-0.01,0.12,z0+0.045)], M['dark'])
parts['plate'] = cyl("plate", 0.13, 0.008, (cx, 0.0, z0+0.04), M['plate'])
parts['mug'] = cyl("mug", 0.038, 0.085, (cx, 0.0, z0+0.088), M['mug'])
_in = cyl("mug_in", 0.033, 0.085, (cx, 0.0, z0+0.094), M['mug']); boolean(parts['mug'], _in); bpy.data.objects.remove(_in)
bpy.ops.mesh.primitive_torus_add(major_radius=0.022, minor_radius=0.006, location=(cx+0.042, 0.0, z0+0.09), rotation=(math.pi/2,0,0)); _h=bpy.context.object; _h.data.materials.append(M['mug']); bpy.ops.object.shade_smooth()
cyl("coffee", 0.033, 0.002, (cx, 0.0, z0+0.115), mat("coffee", hexc('#4a2c17'), 0.15))
cyl("hub", 0.02, 0.02, (cx, 0.0, z0+0.03), M['dark'])
# teal energy ribbon: magnetron -> waveguide -> cavity (sine strip)
if mode in ("cutaway","xray"):
    pts=[]; n=60
    for i in range(n+1):
        u=i/n; x = mx - u*(mx-cx+0.02); zz = z0+H-0.04 - max(0,u-0.55)*0.32
        pts.append((x, 0.05 - max(0,u-0.6)*0.12, zz + 0.006*math.sin(u*28)))
    rb = wire(pts, M['teal'], 0.0045)
    RIB=[]
    for i in range(n+1):
        u=i/n; RIB.append((u, mx - u*(mx-cx+0.02), 0.05 - max(0,u-0.6)*0.12, z0+H-0.04 - max(0,u-0.55)*0.32))

# ---- small parts ----
import random; random.seed(7)
M['pcb']=mat("pcb", hexc('#1f6b4a'), 0.5); M['chip']=mat("chip", hexc('#20262e'), 0.35); M['gold']=mat("gold", hexc('#d8a640'), 0.3, 0.9)
M['wavegl']=mat("wavegl", hexc('#3fe6d6'), 0.3, emit=(hexc('#2fd9c9'), 1.6), trans=0.0)
if hasattr(M['wavegl'],'blend_method'): M['wavegl'].blend_method='BLEND'
bsd=M['wavegl'].node_tree.nodes["Principled BSDF"]; bsd.inputs["Alpha"].default_value=0.35
# control board in electronics bay
pcb = box("pcb", (0.006, 0.16, 0.1), (W/2-0.03, -0.02, z0+0.17), M['pcb'], 0.001)
for i in range(26):
    yy=-0.09+random.random()*0.14; zz=z0+0.125+random.random()*0.09; s_=random.choice([0.006,0.009,0.014])
    box(f"cmp{i}", (0.004, s_, s_*random.choice([0.6,1,1.4])), (W/2-0.024, yy, zz), random.choice([M['chip'],M['chip'],M['gold'],M['shell']]), 0.0008)
# mode stirrer under waveguide mouth + antenna cap
cyl("antenna", 0.012, 0.02, (mx, 0.05, z0+H-0.03), M['gold'])
for k in range(4):
    b_=box(f"stir{k}", (0.05,0.006,0.002), (cx+0.06, 0.05, z0+H-0.045), M['metal'], 0); b_.rotation_euler=(0,0,k*math.pi/4)
# turntable roller ring + motor
cyl("ring", 0.09, 0.006, (cx, 0.0, z0+0.026), M['dark'])
for k in range(3):
    a_=k*2*math.pi/3; cyl(f"roller{k}", 0.008, 0.01, (cx+0.09*math.cos(a_), 0.09*math.sin(a_), z0+0.026), M['shell'], rot=(0,math.pi/2,a_), v=16)
cyl("motor", 0.025, 0.02, (cx, 0.0, z0+0.008), M['metal'])
# fuse + thermal cutout + cable ties
cyl("fuse", 0.006, 0.04, (mx-0.035, -0.13, z0+0.03), M['glass'], rot=(0,math.pi/2,0))
for k in range(3): cyl(f"tie{k}", 0.0055, 0.004, (mx+0.035, -0.02+k*0.03, z0+0.12+k*0.03), M['dark'], v=12)
wire([(mx-0.04,-0.12,z0+0.03),(mx-0.06,-0.05,z0+0.1),(mx-0.03,0.04,z0+H-0.13)], mat("red", hexc('#c0392b'),0.4), 0.0025)
wire([(mx+0.04,0.13,z0+0.05),(mx+0.045,0.15,z0+0.15),(mx+0.02,0.08,z0+H-0.12)], M['dark'], 0.0025)
# standing-wave sheets in cavity (glowing translucent ribbons)
WAVES=[]
if mode in ("cutaway","xray"):
    for k in range(3):
        pts=[]; n=40; yk=-0.08+k*0.08
        for i in range(n+1):
            u=i/n; pts.append((cx-cw/2+0.03+u*(cw-0.06), yk, z0+0.19+0.025*math.sin(u*math.pi*4+k)))
        o_=wire(pts, M['wavegl'], 0.0); o_.data.extrude=0.012; o_.data.bevel_depth=0
        WAVES.append((o_, k, yk))

# cut it open: slice the front-right-top block
if mode == "cutaway":
    cutter = box("cutter", (0.42, 0.40, 0.30), (0.17, -0.12, z0+0.25), M['cut'], 0)
    cutter.rotation_euler = (0, 0, math.radians(-8))
    for o in (shell, liner, door, panel): boolean(o, cutter)
    bpy.data.objects.remove(glass_o)  # a glass sliver left a pale wedge in the window; an open frame reads cleaner
    for nm in list(bpy.data.objects.keys()):
        o = bpy.data.objects[nm]
        if nm.startswith(("btn","display","knob","handle")): o.hide_render = True
    cutter.hide_render = True; cutter.hide_viewport = True
# xray: outer shell, door, panel, liner become a faint ghost (fresnel edges), insides stay solid
if mode == "xray":
    g = bpy.data.materials.new("ghost"); g.use_nodes = True; nt = g.node_tree; nt.nodes.clear()
    o_ = nt.nodes.new("ShaderNodeOutputMaterial"); mix = nt.nodes.new("ShaderNodeMixShader"); tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value = (*hexc('#bfe9ff'),1); em.inputs[1].default_value = 0.45
    fr = nt.nodes.new("ShaderNodeLayerWeight"); fr.inputs[0].default_value = 0.15
    ramp = nt.nodes.new("ShaderNodeMath"); ramp.operation = 'MULTIPLY_ADD'; ramp.inputs[1].default_value = 0.7; ramp.inputs[2].default_value = 0.0
    nt.links.new(fr.outputs["Facing"], ramp.inputs[0]); nt.links.new(ramp.outputs[0], mix.inputs[0])
    nt.links.new(tr.outputs[0], mix.inputs[1]); nt.links.new(em.outputs[0], mix.inputs[2]); nt.links.new(mix.outputs[0], o_.inputs[0])
    if hasattr(g, "surface_render_method"): g.surface_render_method = 'BLENDED'
    for o in (shell, door, panel):
        o.data.materials.clear(); o.data.materials.append(g)
    liner.hide_render = True; glass_o.hide_render = True
    for nm in list(bpy.data.objects.keys()):
        if nm.startswith(("btn","display","knob","handle")): bpy.data.objects[nm].hide_render = True
# the part being talked about turns orange. HILITE=magnetron,waveguide
GROUPS = {"magnetron": ("magnetron","fin","magnet_","antenna"), "transformer": ("transformer","coil"), "turntable": ("plate","hub","ring","roller","motor")}
for _k in [x for x in os.environ.get("HILITE","").split(",") if x]:
    for _nm,_o in list(bpy.data.objects.items()):
        if _o.type in ('MESH','CURVE') and _nm.startswith(GROUPS.get(_k,(_k,))):
            _o.data.materials.clear(); _o.data.materials.append(M['cut'])
# set
if mode == "context":
    wm = bpy.data.materials.new("wood"); wm.use_nodes=True; nt=wm.node_tree; b=nt.nodes["Principled BSDF"]
    wv = nt.nodes.new("ShaderNodeTexWave"); wv.inputs["Scale"].default_value=3; wv.inputs["Distortion"].default_value=6; wv.inputs["Detail"].default_value=3
    cr = nt.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color=(*hexc('#7a4a26'),1); cr.color_ramp.elements[1].color=(*hexc('#b97c45'),1)
    nt.links.new(wv.outputs["Fac"], cr.inputs["Fac"]); nt.links.new(cr.outputs["Color"], b.inputs["Base Color"]); b.inputs["Roughness"].default_value=0.55
    bpy.ops.mesh.primitive_plane_add(size=4, location=(0,0,0)); bpy.context.object.data.materials.append(wm)
    bpy.ops.mesh.primitive_plane_add(size=4, location=(0,0.45,1), rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(M['wall'])
    cyl("tile_trim", 0.004, 4, (0,0.448,0.6), M['shell'], rot=(0,math.pi/2,0))
    box("kettle", (0.13,0.13,0.2), (-0.45,0.15,0.1), M['mug'], 0.03, 6)
    box("jar", (0.08,0.08,0.14), (0.42,0.2,0.07), M['glass'], 0.02, 6)
# world + lights
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes["Background"]
if mode in ("cutaway","closed","xray"):
    bg.inputs[0].default_value = (*hexc('#102844'),1); bg.inputs[1].default_value = 1.0
else:
    bg.inputs[0].default_value = (*hexc('#6d7f92'),1); bg.inputs[1].default_value = 0.35
def area(loc, size, power, col=(1,1,1), tgt=(0,0,0.15)):
    bpy.ops.object.light_add(type='AREA', location=loc); l = bpy.context.object
    l.data.size = size; l.data.energy = power; l.data.color = col
    l.rotation_euler = (Vector(tgt)-l.location).to_track_quat('-Z','Y').to_euler(); return l
if mode in ("cutaway","closed","xray"):
    area((-0.6,-0.9,1.0), 1.0, 90, (1,0.96,0.9)); area((1.0,-0.5,0.5), 1.2, 40, (0.75,0.85,1)); area((0.2,0.9,0.9), 0.6, 60, (0.8,0.9,1))
else:
    area((-0.9,-0.7,1.0), 0.9, 120, (1,0.88,0.72)); area((1.1,-0.8,0.5), 1.4, 30, (0.7,0.82,1)); area((0.6,0.3,1.4), 0.5, 40)
# camera
if mode in ("cutaway","closed","xray"): camloc, tgt, lens = (0.74,-0.86,0.62), (0.03,0.0,0.14), 38
else: camloc, tgt, lens = (-0.5,-0.85,0.36), (0.0,0.0,0.16), 35
bpy.ops.object.camera_add(location=camloc); cam = bpy.context.object; cam.data.lens = lens
cam.rotation_euler = (Vector(tgt)-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.dof.use_dof = True; cam.data.dof.focus_distance=(Vector(tgt)-cam.location).length; cam.data.dof.aperture_fstop = 5.6
sc.camera = cam
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=int(os.environ.get("SAMPLES","64")); sc.cycles.use_denoising=True
sc.render.resolution_x, sc.render.resolution_y = 1280, 720; sc.render.resolution_percentage = int(os.environ.get("SIZE","100"))   # SIZE=50 = a quick small still
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure = -0.3 if mode=="context" else 0.0
sc.render.filepath = out
ANIM = len(ARGS) > 2 and ARGS[2] == "anim"
if ANIM:
    sc.render.fps = 60; sc.frame_start = 1; sc.frame_end = 240
    start = Vector(camloc); end = Vector(tgt) + (Vector(camloc)-Vector(tgt))*0.92 + Vector((-0.06,0,0))  # stops early enough that the corners stay in the picture
    def ss(x): return x*x*x*(x*(x*6-15)+10)
    for f in range(1,241):
        u = ss((f-1)/239); cam.location = start.lerp(end,u)
        cam.rotation_euler = (Vector(tgt)-cam.location).to_track_quat('-Z','Y').to_euler()
        cam.data.dof.focus_distance=(Vector(tgt)-cam.location).length
        cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_euler", frame=f); cam.data.dof.keyframe_insert("focus_distance", frame=f)
    # motion: the energy ribbon travels magnetron -> cavity; standing waves pulse in place (nodes fixed, like the physics)
    def _anim(scene, *a):
        t = (scene.frame_current-1)/60.0
        if mode in ("cutaway","xray"):
            for p,(u,x,y,z) in zip(rb.data.splines[0].bezier_points, RIB):
                p.co = (x, y, z + 0.006*math.sin(u*28 - t*9.0))
            for o_,k,yk in WAVES:
                amp = 0.025*(0.6 + 0.4*math.cos(t*2*math.pi*0.9 + k*0.6))  # breathes, never goes flat
                for i,p in enumerate(o_.data.splines[0].bezier_points):
                    u=i/40; p.co=(cx-cw/2+0.03+u*(cw-0.06), yk, z0+0.19+amp*math.sin(u*math.pi*4+k))
    bpy.app.handlers.frame_change_pre.append(_anim)
    # per-frame label anchors (1920x1080 px): bbox centre of each named part, for label.py
    def _bbc(o):
        from mathutils import Vector as V
        cs=[o.matrix_world @ V(c) for c in o.bound_box]; return sum(cs, V((0,0,0)))/8
    A_={k:[] for k in parts}
    for f in range(1,241):
        sc.frame_set(f); bpy.context.view_layer.update()
        for k,o in parts.items():
            v=world_to_camera_view(sc, cam, _bbc(o)); A_[k].append((round(v.x*1920,1), round((1-v.y)*1080,1)))
    json.dump(A_, open(out+"_anchors.json","w")); sc.frame_set(1)
    try:
        sc.render.engine = 'BLENDER_EEVEE_NEXT'
    except Exception:
        sc.render.engine = 'BLENDER_EEVEE'
    sc.eevee.taa_render_samples = 64
    sc.render.resolution_x, sc.render.resolution_y = 1920, 1080; sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = 'PNG'
    sc.render.filepath = out + "_"
    bpy.ops.render.render(animation=True); print("wrote anim", out); sys.exit(0)
if os.environ.get("ENDCAM"):  # preview the last frame of the push-in
    start = Vector(camloc); end = Vector(tgt) + (Vector(camloc)-Vector(tgt))*0.92 + Vector((-0.06,0,0))
    cam.location = end; cam.rotation_euler = (Vector(tgt)-cam.location).to_track_quat('-Z','Y').to_euler(); cam.data.dof.focus_distance=(Vector(tgt)-cam.location).length
# label anchors (screen px) for the overlay step
anch = {}
bpy.context.view_layer.update()
for k,o in parts.items():
    v = world_to_camera_view(sc, cam, o.matrix_world.translation); anch[k] = (round(v.x*1280), round((1-v.y)*720))
json.dump(anch, open(out+".anchors.json","w"))
bpy.ops.render.render(write_still=True); print("wrote", out)
