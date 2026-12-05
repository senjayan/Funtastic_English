# Decision Log

| Date | Decision / observation | Status | Rationale / next action |
|---|---|---|---|
| 2026-12-04 | Use $0 additional spend as the default for this technical exploration. | User-directed constraint | No paid API, cloud rendering, credits or purchases. |
| 2026-12-04 | Keep current project overview as the authority for project, curriculum and creative decisions. | Accepted working rule | Technical documents must not create duplicate approvals. |
| 2026-12-04 | Treat premium/stylised 3D as a temporary test direction only. | OPEN / not approved as permanent style | The project overview leaves final animation style open. |
| 2026-12-04 | Initial procedural POC target: simple room and apple, 10 seconds, 640×360 at 15 fps. | PROPOSED test parameters | Conservative and reversible; benchmark before any episode application. |
| 2026-12-04 | No character, personal photo, external voice upload, dialogue or educational text in POC. | Test constraint | Avoid privacy exposure and preserve focus on engine feasibility. |
| 2026-12-04 | Blender was absent during initial inspection; Blender 5.3.0 portable was later obtained and its version verified. | RESOLVED | Free official portable archive is kept in the ignored local `tools/blender/` directory. |
| 2026-12-04 | Workspace is not a Git repository; `.git` is read-only under current permissions. | OBSERVED / BLOCKED | Request permission only if repository initialization is required after safe prep. |
| 2026-12-04 | A 5-second, 320×180, 8 fps local scene test is sufficient for the initial engine feasibility check. | USER REQUEST / COMPLETED | Generated a silent MJPEG AVI from 40 EEVEE frames; this is a technical proof only. |
| 2026-12-04 | Refine the initial test without increasing output dimensions/duration before scaling up. | WORKING ITERATION / COMPLETED | V2 raises EEVEE samples to 32, attaches apple details and makes the roll more visible; playback check pending. |
| 2026-12-04 | Blender build has no FFmpeg output support, so quick test is packaged as MJPEG AVI with a standard-library muxer. | OBSERVED | No external encoder/dependency needed for the small test; other delivery formats remain open. |
| 2026-12-04 | Run the planned 10-second 640×360, 15 fps procedural POC after the low-resolution tests succeed. | USER-AUTHORISED WORK / COMPLETED | Rendered 150 frames locally with no paid service; silent MJPEG AVI and native Blender scene saved. |
| 2026-12-04 | User reported that video quality was low; create a separate higher-resolution comparison test. | USER FEEDBACK / TEST COMPLETED | Rendered 5 seconds at 1280×720, 12 fps and 24 samples. This improves pixel clarity but does not solve the simple geometry/look limitation. |
| 2026-12-04 | User confirmed the 720p quality test worked very well. | USER FEEDBACK / CONFIRMED | Continue toward character, voice, captions and audio integration tests; keep final visual style and production workflow open. |
