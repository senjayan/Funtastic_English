"""Procedural silent room/apple test. Run only inside Blender 4.x+.

The output is an engineering proof, not a project style lock or episode asset.
"""
import argparse
import math
import os
import sys

import bpy
from mathutils import Vector


def args_after_separator():
    argv = sys.argv
    return argv[argv.index("--") + 1:] if "--" in argv else []


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--quick-test", action="store_true")
    parser.add_argument("--refined-test", action="store_true")
    parser.add_argument("--quality-test", action="store_true")
    return parser.parse_args(args_after_separator())


def material(name, color, roughness=0.7, metallic=0.0):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1.0)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    return mat


def cube(name, location, scale, mat, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(mat)
    if bevel:
        mod = obj.modifiers.new("Soft edges", "BEVEL")
        mod.width = bevel
        mod.segments = 2
        obj.modifiers.new("Weighted corner normals", "WEIGHTED_NORMAL")
    return obj


def point_at(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()


def area_light(name, loc, target, energy, size, color):
    data = bpy.data.lights.new(name, "AREA")
    data.energy = energy
    data.shape = "DISK"
    data.size = size
    data.color = color
    obj = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(obj)
    obj.location = loc
    point_at(obj, target)
    return obj


def build_scene(out, quick_test=False, refined_test=False, quality_test=False):
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for datablocks in (bpy.data.materials, bpy.data.curves, bpy.data.cameras, bpy.data.lights):
        for block in list(datablocks):
            if block.users == 0:
                datablocks.remove(block)

    wall = material("Warm ivory", (0.77, 0.70, 0.56))
    floor = material("Muted teal floor", (0.105, 0.25, 0.25))
    wood = material("Honey wood", (0.42, 0.21, 0.09))
    trim = material("Golden trim", (0.75, 0.43, 0.12), metallic=0.1)
    apple_mat = material("Apple red", (0.72, 0.035, 0.025), roughness=0.28)
    leaf_mat = material("Leaf green", (0.08, 0.27, 0.06), roughness=0.55)
    blue = material("Book blue", (0.08, 0.24, 0.45))
    cream = material("Book cream", (0.89, 0.79, 0.58))

    cube("Floor", (0, 0, -0.18), (8, 7, 0.35), floor, 0.08)
    cube("Back wall", (0, 3.35, 2.25), (8, 0.25, 4.8), wall, 0.04)
    cube("Left wall", (-3.85, 0.1, 2.25), (0.25, 6.7, 4.8), wall, 0.04)
    cube("Baseboard", (0, 3.17, 0.18), (7.8, 0.1, 0.28), trim, 0.03)
    cube("Window frame", (-2.0, 3.17, 2.6), (1.7, 0.12, 2.1), wood, 0.06)
    cube("Window light", (-2.0, 3.08, 2.62), (1.48, 0.04, 1.88), material("Window pale blue", (0.34, 0.65, 0.72)), 0.02)
    cube("Window mullion vertical", (-2.0, 3.02, 2.62), (0.055, 0.06, 1.92), cream, 0.01)
    cube("Window mullion horizontal", (-2.0, 3.02, 2.62), (1.52, 0.06, 0.055), cream, 0.01)

    cube("Tabletop", (0.3, 0.35, 1.35), (3.35, 1.6, 0.2), wood, 0.1)
    for x in (-1.0, 1.6):
        for y in (-0.2, 0.9):
            cube("Table leg", (x, y, 0.68), (0.16, 0.16, 1.25), wood, 0.035)
    cube("Book lower", (-0.8, 0.2, 1.49), (0.9, 0.58, 0.12), blue, 0.04)
    cube("Book upper", (-0.73, 0.2, 1.59), (0.86, 0.55, 0.08), cream, 0.035)
    cube("Pencil", (0.9, 0.12, 1.48), (0.85, 0.055, 0.055), trim, 0.02).rotation_euler[1] = -0.08

    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, radius=0.43, location=(0.55, 0.35, 1.92))
    apple = bpy.context.object
    apple.name = "Apple"
    apple.scale = (1.0, 0.94, 1.08)
    apple.data.materials.append(apple_mat)
    for poly in apple.data.polygons:
        poly.use_smooth = True
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.055, depth=0.25, location=(0.55, 0.35, 2.42))
    stem = bpy.context.object
    stem.name = "Apple stem"
    stem.data.materials.append(wood)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=0.16, location=(0.75, 0.35, 2.41))
    leaf = bpy.context.object
    leaf.name = "Apple leaf"
    leaf.scale = (1.5, 0.55, 0.28)
    leaf.rotation_euler[1] = -0.35
    leaf.data.materials.append(leaf_mat)
    for poly in leaf.data.polygons:
        poly.use_smooth = True

    if refined_test or quality_test:
        # Keep the stem and leaf attached so they rotate with the apple.
        for detail in (stem, leaf):
            world_matrix = detail.matrix_world.copy()
            detail.parent = apple
            detail.matrix_world = world_matrix

    # Refined test: a clearly readable, short roll followed by a hold.
    # The first version's stem/leaf are independent; retain its original motion for comparison.
    motion = ((1, (0.55, 0.35, 1.92), 0), (12, (0.68, 0.35, 1.92), 0.30),
              (28, (1.08, 0.35, 1.92), 1.22), (34, (1.08, 0.35, 1.92), 1.22),
              (40, (1.08, 0.35, 1.92), 1.22)) if refined_test else (
              (1, (0.55, 0.35, 1.92), 0), (36, (0.68, 0.35, 1.84), 0.48),
              (66, (0.87, 0.35, 1.80), 1.08), (82, (0.88, 0.35, 1.80), 1.12),
              (150, (0.88, 0.35, 1.80), 1.12))
    for frame, loc, angle in motion:
        apple.location = loc
        apple.rotation_euler[1] = angle
        apple.keyframe_insert(data_path="location", frame=frame)
        apple.keyframe_insert(data_path="rotation_euler", frame=frame)
    if not refined_test and not quality_test:
        for frame, loc in ((1, (0.55, 0.35, 2.42)), (150, (0.88, 0.35, 2.30))):
            stem.location = loc
            stem.keyframe_insert(data_path="location", frame=frame)
        for frame, loc in ((1, (0.75, 0.35, 2.41)), (150, (1.08, 0.35, 2.29))):
            leaf.location = loc
            leaf.keyframe_insert(data_path="location", frame=frame)

    camera_data = bpy.data.cameras.new("POC Camera")
    camera = bpy.data.objects.new("POC Camera", camera_data)
    bpy.context.collection.objects.link(camera)
    camera.location = (4.4, -8.4, 4.15)
    point_at(camera, (0.15, 0.7, 1.55))
    camera.data.lens = 45
    camera.keyframe_insert(data_path="location", frame=1)
    camera.location = (3.6, -7.6, 3.7)
    point_at(camera, (0.25, 0.7, 1.55))
    camera.keyframe_insert(data_path="location", frame=150)
    scene = bpy.context.scene
    scene.camera = camera

    area_light("Window key", (-2.2, 1.7, 4.3), (0, 0, 1.2), 480, 4.0, (1.0, 0.78, 0.53))
    area_light("Soft fill", (2.5, -3.5, 3.8), (0.2, 0.5, 1.5), 250, 3.0, (0.62, 0.77, 1.0))
    scene.world.color = (0.16, 0.16, 0.16)
    engine_ids = {item.identifier for item in scene.render.bl_rna.properties["engine"].enum_items}
    scene.render.engine = "BLENDER_EEVEE" if "BLENDER_EEVEE" in engine_ids else "BLENDER_EEVEE_NEXT"
    scene.eevee.taa_render_samples = 16
    scene.render.resolution_x = 1280 if quality_test else (320 if quick_test else 640)
    scene.render.resolution_y = 720 if quality_test else (180 if quick_test else 360)
    scene.render.resolution_percentage = 100
    scene.render.fps = 12 if quality_test else (8 if quick_test else 15)
    scene.frame_start = 1
    scene.frame_end = 60 if quality_test else (40 if quick_test else 150)
    scene.eevee.taa_render_samples = 24 if quality_test else (32 if refined_test else (8 if quick_test else 16))
    scene.render.image_settings.file_format = "PNG"
    scene.render.film_transparent = False
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "Medium High Contrast"
    scene.render.filepath = os.path.join(out, "frame_")
    scene.render.image_settings.color_mode = "RGB"

    os.makedirs(out, exist_ok=True)
    scene.frame_set(1)
    suffix = "quality_test_v1" if quality_test else ("quick_test_v2" if refined_test else ("quick_test" if quick_test else "poc"))
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, "apple_room_%s.blend" % suffix))
    # Render only three preview stills first to make image QA possible without a long encode.
    preview_frames = (1, 30, 60) if quality_test else ((1, 20, 40) if quick_test else (1, 75, 150))
    for frame in preview_frames:
        scene.frame_set(frame)
        scene.render.filepath = os.path.join(out, "preview_%s_%03d.png" % (suffix, frame))
        bpy.ops.render.render(write_still=True)
    # Render a JPEG frame sequence. A small stdlib muxer assembles an AVI when
    # this Blender build does not include FFmpeg support.
    scene.render.image_settings.file_format = "JPEG"
    scene.render.image_settings.quality = 82
    scene.render.filepath = os.path.join(out, "frame_%s_" % suffix)
    bpy.ops.render.render(animation=True)
    print("POC scene and PNG frame sequence written to", out)


if __name__ == "__main__":
    options = parse_args()
    build_scene(os.path.abspath(options.output_dir), quick_test=options.quick_test,
                refined_test=options.refined_test, quality_test=options.quality_test)
