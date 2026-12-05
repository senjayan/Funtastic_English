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
| 2026-12-04 | The initial silent quick tests were packaged as MJPEG AVI with the standard-library muxer. | Historical workflow observation | Later Blender testing found built-in FFmpeg H.264/AAC export; see the 2026-12-05 sound sample. |
| 2026-12-04 | Run the planned 10-second 640×360, 15 fps procedural POC after the low-resolution tests succeed. | USER-AUTHORISED WORK / COMPLETED | Rendered 150 frames locally with no paid service; silent MJPEG AVI and native Blender scene saved. |
| 2026-12-04 | User reported that video quality was low; create a separate higher-resolution comparison test. | USER FEEDBACK / TEST COMPLETED | Rendered 5 seconds at 1280×720, 12 fps and 24 samples. This improves pixel clarity but does not solve the simple geometry/look limitation. |
| 2026-12-04 | User confirmed the 720p quality test worked very well. | USER FEEDBACK / CONFIRMED | Continue toward character, voice, captions and audio integration tests; keep final visual style and production workflow open. |
| 2026-12-05 | Render a roughly one-minute local sample with sound. | USER REQUEST / TEST COMPLETED | 63.167-second H.264/AAC sample uses storybook still plates, v5 cutout, temporary Hazel UK scratch voice, captions and procedural music; no spend. This does not approve an episode, voice, visual style or pipeline. |
| 2026-12-05 | A rough local Adhiraiyan-inspired 3D blockout and one basic pose still were created; the user asked to continue modelling without waiting for voice selection. | DRAFT technical work only | Refine v5 likeness and limb/face geometry; this does not approve the model or lock a production style. |

| 2026-12-05 | Use a four-second, single-shot glance and gesture towards a ball to check the local proxy rig. | DRAFT technical test | Reversible acting and framing choices. Final character design and production route remain open. |
| 2026-12-05 | Use the existing Blender sequencer for the first reusable phonics overlay comparison. | DRAFT technical test | Same rendered shot in both versions. HyperFrames remains an assembly candidate. |
