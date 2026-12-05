"""Refine the local proxy and render a silent, single-shot acting test."""
import math
import sys
from pathlib import Path
from shutil import copyfile
from time import perf_counter

import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[1] / 'automation'))
from make_mjpeg_avi import assemble

started = perf_counter()
bpy.ops.wm.open_mainfile(filepath=str(ROOT / 'Adhiraiyan_3D_Proxy_DRAFT.blend'))
bpy.context.preferences.filepaths.save_version = 0
scene = bpy.context.scene
objects = bpy.data.objects
rig = objects['Adhiraiyan_Rig | draft controls']


def bind_to_head(obj):
    world = obj.matrix_world.copy()
    obj.parent = rig
    obj.parent_type = 'BONE'
    obj.parent_bone = 'head'
    obj.matrix_world = world


for collection in ('Face', 'Glasses', 'Hair'):
    for obj in bpy.data.collections[collection].objects:
        if obj.type == 'CURVE':
            bind_to_head(obj)
            if collection == 'Glasses':
                obj.data.bevel_depth *= .75

for side in ('L', 'R'):
    # Shorter, less protruding eyes and a finer frame.
    for feature, factor in [('eye white', .81), ('iris', .87), ('pupil', .87), ('catchlight', .85)]:
        objects[f'{side} {feature}'].scale.z *= factor

objects['Head | childlike oval'].scale.x *= 1.04
objects['Nose'].scale *= .83


def mesh_object(name, collection, vertices, faces, material):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(material)
    obj = objects.new(name, mesh)
    bpy.data.collections[collection].objects.link(obj)
    for polygon in mesh.polygons:
        polygon.use_smooth = True
    return obj


skin = objects['L forearm'].data.materials[0]
denim = objects['L lower leg'].data.materials[0]
hair = objects['Hair cap'].data.materials[0]
for obj in list(bpy.data.collections['Hair'].objects):
    objects.remove(obj, do_unlink=True)

# A single scalp follows the head. The front rim is swept and the back
# continues to the nape, with small grooves cut into the outer surface.
vertices = [(0, .035, 5.88)]
faces = []
strands = 96
rings = 28
for ring in range(1, rings + 1):
    t = ring / rings
    for strand in range(strands):
        a = math.tau * strand / strands
        front = max(0, -math.sin(a))
        back = max(0, math.sin(a))
        sweep = .12 * math.cos(a) * front
        edge = 1.65 - .57 * front + .46 * back + sweep
        edge += .10 * front * math.sin(11 * a + 1.25)
        polar = t * edge
        groove = .008 * math.sin(39 * a + 5 * t) * math.sin(polar)
        vertices.append(((.654 + groove) * math.sin(polar) * math.cos(a),
                         .035 + (.527 + groove) * math.sin(polar) * math.sin(a),
                         5.08 + .8 * math.cos(polar)))
for strand in range(strands):
    following = (strand + 1) % strands
    faces.append((0, strand + 1, following + 1))
    for ring in range(rings - 1):
        start = 1 + ring * strands
        faces.append((start + strand, start + strand + strands,
                      start + following + strands, start + following))
bind_to_head(mesh_object('Swept scalp and fringe', 'Hair', vertices, faces, hair))


def deforming_limb(name, side, upper_name, lower_name, profile, material):
    """Build a continuous limb with blended weights around its joint."""
    upper_name, lower_name = f'{upper_name}.{side}', f'{lower_name}.{side}'
    upper, lower = rig.data.bones[upper_name], rig.data.bones[lower_name]
    vertices, faces = [], []
    sides = 24
    for distance, radius_x, radius_y in profile:
        bone = upper if distance < 0 else lower
        direction = (bone.tail_local - bone.head_local).normalized()
        centre = lower.head_local + direction * distance
        across = Vector((0, 1, 0)).cross(direction)
        for i in range(sides):
            angle = math.tau * i / sides
            vertices.append(centre + across * (radius_x * math.cos(angle))
                            + Vector((0, radius_y * math.sin(angle), 0)))
    for ring in range(len(profile) - 1):
        for i in range(sides):
            start = ring * sides
            a, b = start + i, start + (i + 1) % sides
            faces.append((a, a + sides, b + sides, b))
    faces.extend((tuple(range(sides)), tuple(reversed(range(len(vertices) - sides, len(vertices))))))
    obj = mesh_object(name, 'Body', vertices, faces, material)
    # Recalculate explicitly so caps and sides have consistent outward normals.
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(obj.data)
    bm.free()
    upper_group = obj.vertex_groups.new(name=upper_name)
    lower_group = obj.vertex_groups.new(name=lower_name)
    for ring, (distance, _, _) in enumerate(profile):
        t = max(0, min(1, (distance + .22) / .44))
        lower_weight = t * t * (3 - 2 * t)
        indices = list(range(ring * sides, (ring + 1) * sides))
        upper_group.add(indices, 1 - lower_weight, 'REPLACE')
        lower_group.add(indices, lower_weight, 'REPLACE')
    modifier = obj.modifiers.new('Blend across joint', 'ARMATURE')
    modifier.object = rig
    modifier.use_deform_preserve_volume = True
    modifier = obj.modifiers.new('Smooth limb silhouette', 'SUBSURF')
    modifier.levels = modifier.render_levels = 1


for side in ('L', 'R'):
    for part in ('upper arm', 'forearm', 'upper leg', 'lower leg'):
        objects.remove(objects[f'{side} {part}'], do_unlink=True)
    deforming_limb(f'{side} continuous arm', side, 'upper_arm', 'forearm',
                   [(-.49,.13,.15),(-.37,.145,.15),(-.23,.14,.14),(-.11,.125,.13),
                    (0,.116,.123),(.10,.119,.128),(.23,.112,.12),(.40,.091,.10),
                    (.62,.089,.099),(.68,.081,.092)], skin)
    deforming_limb(f'{side} continuous trouser leg', side, 'thigh', 'shin',
                   [(-1.14,.177,.18),(-.95,.192,.185),(-.62,.176,.17),(-.27,.157,.15),
                    (-.12,.151,.146),(0,.148,.141),(.14,.15,.145),(.35,.143,.143),
                    (.70,.125,.128),(.99,.116,.121),(1.04,.114,.119)], denim)

pelvis = objects['Pelvis']
pelvis.scale.x *= 1.12
pelvis.scale.z *= 1.36
rig['Rig status'] = 'DRAFT with weighted elbow and knee deformation.'

# A coloured target gives the head turn and raised arm a shared purpose.
bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, location=(-1.82, -.04, 3.22))
target = bpy.context.object
target.name = 'Red ball | gesture target'
target.scale = (.23, .23, .23)
material = bpy.data.materials.new('Warm red')
material.diffuse_color = (.58, .025, .015, 1)
material.use_nodes = True
material.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value = material.diffuse_color
target.data.materials.append(material)
bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=.28, depth=2.99, location=(-1.82, -.04, 1.495))
stand = bpy.context.object
stand.name = 'Display stand'
stand.data.materials.append(objects['Seamless studio backdrop'].data.materials[0])
bevel = stand.modifiers.new('Soft stand edge', 'BEVEL')
bevel.width, bevel.segments = .035, 3
objects['Seamless studio backdrop'].hide_render = True

# The glance leads the arm. A brief open-mouth reaction resolves into a smile.
def pose_keys(bone_name, poses):
    bone = rig.pose.bones[bone_name]
    bone.rotation_mode = 'XYZ'
    for frame, angles in poses:
        bone.rotation_euler = tuple(map(math.radians, angles))
        bone.keyframe_insert(data_path='rotation_euler', frame=frame)


pose_keys('head', [(1,(0,1,0)),(7,(0,1,0)),(13,(7,-23,4)),(27,(8,-21,5)),
                   (36,(0,-5,-5)),(48,(-2,0,-3))])
pose_keys('spine', [(1,(0,0,0)),(10,(0,0,0)),(22,(0,4,5)),(29,(0,4,5)),(43,(0,0,-2)),(48,(0,0,-2))])
pose_keys('upper_arm.L', [(1,(0,0,0)),(11,(0,0,0)),(23,(0,0,87)),(28,(0,0,84)),
                          (36,(0,0,36)),(46,(0,0,0)),(48,(0,0,0))])
pose_keys('forearm.L', [(1,(0,0,0)),(12,(0,0,0)),(23,(0,0,-27)),(28,(0,0,-25)),
                        (37,(0,0,-18)),(46,(0,0,0)),(48,(0,0,0))])
mouth = objects['Mouth | shape-key control'].data.shape_keys.key_blocks
for name, values in [('Mouth_Open', [(1,0),(10,0),(15,.95),(22,.33),(32,0)]),
                     ('Smile', [(1,.2),(13,0),(23,.15),(35,1),(48,.84)])]:
    for frame, value in values:
        mouth[name].value = value
        mouth[name].keyframe_insert(data_path='value', frame=frame)

camera = scene.camera
camera.location = (1.5, -11.9, 4.1)
camera.rotation_euler = (Vector((-.6, 0, 3.05)) - camera.location).to_track_quat('-Z', 'Y').to_euler()
camera.data.type = 'ORTHO'
camera.data.ortho_scale = 8.65
scene.render.resolution_x, scene.render.resolution_y = 640, 480
scene.render.resolution_percentage = 100
scene.render.fps = 12
scene.render.fps_base = 1
scene.frame_start, scene.frame_end = 1, 48
scene.eevee.taa_render_samples = 8
scene.render.image_settings.file_format = 'JPEG'
scene.render.filepath = '//action_preview_frames/action_'
scene.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT / 'Adhiraiyan_3D_Action_DRAFT.blend'))
preview_frames = ROOT / 'action_preview_frames'
preview_frames.mkdir(exist_ok=True)
bpy.ops.render.render(animation=True)
frames = [preview_frames / f'action_{i:04d}.jpg' for i in range(1, 49)]
assemble(frames, ROOT / 'Adhiraiyan_3D_Action_DRAFT.avi', 640, 480, 12)
for frame, label in [(1, 'Start'), (24, 'Gesture'), (48, 'End')]:
    copyfile(frames[frame - 1], ROOT / f'Adhiraiyan_3D_Action_{label}.jpg')
for frame in frames:
    frame.unlink()
print(f'ACTION_PREVIEW_COMPLETE elapsed_seconds={perf_counter() - started:.1f}')
