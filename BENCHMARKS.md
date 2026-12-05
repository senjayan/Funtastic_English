# Benchmarks

The tests below are limited engineering benchmarks. Do not infer full-episode performance from them.

## Machine snapshot

- CPU: Intel Core i5-1235U (12th Gen), per user screenshot.
- Memory: 8 GB installed, per screenshot.
- Graphics: Intel UHD Graphics, 128 MB reported graphics memory, per screenshot.
- Blender lists 2 GB VRAM as a Windows minimum. The screenshot's 128 MB value may be dedicated memory on an integrated GPU; usable shared memory and required OpenGL/Vulkan support have not been measured, so GPU compatibility remains unverified.
- Storage: 477 GB total, 240 GB used, per screenshot.
- At inspection: approximately 230.5 GB free on C:; this is a point-in-time measurement.
- CPU logical processor count: 12.
- Live free RAM, GPU API/version, temperatures and power mode: not measured.

## POC results

| Test | Resolution / fps | Render engine | Render duration | Peak memory | Output | QA |
|---|---|---|---|---|---|---|
| Procedural room/apple target | 640×360 / 15 | EEVEE | See main POC row | Not measured | See main POC row | Completed as a 10-second test |
| Quick procedural room/apple | 320×180 / 8 | EEVEE | About 40 seconds from Blender log (40 frames plus three previews) | Not measured | 5-second silent MJPEG AVI, 399,968 bytes | RIFF/AVI structure and 40-frame index validated; first/middle/last previews inspected |
| Refined quick room/apple | 320×180 / 8 | EEVEE, 32 samples | About 85 seconds from Blender log (40 frames plus three previews) | Not measured | 5-second silent MJPEG AVI, 341,966 bytes | RIFF/AVI structure and 40-frame index validated; first/last previews inspected; movement is more readable and less grainy |
| Main procedural room/apple POC | 640×360 / 15 | EEVEE, 16 samples | About 4 min 20 sec from Blender render log (150 frames plus three previews) | Not measured | 10-second silent MJPEG AVI, 3,725,794 bytes | RIFF/AVI structure and 150-frame index validated; first/middle/last previews inspected |
| Quality test room/apple | 1280×720 / 12 | EEVEE, 24 samples | About 4 min 55 sec from Blender render log (60 frames plus three previews) | Not measured | 5-second silent MJPEG AVI, 3,980,562 bytes | RIFF/AVI structure and 60-frame index validated; first and last previews inspected; resolution/detail are clearer, but simple geometry remains |
| Adhiraiyan 3D blockout stills | 900x900 and 720x900 | EEVEE | About 37 seconds for two renders from Blender logs | Not measured | Editable `.blend` plus two PNG stills | Built locally; head/glasses/hair/outfit cues visible, but primitive geometry and rough likeness; pose response is recorded separately |
| Adhiraiyan blockout pose still | 900x900 | EEVEE | About 17 seconds from Blender log | Not measured | One PNG still | Armature moves left arm/head and the mouth/eye shape keys respond; hard segmented joints and awkward intersections remain; no animation or speaking performance |
| One-minute sound sample | 1280x720 / 12 | Blender 5.3.0 EEVEE still plates + VSE | About 53 seconds in Blender log for 11 storyboard plates and H.264/AAC encode; peak memory not measured | Not measured | 63.167-second H.264 MP4, 8,174,362 bytes; AAC audio track 63.189 seconds | MP4 track structure/duration verified; representative plates visually inspected; user feedback received on pacing, scene coherence and adult-sounding voice; exact caption sync/audio balance not independently verified |
| Adhiraiyan silent action test | 640×480 / 12 | Blender 5.3.0 EEVEE, 8 samples | 118.7 seconds including scene build and AVI assembly | 1.84 GiB sampled Blender peak working set | 4 seconds, silent MJPEG AVI, 1,105,306 bytes | 48 indexed frames validated. Representative frames inspected. Continuous playback remains unverified. |
| Revised reach and phonics overlay | 640×480 / 12 | Blender 5.3.0 EEVEE and VSE | ~117 seconds for plain shot; ~2.5 seconds for successful overlay export and QA stills, including startup | Not recorded for complete run | Two four-second H.264 MP4s, 77,852 and 76,141 bytes | 48 frames each; 13.7 px minimum projected hand-to-prop clearance; three representative frames inspected. |

Blender executable check: version command succeeded for Blender 5.3.0 (release build, Windows x64). Earlier silent POCs used JPEG frames and a standard-library MJPEG AVI packer. On 2026-12-05, Blender video output was enabled with `image_settings.media_type = "VIDEO"`; the local sound sample verified H.264/AAC export. `ffprobe` is still unavailable. The 63-second sample uses eleven still storyboard plates and VSE, so its speed must not be extrapolated to full animation or an 8-10 minute episode.

Memory at successful-run preflight: 2.10 GiB for v1, 1.62 GiB for v2, 2.61 GiB for the main POC and 1.93 GiB for the 720p test. Memory after the 720p test and validation: 2.32 GiB available. Peak memory was not sampled. The user confirmed playback of v1 and the 720p quality test; playback for v2 and the main 10-second POC remains to be checked.

Record machine state, Blender version, render settings, elapsed time and observed defects when the test is run. Use one render at a time.
