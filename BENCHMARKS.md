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

Blender executable check: version command succeeded for Blender 5.3.0 (release build, Windows x64). Initial attempts exposed API/build differences (engine identifier and no FFmpeg image output); the scene was adapted to EEVEE and JPEG frames, then packed into a silent MJPEG AVI. The final small run completed with no render errors. The low-resolution previews are visibly grainy and apple movement is subtle; improve before any style or production decision.

Memory at successful-run preflight: 2.10 GiB for v1, 1.62 GiB for v2, 2.61 GiB for the main POC and 1.93 GiB for the 720p test. Memory after the 720p test and validation: 2.32 GiB available. Peak memory was not sampled. The user confirmed playback of v1 and the 720p quality test; playback for v2 and the main 10-second POC remains to be checked.

Record machine state, Blender version, render settings, elapsed time and observed defects when the test is run. Use one render at a time.
