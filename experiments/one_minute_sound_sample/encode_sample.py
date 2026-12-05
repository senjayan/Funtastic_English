"""Re-encode the saved storyboard plates after audio-level adjustments."""
from pathlib import Path
import bpy

ROOT = Path(__file__).resolve().parent
BLEND = ROOT / "Funtastic_English_One_Minute_Sample_DRAFT.blend"
OUTPUT = ROOT / "Funtastic_English_One_Minute_Sound_Sample_DRAFT.mp4"

bpy.ops.wm.open_mainfile(filepath=str(BLEND))
edit = bpy.data.scenes["Sample_Edit"]
for strip in edit.sequence_editor.strips:
    if strip.type == "SOUND" and "procedural music" in strip.name.lower():
        strip.volume = 0.65
    if strip.type == "SOUND" and "voiceover" in strip.name.lower():
        strip.volume = 1.0
edit.render.filepath = str(OUTPUT)
bpy.ops.render.render(animation=True, scene=edit.name)
print(f"Re-encoded {OUTPUT}")
