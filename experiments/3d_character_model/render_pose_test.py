"""Render a disposable still to check the draft armature and face controls."""
import bpy
import math
from pathlib import Path

ROOT=Path(__file__).resolve().parent
bpy.ops.wm.open_mainfile(filepath=str(ROOT/'Adhiraiyan_3D_Proxy_DRAFT.blend'))
arm=bpy.data.objects['Adhiraiyan_Rig | draft controls']
arm.pose.bones['upper_arm.L'].rotation_mode='XYZ'
arm.pose.bones['upper_arm.L'].rotation_euler[2]=math.radians(105)
arm.pose.bones['forearm.L'].rotation_mode='XYZ'
arm.pose.bones['forearm.L'].rotation_euler[2]=math.radians(-35)
arm.pose.bones['head'].rotation_mode='XYZ'
arm.pose.bones['head'].rotation_euler[1]=math.radians(-5)
mouth=bpy.data.objects['Mouth | shape-key control']
mouth.data.shape_keys.key_blocks['Smile'].value=0.8
eye=bpy.data.objects['L eye white']
eye.data.shape_keys.key_blocks['Blink'].value=0.12
scene=bpy.context.scene
scene.render.resolution_x=900; scene.render.resolution_y=900; scene.render.resolution_percentage=100
scene.render.filepath=str(ROOT/'Adhiraiyan_3D_Proxy_PoseTest.png')
bpy.ops.render.render(write_still=True)
print('POSE_TEST_STILL_COMPLETE',scene.render.filepath)
