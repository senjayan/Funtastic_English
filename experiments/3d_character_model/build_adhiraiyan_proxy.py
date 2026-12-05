import bpy
import math
from mathutils import Vector
from pathlib import Path


OUT = Path(__file__).resolve().parent
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
for datablocks in (bpy.data.materials, bpy.data.curves, bpy.data.meshes, bpy.data.cameras, bpy.data.lights, bpy.data.armatures):
    pass

def mat(name, color, rough=0.62, metallic=0.0):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    m.use_nodes = True
    p = m.node_tree.nodes.get('Principled BSDF')
    p.inputs['Base Color'].default_value = (*color, 1)
    p.inputs['Roughness'].default_value = rough
    p.inputs['Metallic'].default_value = metallic
    return m

skin = mat('Skin | warm medium brown', (0.46, 0.205, 0.105))
skin_light = mat('Skin highlights', (0.58, 0.29, 0.16))
hair = mat('Hair | deep natural black', (0.018, 0.014, 0.016), 0.78)
hair_hi = mat('Hair soft highlights', (0.045, 0.035, 0.038), 0.72)
shirt = mat('T-shirt | teal', (0.015, 0.34, 0.37))
trousers = mat('Trousers | navy', (0.035, 0.055, 0.15))
shoe = mat('Trainers | soft white', (0.83, 0.86, 0.88))
sole = mat('Trainer soles', (0.25, 0.28, 0.31))
frame = mat('Glasses | dark navy blue', (0.012, 0.055, 0.17), 0.28)
white = mat('Eye whites', (0.93, 0.88, 0.75), 0.36)
iris = mat('Iris | deep brown', (0.18, 0.075, 0.026), 0.25)
pupil = mat('Pupil', (0.012, 0.009, 0.008), 0.2)
shine = mat('Eye catchlight', (1.0, 0.95, 0.84), 0.15)
brow = mat('Eyebrows', (0.055, 0.032, 0.026))
mouthmat = mat('Mouth | warm dark brown', (0.12, 0.027, 0.022))
backdrop = mat('Backdrop | warm cream', (0.67, 0.58, 0.47))

def uv(name, loc, scale, material, seg=32, rings=20):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=rings, location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = scale
    bpy.ops.object.shade_smooth()
    if material: o.data.materials.append(material)
    return o

def cube_bevel(name, loc, scale, material, bevel=0.12):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o=bpy.context.object; o.name=name; o.dimensions=scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.materials.append(material)
    b=o.modifiers.new('Soft rounded edges','BEVEL'); b.width=bevel; b.segments=3
    o.modifiers.new('Weighted corner normals','WEIGHTED_NORMAL')
    return o

def curve_line(name, points, material, bevel=0.035, cyclic=False):
    c=bpy.data.curves.new(name, 'CURVE'); c.dimensions='3D'; c.resolution_u=16
    c.bevel_depth=bevel; c.bevel_resolution=3
    s=c.splines.new('POLY'); s.points.add(len(points)-1)
    for p,co in zip(s.points,points): p.co=(co[0],co[1],co[2],1)
    s.use_cyclic_u=cyclic
    o=bpy.data.objects.new(name,c); bpy.context.collection.objects.link(o); o.data.materials.append(material)
    return o

def ellipse_torso(name, sections, material, sides=32):
    verts=[]; faces=[]
    for z,rx,ry in sections:
        for i in range(sides):
            a=2*math.pi*i/sides
            verts.append((rx*math.cos(a),ry*math.sin(a),z))
    for ring in range(len(sections)-1):
        for i in range(sides):
            a=ring*sides+i; b=ring*sides+(i+1)%sides
            faces.append((a,b,b+sides,a+sides))
    faces.append(tuple(reversed(range(sides))))
    faces.append(tuple((len(sections)-1)*sides+i for i in range(sides)))
    mesh=bpy.data.meshes.new(name+' mesh'); mesh.from_pydata(verts,[],faces); mesh.materials.append(material); mesh.update()
    obj=bpy.data.objects.new(name,mesh); bpy.context.collection.objects.link(obj)
    for p in mesh.polygons: p.use_smooth=True
    return obj

def bone_parent(obj, arm, bone):
    mw=obj.matrix_world.copy(); obj.parent=arm; obj.parent_type='BONE'; obj.parent_bone=bone; obj.matrix_world=mw

# Child-proportioned base: feet at z=0, front faces toward -Y.
# Shoes and lower limbs
for side, x in [('L',-0.22),('R',0.22)]:
    uv(f'{side} shoe upper',(x,-0.075,0.23),(0.205,0.36,0.17),shoe)
    uv(f'{side} sole',(x,-0.06,0.105),(0.215,0.375,0.065),sole)
    uv(f'{side} lower leg',(x,0.015,0.77),(0.145,0.16,0.68),trousers)
    uv(f'{side} upper leg',(x,0.015,1.72),(0.19,0.18,0.68),trousers)
    # understated trainer lace bars
    for k in range(3): cube_bevel(f'{side} lace {k}',(x,-0.395,0.24+k*0.045),(0.16,0.018,0.016),sole,0.008)

uv('Pelvis',(0,0.015,2.36),(0.39,0.24,0.34),trousers)
ellipse_torso('T-shirt torso',[(2.68,.40,.23),(2.78,.49,.275),(3.10,.53,.30),(3.48,.52,.29),(3.76,.42,.25),(3.91,.27,.20),(3.98,.21,.17),(4.02,.16,.14)],shirt)
uv('T-shirt hem',(0,0.0,2.73),(0.49,0.285,0.055),shirt)
uv('Neck',(0,-0.005,4.06),(0.20,0.19,0.30),skin)

# Arms hang in a relaxed, slightly open pose.
for side, sign in [('L',-1),('R',1)]:
    uv(f'{side} sleeve',(sign*0.53,0.0,3.62),(0.205,0.265,0.28),shirt)
    uv(f'{side} upper arm',(sign*0.67,0.005,3.20),(0.155,0.16,0.43),skin)
    uv(f'{side} forearm',(sign*0.72,-0.015,2.70),(0.13,0.14,0.39),skin)
    uv(f'{side} hand',(sign*0.73,-0.025,2.31),(0.145,0.135,0.19),skin)
    # simple curled fingers
    for j in range(4): uv(f'{side} finger {j}',(sign*(0.67+j*0.04),-0.095,2.18),(0.034,0.038,0.10),skin)
    uv(f'{side} thumb',(sign*0.60,-0.13,2.28),(0.05,0.045,0.11),skin)

# Head, ears, cheeks, and facial features.
uv('Head | childlike oval',(0,0,5.02),(0.59,0.48,0.72),skin,48,32)
for side, x in [('L',-0.59),('R',0.59)]:
    uv(f'{side} ear',(x,-0.005,4.99),(0.145,0.115,0.20),skin)
    uv(f'{side} inner ear',(x,-0.105,4.99),(0.075,0.025,0.12),skin)

# Soft nose and friendly closed smile.
uv('Nose',(0,-0.505,4.81),(0.105,0.12,0.12),skin_light)
mouth_verts=[]; mouth_faces=[]; mouth_x=[-.15,-.10,-.05,0,.05,.10,.15]
for x in mouth_x:
    edge=abs(x)/.15
    zc=4.545+.025*edge*edge
    mouth_verts.extend([(x,-.492,zc+.006),(x,-.492,zc-.006)])
for i in range(len(mouth_x)-1): mouth_faces.append((2*i,2*i+2,2*i+3,2*i+1))
mouth_mesh=bpy.data.meshes.new('Mouth control mesh'); mouth_mesh.from_pydata(mouth_verts,[],mouth_faces); mouth_mesh.materials.append(mouthmat); mouth_mesh.update()
mouth=bpy.data.objects.new('Mouth | shape-key control',mouth_mesh); bpy.context.collection.objects.link(mouth)
mouth.shape_key_add(name='Basis')
openkey=mouth.shape_key_add(name='Mouth_Open')
for i,x in enumerate(mouth_x):
    edge=abs(x)/.15; centre=4.545+.025*edge*edge; opening=.055*math.sin(math.pi*(i/(len(mouth_x)-1))**.7)
    openkey.data[2*i].co.z=centre+opening*.42
    openkey.data[2*i+1].co.z=centre-opening*.58
smilekey=mouth.shape_key_add(name='Smile')
for i,x in enumerate(mouth_x):
    edge=abs(x)/.15; lift=.018*edge*edge
    smilekey.data[2*i].co.z=4.55+lift+.007
    smilekey.data[2*i+1].co.z=4.55+lift-.007
mouth['Control note']='Animate shape keys Mouth_Open and Smile for simple dialogue tests.'

for side, x in [('L',-0.255),('R',0.255)]:
    eye=uv(f'{side} eye white',(x,-0.405,5.045),(0.205,0.105,0.22),white,32,24)
    eye.shape_key_add(name='Basis')
    blink=eye.shape_key_add(name='Blink')
    for v in blink.data: v.co.z *= 0.11
    uv(f'{side} iris',(x,-0.503,5.04),(0.105,0.045,0.13),iris)
    uv(f'{side} pupil',(x,-0.542,5.038),(0.052,0.026,0.083),pupil)
    uv(f'{side} catchlight',(x-0.023,-0.565,5.09),(0.025,0.014,0.031),shine,20,12)
    # curved expressive brow
    curve_line(f'{side} eyebrow',[(x-0.15,-0.49,5.31),(x-0.07,-0.525,5.36),(x+0.025,-0.525,5.365),(x+0.13,-0.49,5.32)],brow,0.034)

# Hair cap and individually modelled locks produce the familiar thick, softly tousled fringe.
hair_cap=uv('Hair cap',(0,0.035,5.51),(0.62,0.49,0.31),hair,48,32)
bpy.context.view_layer.objects.active=hair_cap; bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
# Give the front hairline a few soft uneven dips, keeping the overall short rounded silhouette.
for v in hair_cap.data.vertices:
    x,y,z=v.co
    if y < -0.13 and z < 0.16:
        front=max(0.0,min(1.0,(-y-.13)/.24))
        lower=max(0.0,min(1.0,(.16-z)/.20))
        dips=sum(.095*math.exp(-((x-c)/.075)**2) for c in [-.39,-.23,-.06,.13,.31,.44])
        v.co.z-=dips*front*lower
hair_cap.data.update()
# Fine swept strands add direction without separate bulb-like locks.
def cap_front_y(x,z):
    xx=x/.62; zz=(z-5.51)/.31
    return .035-.49*math.sqrt(max(.08,1-xx*xx-zz*zz))-.012
for i,(x0,x1,z1) in enumerate([(-.28,-.43,5.43),(-.16,-.28,5.40),(-.04,-.12,5.42),(.08,.07,5.40),(.20,.24,5.43),(.31,.40,5.47)]):
    points=[]
    for j in range(7):
        t=j/6; x=x0*(1-t)+x1*t; z=5.78*(1-t)+z1*t+.025*math.sin(math.pi*t)
        points.append((x,cap_front_y(x,z),z))
    curve_line(f'Swept hair strand {i+1}',points,hair_hi,.008)
# Side/back volume.
for side, x in [('L',-.48),('R',.48)]:
    uv(f'{side} side hair',(x,0.02,5.32),(.17,.34,.31),hair,32,20)

# Glasses: rounded rectangular navy rims, central bridge, and visible temples.
def rounded_rect(cx, cy, cz, w, h, r, n=6):
    out=[]
    for ox,oz,start in [(w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)]:
        # angle sequence clockwise around each corner in XZ plane
        a0=math.radians(start)
        for j in range(n+1):
            a=a0+math.radians(90)*j/n
            out.append((cx+ox+r*math.cos(a),cy,cz+oz+r*math.sin(a)))
    return out
for side,x in [('L',-.235),('R',.235)]:
    curve_line(f'{side} glasses rim',rounded_rect(x,-0.57,5.04,.44,.35,.09),frame,0.034,True)
curve_line('Glasses bridge',[(-.02,-.57,5.085),(0,-.615,5.11),(.02,-.57,5.085)],frame,0.033)
curve_line('Left glasses arm',[(-.50,-.55,5.11),(-.62,-.35,5.13),(-.59,-.02,5.12)],frame,0.03)
curve_line('Right glasses arm',[(.50,-.55,5.11),(.62,-.35,5.13),(.59,-.02,5.12)],frame,0.03)

# Basic selectable armature; mesh is separated into pieces for later binding/retargeting.
armdata=bpy.data.armatures.new('Adhiraiyan_Rig_Data')
arm=bpy.data.objects.new('Adhiraiyan_Rig | draft controls',armdata); bpy.context.collection.objects.link(arm)
bpy.context.view_layer.objects.active=arm; arm.select_set(True); bpy.ops.object.mode_set(mode='EDIT')
bone_specs=[
 ('root',(0,0,0),(0,0,1)),('pelvis',(0,0,2.1),(0,0,2.65)),('spine',(0,0,2.65),(0,0,3.85)),('neck',(0,0,3.85),(0,0,4.35)),('head',(0,0,4.35),(0,0,5.55)),
 ('upper_arm.L',(-.5,0,3.6),(-.67,0,3.05)),('forearm.L',(-.67,0,3.05),(-.72,0,2.42)),
 ('upper_arm.R',(.5,0,3.6),(.67,0,3.05)),('forearm.R',(.67,0,3.05),(.72,0,2.42)),
 ('thigh.L',(-.2,0,2.4),(-.22,0,1.25)),('shin.L',(-.22,0,1.25),(-.22,0,.25)),('foot.L',(-.22,0,.25),(-.22,-.35,.12)),
 ('thigh.R',(.2,0,2.4),(.22,0,1.25)),('shin.R',(.22,0,1.25),(.22,0,.25)),('foot.R',(.22,0,.25),(.22,-.35,.12))]
bones={}
for name,head,tail in bone_specs:
    b=armdata.edit_bones.new(name); b.head=head; b.tail=tail; bones[name]=b
for child,parent in [('pelvis','root'),('spine','pelvis'),('neck','spine'),('head','neck'),('upper_arm.L','spine'),('forearm.L','upper_arm.L'),('upper_arm.R','spine'),('forearm.R','upper_arm.R'),('thigh.L','pelvis'),('shin.L','thigh.L'),('foot.L','shin.L'),('thigh.R','pelvis'),('shin.R','thigh.R'),('foot.R','shin.R')]: bones[child].parent=bones[parent]
bpy.ops.object.mode_set(mode='OBJECT'); arm.show_in_front=True; arm.display_type='WIRE'
arm['Rig status']='Draft segmented control rig; mesh components are staged for binding, not deformation-ready.'
arm['Character status']='DRAFT PROXY based on locked v5 visual anchors; not a final likeness approval.'

def assigned_bone(n):
    low=n.lower()
    side='L' if low.startswith('l ') or '.l' in low else ('R' if low.startswith('r ') or '.r' in low else None)
    if 'shoe' in low or 'sole' in low or 'lace' in low: return f'foot.{side}'
    if 'lower leg' in low: return f'shin.{side}'
    if 'upper leg' in low: return f'thigh.{side}'
    if 'pelvis' in low: return 'pelvis'
    if 'torso' in low or 'hem' in low: return 'spine'
    if 'neck' in low: return 'neck'
    if 'sleeve' in low or 'upper arm' in low: return f'upper_arm.{side}'
    if 'forearm' in low or 'hand' in low or 'finger' in low or 'thumb' in low: return f'forearm.{side}'
    if any(k in low for k in ['head','ear','cheek','nose','mouth','eye','iris','pupil','catchlight','eyebrow','hair','glasses']): return 'head'
    return None

for ob in list(bpy.context.scene.objects):
    bone=assigned_bone(ob.name)
    if ob.type=='MESH' and bone and bone in arm.data.bones:
        bone_parent(ob,arm,bone)

def organize_scene():
    root=bpy.context.scene.collection
    names=['Body','Face','Hair','Glasses','Rig','Studio','Cameras','Lighting']
    cols={n:bpy.data.collections.new(n) for n in names}
    for col in cols.values(): root.children.link(col)
    for ob in list(bpy.context.scene.objects):
        n=ob.name.lower()
        if ob.type=='ARMATURE': key='Rig'
        elif ob.type=='CAMERA': key='Cameras'
        elif ob.type=='LIGHT': key='Lighting'
        elif 'ground' in n or 'backdrop' in n: key='Studio'
        elif 'glasses' in n: key='Glasses'
        elif any(k in n for k in ['hair','fringe','strand']): key='Hair'
        elif any(k in n for k in ['head','eye','iris','pupil','catchlight','eyebrow','mouth','nose','ear']): key='Face'
        else: key='Body'
        for old in list(ob.users_collection): old.objects.unlink(ob)
        cols[key].objects.link(ob)
# Render studio.
cube_bevel('Ground',(0,0,-.16),(200,200,.2),backdrop,.02)
cube_bevel('Seamless studio backdrop',(0,4.2,50),(200,.2,100),backdrop,.02)
world=bpy.context.scene.world or bpy.data.worlds.new('World'); bpy.context.scene.world=world
world.use_nodes=True
world.node_tree.nodes.get('Background').inputs['Color'].default_value=(0.56,0.50,0.43,1)
world.node_tree.nodes.get('Background').inputs['Strength'].default_value=0.45
def area(name,loc,power,size,color):
    d=bpy.data.lights.new(name,'AREA'); d.energy=power; d.shape='DISK'; d.size=size; d.color=color
    o=bpy.data.objects.new(name,d); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector((0,0,3))-o.location).to_track_quat('-Z','Y').to_euler()
area('Key softbox',(-4,-5,8),700,5,(1.0,.82,.68))
area('Fill softbox',(4,-3,5),500,4,(.72,.82,1.0))
area('Rim light',(1,3,7),850,3,(1.0,.78,.54))

def camera(name,loc,target,lens=55):
    d=bpy.data.cameras.new(name); o=bpy.data.objects.new(name,d); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler(); d.lens=lens; return o
scene=bpy.context.scene
scene.render.engine='BLENDER_EEVEE'
scene.eevee.taa_render_samples=16
scene.render.resolution_x=900; scene.render.resolution_y=900; scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG'; scene.render.film_transparent=False
scene.view_settings.view_transform='Standard'; scene.view_settings.look='Medium High Contrast'; scene.view_settings.exposure=0; scene.view_settings.gamma=1
scene.camera=camera('Camera | three-quarter',(3.0,-10.5,4.4),(0,-.02,3.03),55)
scene.render.filepath=str(OUT/'Adhiraiyan_3D_Proxy_ThreeQuarter.png')
scene.camera.data.dof.use_dof=False
bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'Adhiraiyan_3D_Proxy_DRAFT.blend'))
bpy.ops.render.render(write_still=True)

# Front orthographic reference render, preserving the blend scene's hero camera afterward.
front=camera('Camera | front check',(0,-12,3.0),(0,0,3.0),55); front.data.type='ORTHO'; front.data.ortho_scale=7.0
scene.camera=front; scene.render.resolution_x=720; scene.render.resolution_y=900
scene.render.filepath=str(OUT/'Adhiraiyan_3D_Proxy_Front.png')
bpy.ops.render.render(write_still=True)
scene.camera=bpy.data.objects['Camera | three-quarter']; scene.render.resolution_x=900; scene.render.resolution_y=900
organize_scene()
bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'Adhiraiyan_3D_Proxy_DRAFT.blend'))
print('PROXY_BUILD_COMPLETE', OUT)
