# Procedural Apple Room POC

**Status: two 5-second quick tests, one 10-second 640×360 test and one 5-second 720p quality test rendered.**

## Scope

The quick tests are each 5 seconds, 320×180 and 8 fps, with no Adhiraiyan, personal photos, text, voice, music or learning claims. Version 1 uses 8 samples; version 2 uses 32 samples and a clearer roll with attached stem and leaf. The main POC is 10 seconds, 640×360 and 15 fps, with 16 EEVEE samples. A separate quality test is 5 seconds at 1280×720, 12 fps and 24 samples. All are technical tests and do not establish a permanent style.

## Run when Blender is available

From the workspace root, run:

```powershell
py automation/studio.py doctor
py automation/studio.py resources
py automation/studio.py experiment blender-poc --quick-test
```

The portable binary is ignored as a local tool; if it is absent on another machine, set `BLENDER_EXE` to a local Blender executable. The script writes a `.blend`, JPEG frames, preview PNGs and silent MJPEG AVI under `experiments/blender_apple_room/output/`. It runs one Blender process at a time and blocks below 0.5 GiB available RAM for quick tests or 1.5 GiB for the full preset. These are conservative project guards, not Blender-published minimums. Output files are ignored by Git.

## Acceptance

All four tests produced and structurally validated silent MJPEG AVIs. The 5-second v1 playback was confirmed by the user. The 720p previews are clearer, while the procedural room and props still have a basic look. Playback confirmation for v2, the main POC and the 720p quality test remains pending. These clips are technical tests only.
