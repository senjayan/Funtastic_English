"""Build an experimental 63-second storybook-style sample with captions and separate audio tracks."""
from __future__ import annotations

import math
import os
import sys
from pathlib import Path

import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parent
PROJECT = ROOT.parents[1]
FPS = 12
DURATION = 63.2
FRAME_END = round(DURATION * FPS)
WIDTH, HEIGHT = 1280, 720

ROOM = PROJECT / "03_VIDEO_SCRIPTS" / "Full_Episode_001_A_First" / "Production_Graphics" / "Adhiraiyan_Activity_Room_Background_v1.png"
CHARACTER = ROOT / "Adhiraiyan_v5_front_cutout_test.png"
VOICE = ROOT / "voiceover_hazel_uk_temporary.wav"
MUSIC = ROOT / "procedural_music_bed.wav"
OUTPUT = ROOT / "Funtastic_English_One_Minute_Sound_Sample_DRAFT.mp4"


def emission(name: str, rgba: tuple[float, float, float, float]) -> bpy.types.Material:
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = rgba
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    nodes.clear()
    out = nodes.new("ShaderNodeOutputMaterial")
    shader = nodes.new("ShaderNodeEmission")
    shader.inputs["Color"].default_value = rgba
    shader.inputs["Strength"].default_value = 1.0
    mat.node_tree.links.new(shader.outputs["Emission"], out.inputs["Surface"])
    return mat


def plane(name: str, location: tuple[float, float, float], size: tuple[float, float], mat: bpy.types.Material):
    bpy.ops.mesh.primitive_plane_add(size=1, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = (size[0], size[1], 0.01)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(mat)
    return obj


def image_material(name: str, filepath: Path, transparent: bool = False):
    image = bpy.data.images.load(str(filepath), check_existing=True)
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    nodes.clear()
    output = nodes.new("ShaderNodeOutputMaterial")
    tex = nodes.new("ShaderNodeTexImage")
    tex.image = image
    if transparent:
        shader = nodes.new("ShaderNodeEmission")
        shader.inputs["Strength"].default_value = 1.0
        transparent_shader = nodes.new("ShaderNodeBsdfTransparent")
        mix = nodes.new("ShaderNodeMixShader")
        mat.node_tree.links.new(tex.outputs["Color"], shader.inputs["Color"])
        mat.node_tree.links.new(tex.outputs["Alpha"], mix.inputs["Fac"])
        mat.node_tree.links.new(transparent_shader.outputs["BSDF"], mix.inputs[1])
        mat.node_tree.links.new(shader.outputs["Emission"], mix.inputs[2])
        mat.node_tree.links.new(mix.outputs["Shader"], output.inputs["Surface"])
        if hasattr(mat, "surface_render_method"):
            mat.surface_render_method = "DITHERED"
    else:
        shader = nodes.new("ShaderNodeEmission")
        mat.node_tree.links.new(tex.outputs["Color"], shader.inputs["Color"])
        mat.node_tree.links.new(shader.outputs["Emission"], output.inputs["Surface"])
    return mat


def add_image_plane(name, filepath, location, size, transparent=False):
    mat = image_material(name + " material", filepath, transparent)
    return plane(name, location, size, mat)


def add_text(body, name, location, size, color, font=None, align="CENTER"):
    curve = bpy.data.curves.new(name, "FONT")
    curve.body = body
    curve.size = size
    curve.align_x = align
    curve.align_y = "CENTER"
    curve.space_line = 1.1
    if font and os.path.exists(font):
        curve.font = bpy.data.fonts.load(font)
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    obj.location = location
    obj.data.materials.append(emission(name + " colour", color))
    return obj


def set_visible_between(obj, start_seconds: float, end_seconds: float):
    start = max(1, round(start_seconds * FPS) + 1)
    end = min(FRAME_END, round(end_seconds * FPS) + 1)
    obj.hide_render = True
    obj.keyframe_insert(data_path="hide_render", frame=1)
    obj.hide_render = False
    obj.keyframe_insert(data_path="hide_render", frame=start)
    obj.hide_render = True
    obj.keyframe_insert(data_path="hide_render", frame=end)


def write_srt(captions):
    def stamp(seconds):
        millis = round(seconds * 1000)
        hours, millis = divmod(millis, 3_600_000)
        minutes, millis = divmod(millis, 60_000)
        secs, millis = divmod(millis, 1000)
        return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"

    blocks = []
    for index, (start, end, text) in enumerate(captions, 1):
        blocks.append(f"{index}\n{stamp(start)} --> {stamp(end)}\n{text}")
    (ROOT / "Funtastic_English_One_Minute_Sample_DRAFT.srt").write_text("\n\n".join(blocks) + "\n", encoding="utf-8")


def add_rounded_box(name, location, size, colour, z=1.0, radius=0.12):
    bpy.ops.mesh.primitive_cube_add(size=1, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = (size[0], size[1], 0.06)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(emission(name + " material", colour))
    bevel = obj.modifiers.new("Soft corners", "BEVEL")
    bevel.width = radius
    bevel.segments = 3
    obj.modifiers.new("Clean face normals", "WEIGHTED_NORMAL")
    return obj


def make_card(name, center, start, end, label, headline, detail, accent=(0.96, 0.69, 0.22, 1.0)):
    x, y = center
    backing = add_rounded_box(name + " card", (x, y, 1.25), (6.8, 2.45), (0.035, 0.18, 0.30, 0.96), radius=0.18)
    objects = [backing]
    objects.append(add_text(label, name + " label", (x, y + 0.74, 1.36), 0.29, accent))
    objects.append(add_text(headline, name + " headline", (x, y + 0.13, 1.36), 0.72, (1, 1, 1, 1)))
    if detail:
        objects.append(add_text(detail, name + " detail", (x, y - 0.62, 1.36), 0.30, (0.95, 0.96, 0.94, 1)))
    for obj in objects:
        set_visible_between(obj, start, end)
    return objects


def build_graphics_scene():
    scene = bpy.context.scene
    scene.name = "Sample_Graphics"
    scene.frame_start = 1
    scene.frame_end = FRAME_END
    scene.render.engine = "BLENDER_EEVEE"
    scene.eevee.taa_render_samples = 8
    scene.render.resolution_x = WIDTH
    scene.render.resolution_y = HEIGHT
    scene.render.resolution_percentage = 100
    scene.render.fps = FPS
    scene.render.image_settings.color_mode = "RGBA"
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "Medium High Contrast"

    cam_data = bpy.data.cameras.new("Sample camera")
    cam = bpy.data.objects.new("Sample camera", cam_data)
    scene.collection.objects.link(cam)
    cam.location = (0, 0, 20)
    cam.rotation_euler = (0, 0, 0)
    cam.data.type = "ORTHO"
    cam.data.ortho_scale = 16
    scene.camera = cam

    add_image_plane("Activity room", ROOM, (0, 0, 0), (16, 9))

    # Adhiraiyan remains visibly present, with his locked face/hair/glasses reference.
    # This is a storybook cutout with narrator VO, not a lip-synced speaking avatar.
    actor = add_image_plane("Adhiraiyan v5 cutout", CHARACTER, (-5.65, -0.38, 0.62), (2.05, 7.66), transparent=True)
    actor.location.x = -8.2
    actor.keyframe_insert(data_path="location", frame=1)
    actor.location.x = -5.65
    actor.keyframe_insert(data_path="location", frame=31)
    # Keep the still cutout in the silent opening, then out of narration beats so the
    # voice reads as voiceover, not as a static picture pretending to lip-sync.
    actor.hide_render = False
    actor.keyframe_insert(data_path="hide_render", frame=1)
    actor.hide_render = False
    actor.keyframe_insert(data_path="hide_render", frame=42)
    actor.hide_render = True
    actor.keyframe_insert(data_path="hide_render", frame=43)

    cream = (1.0, 0.96, 0.84, 1)
    dark = (0.035, 0.18, 0.30, 1)
    gold = (0.98, 0.68, 0.20, 1)
    # Main title sits on the empty activity-room board.
    title = add_text("FIRST SOUND FINDER", "Opening title", (0.95, 2.56, 0.85), 0.62, dark)
    subtitle = add_text("A SCHOOL OPEN-DAY MYSTERY", "Opening subtitle", (0.95, 1.95, 0.86), 0.28, dark)
    set_visible_between(title, 0, 11)
    set_visible_between(subtitle, 0, 11)

    make_card("Game purpose", (1.0, 0.50), 10.5, 21.8, "THE GAME", "Listen first", "Choose the first sound", gold)
    make_card("Letter name", (1.0, 0.50), 21.8, 32.8, "LETTER NAME", 'A -- "ay"', "Is that the sound in apple?", gold)
    make_card("Phonics bridge", (1.0, 0.50), 32.8, 48.5, "PHONICS CONNECTS", "Speech sounds", "to written spellings", gold)
    make_card("Reading bridge", (1.0, 0.50), 48.5, 58.8, "WHEN WE READ", "Look / say / blend", "Use the spelling links we know", gold)
    make_card("Next clue", (1.0, 0.50), 58.8, DURATION, "NEXT CLUE", "Which letter spells it?", "Adhi will find out next!", gold)

    # Caption band and timed captions. Times are editorial estimates against the scratch voice.
    add_rounded_box("Subtitle background", (0, -3.67, 2.0), (15.25, 1.05), (0.025, 0.10, 0.18, 0.97), radius=0.12)
    captions = [
        (3.6, 6.5, "The open day is nearly here."),
        (6.5, 14.3, "I'm setting up my First Sound Finder game: visitors hear a word, then choose its first sound."),
        (14.3, 17.2, "The first card is apple."),
        (17.2, 25.7, "I know the letter name A -- ay -- but is that the sound at the start of apple?"),
        (25.7, 31.0, "I want to give my visitors a clue they can really use."),
        (31.0, 37.0, "Let's listen! That's why I need a sound clue."),
        (37.0, 45.2, "A picture can help us understand a word, but it can't show us how to read every word."),
        (45.2, 51.6, "Phonics helps us learn the links between speech sounds and written spellings."),
        (51.6, DURATION, "When a word uses spellings we've learned, we can look at them, say their sounds and blend those sounds to read."),
    ]
    for idx, (start, end, caption) in enumerate(captions, 1):
        obj = add_text(caption, f"Caption {idx:02d}", (-7.15, -3.64, 2.12), 0.285, cream, align="LEFT")
        set_visible_between(obj, start, end)

    # Gentle camera push-in over the minute adds life without pretending the cutout lip-syncs.
    cam.data.ortho_scale = 16.0
    cam.data.keyframe_insert(data_path="ortho_scale", frame=1)
    cam.data.ortho_scale = 15.7
    cam.data.keyframe_insert(data_path="ortho_scale", frame=FRAME_END)
    return scene


def build_edit_scene(graphics, stills):
    edit = bpy.data.scenes.new("Sample_Edit")
    edit.render.engine = "BLENDER_EEVEE"
    edit.render.resolution_x = WIDTH
    edit.render.resolution_y = HEIGHT
    edit.render.resolution_percentage = 100
    edit.render.fps = FPS
    edit.frame_start = 1
    edit.frame_end = FRAME_END
    edit.render.image_settings.media_type = "VIDEO"
    edit.render.image_settings.file_format = "FFMPEG"
    edit.render.ffmpeg.format = "MPEG4"
    edit.render.ffmpeg.codec = "H264"
    edit.render.ffmpeg.audio_codec = "AAC"
    edit.render.ffmpeg.audio_channels = "STEREO"
    edit.render.ffmpeg.audio_mixrate = 48000
    edit.render.ffmpeg.audio_bitrate = 192
    edit.render.ffmpeg.video_bitrate = 4500
    edit.render.ffmpeg.constant_rate_factor = "MEDIUM"
    edit.render.filepath = str(OUTPUT)
    edit.render.use_sequencer = True
    edit.render.use_compositing = False

    sequencer = edit.sequence_editor_create()
    for index, (start_seconds, end_seconds, filepath) in enumerate(stills, 1):
        start = round(start_seconds * FPS) + 1
        end = min(FRAME_END + 1, round(end_seconds * FPS) + 1)
        still = sequencer.strips.new_image(f"Storybook shot {index:02d}", str(filepath), 1, start)
        still.frame_final_duration = end - start
        # Tiny framing variations make each editorial panel feel like a new shot.
        still.transform.scale_x = 1.0 + (index % 3) * 0.008
        still.transform.scale_y = 1.0 + (index % 3) * 0.008
    voice = sequencer.strips.new_sound("Scratch UK voiceover", str(VOICE), channel=3, frame_start=1)
    music = sequencer.strips.new_sound("Original procedural music", str(MUSIC), channel=4, frame_start=1)
    voice.volume = 1.0
    music.volume = 0.65
    for strip in (voice, music):
        strip.sound.use_memory_cache = False
    return edit


def main():
    if not all(path.exists() for path in (ROOM, CHARACTER, VOICE, MUSIC)):
        missing = [str(p) for p in (ROOM, CHARACTER, VOICE, MUSIC) if not p.exists()]
        raise FileNotFoundError("Required sample asset(s) missing: " + ", ".join(missing))
    bpy.ops.wm.read_factory_settings(use_empty=True)
    graphics = build_graphics_scene()
    # Render one high-quality image for each timed caption/visual beat, then assemble them
    # in the editor. This avoids rendering hundreds of identical full 3D frames on the laptop.
    captions = [
        (3.6, 6.5, "The open day is nearly here."),
        (6.5, 14.3, "I'm setting up my First Sound Finder game: visitors hear a word, then choose its first sound."),
        (14.3, 17.2, "The first card is apple."),
        (17.2, 25.7, "I know the letter name A -- ay -- but is that the sound at the start of apple?"),
        (25.7, 31.0, "I want to give my visitors a clue they can really use."),
        (31.0, 37.0, "Let's listen! That's why I need a sound clue."),
        (37.0, 45.2, "A picture can help us understand a word, but it can't show us how to read every word."),
        (45.2, 51.6, "Phonics helps us learn the links between speech sounds and written spellings."),
        (51.6, DURATION, "When a word uses spellings we've learned, we can look at them, say their sounds and blend those sounds to read."),
    ]
    write_srt(captions)
    stills = []
    shot_number = 0

    def render_plate(start, end, second):
        nonlocal shot_number
        shot_number += 1
        graphics.frame_set(min(round(second * FPS) + 1, FRAME_END))
        still_path = ROOT / f"storybook_shot_{shot_number:02d}.png"
        graphics.render.filepath = str(still_path)
        bpy.context.window.scene = graphics
        bpy.ops.render.render(write_still=True)
        stills.append((start, end, still_path))

    # A silent opening introduces Adhiraiyan before the voiceover begins at 3.6 seconds.
    render_plate(0.0, 3.6, 1.8)
    for start, end, _caption in captions:
        if start >= 51.6:
            # Keep the final caption continuous while cutting to the next-episode hook.
            render_plate(start, 58.8, 55.2)
            render_plate(58.8, end, 60.9)
        else:
            second = min((start + end) / 2, DURATION - 0.1)
            render_plate(start, end, second)

    edit = build_edit_scene(graphics, stills)
    bpy.ops.wm.save_as_mainfile(filepath=str(ROOT / "Funtastic_English_One_Minute_Sample_DRAFT.blend"))
    bpy.context.window.scene = edit
    edit.frame_set(1)
    edit.render.filepath = str(OUTPUT)
    bpy.ops.render.render(animation=True, scene=edit.name)
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    main()
