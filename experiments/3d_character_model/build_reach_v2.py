"""Render the same revised gesture with and without a timed phonics overlay."""
import sys
from pathlib import Path
from time import perf_counter

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

ROOT = Path(__file__).resolve().parent
STEM = 'Adhiraiyan_3D_Reach_v2'
started = perf_counter()
bpy.ops.wm.open_mainfile(filepath=str(ROOT / 'Adhiraiyan_3D_Action_DRAFT.blend'))
bpy.context.preferences.filepaths.save_version = 0

shot = bpy.context.scene
objects = bpy.data.objects
apple = objects['Red ball | gesture target']
apple.name = 'Apple'
apple.location.x -= .62
apple.location.z -= .012
apple.scale = (.24, .23, .218)
for vertex in apple.data.vertices:
    # Broaden the shoulders and indent the crown around the stem.
    vertex.co.x *= 1 + .19 * vertex.co.z
    vertex.co.z -= .21 * max(0, vertex.co.z) ** 8

stand = objects['Display stand']
stand.location.x = apple.location.x


def material(name, colour):
    result = bpy.data.materials.new(name)
    result.diffuse_color = (*colour, 1)
    result.use_nodes = True
    result.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value = (*colour, 1)
    return result


top = apple.location + Vector((0, 0, .174))
bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=.024, depth=.145, location=top + Vector((0, 0, .055)))
stem = bpy.context.object
stem.name = 'Apple stem'
stem.rotation_euler.y = -.27
stem.data.materials.append(material('Apple stem brown', (.16, .062, .022)))

bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, location=top + Vector((.079, -.018, .092)))
leaf = bpy.context.object
leaf.name = 'Apple leaf'
leaf.scale = (.122, .052, .018)
leaf.rotation_euler.y = -.39
leaf.data.materials.append(material('Apple leaf green', (.065, .32, .047)))
bpy.ops.object.shade_smooth()

# Check screen-space clearance throughout the gesture, including interpolated frames.
hand_parts = [objects['L hand'], objects['L thumb'], *(objects[f'L finger {i}'] for i in range(4))]
prop_parts = [apple, stem, leaf, stand]


def projected_x(obj, graph):
    evaluated = obj.evaluated_get(graph)
    return [world_to_camera_view(shot, shot.camera, evaluated.matrix_world @ corner.co).x
            for corner in evaluated.data.vertices]


clearance = []
for frame in range(1, 49):
    shot.frame_set(frame)
    graph = bpy.context.evaluated_depsgraph_get()
    hand_left = min(min(projected_x(obj, graph)) for obj in hand_parts)
    prop_right = max(max(projected_x(obj, graph)) for obj in prop_parts)
    clearance.append((640 * (hand_left - prop_right), frame))
gap, closest_frame = min(clearance)
if gap < 8:
    raise RuntimeError(f'Only {gap:.1f}px of hand/prop clearance at frame {closest_frame}')
print(f'MINIMUM_REACH_CLEARANCE {gap:.1f}px at frame {closest_frame}', flush=True)

shot.frame_set(1)
shot.name = 'Reach_v2'
shot.render.image_settings.media_type = 'VIDEO'
shot.render.ffmpeg.format = 'MPEG4'
shot.render.ffmpeg.codec = 'H264'
shot.render.ffmpeg.audio_codec = 'NONE'
shot.render.ffmpeg.constant_rate_factor = 'MEDIUM'
shot.render.filepath = str(ROOT / f'{STEM}_Plain.mp4')
if '--overlay-only' not in sys.argv:
    bpy.ops.render.render(animation=True, scene=shot.name)

# Compose both labels as editable timeline strips over the exact same rendered shot.
edit = bpy.data.scenes.new('Phonics_overlay')
edit.render.resolution_x = 640
edit.render.resolution_y = 480
edit.render.resolution_percentage = 100
edit.render.fps = 12
edit.frame_start, edit.frame_end = 1, 48
edit.view_settings.view_transform = 'Standard'
strips = edit.sequence_editor_create().strips
movie = strips.new_movie('Revised reach', str(ROOT / f'{STEM}_Plain.mp4'), 1, 1)
movie.filepath = f'//{STEM}_Plain.mp4'


def add_phonics_overlay(grapheme, word, reveal_frame, end_frame):
    """Place a grapheme and its example in the upper-left safe area."""
    for channel, (label, text, size, y) in enumerate([
        ('Grapheme', grapheme, 54, .79),
        ('Example word', word, 27, .63),
    ], start=2):
        strip = strips.new_effect(label, 'TEXT', channel, reveal_frame, length=end_frame - reveal_frame + 1)
        strip.text = text
        strip.font_size = size
        strip.color = (1, .97, .87, 1)
        strip.location = (.18, y)
        strip.use_box = True
        strip.box_color = (.035, .09, .12, .96)
        strip.box_margin = .013
        strip.blend_type = 'ALPHA_OVER'


add_phonics_overlay('a', 'apple', 13, 48)
edit.render.image_settings.media_type = 'VIDEO'
edit.render.ffmpeg.format = 'MPEG4'
edit.render.ffmpeg.codec = 'H264'
edit.render.ffmpeg.audio_codec = 'NONE'
edit.render.ffmpeg.constant_rate_factor = 'MEDIUM'
edit.render.filepath = f'//{STEM}_Phonics.mp4'
bpy.context.window.scene = edit
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT / f'{STEM}_DRAFT.blend'))
bpy.ops.render.render(animation=True, scene=edit.name)

for frame, label in [(1, 'Start'), (24, 'Overlay'), (48, 'End')]:
    edit.frame_set(frame)
    edit.render.image_settings.media_type = 'IMAGE'
    edit.render.image_settings.file_format = 'PNG'
    edit.render.filepath = str(ROOT / f'{STEM}_{label}.png')
    bpy.ops.render.render(write_still=True, scene=edit.name)

print(f'REACH_V2_COMPLETE elapsed_seconds={perf_counter() - started:.1f}', flush=True)



