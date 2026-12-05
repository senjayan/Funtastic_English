# Asset Registry

| Asset | Location | Source | Status / use |
|---|---|---|---|
| Adhiraiyan v5 character sheet | `01_CHARACTER_BIBLE/Character_References/Adhiraiyan_Reference_v5_Character_Sheet.png` | User-approved reference | Locked identity reference; do not alter. Used on-device for visual comparison during the character blockout; not uploaded. |
| Procedural apple-room scene recipe | `engines/blender/scripts/create_apple_room_poc.py` | Project-generated script | Tested in Blender 5.3.0 for two 5-second variants and the 10-second 640×360 preset. |
| Quick test video | `experiments/blender_apple_room/output/apple_room_quick_test.avi` | Procedural Blender scene and JPEG frames | Generated locally; 5 seconds, silent MJPEG, 320×180 at 8 fps. Technical proof only. |
| Quick test native scene | `experiments/blender_apple_room/output/apple_room_quick_test.blend` | Procedural Blender scene | Generated locally for inspection/revisions. |
| Quick test previews and frames | `experiments/blender_apple_room/output/` | Procedural Blender renders | First/middle/last PNG previews plus 40 JPEG frames. |
| Refined quick test video | `experiments/blender_apple_room/output/apple_room_quick_test_v2.avi` | Procedural Blender scene and JPEG frames | Generated locally; 5 seconds, silent MJPEG, 320×180 at 8 fps, stronger apple roll and 32 samples. User playback confirmation pending. |
| Refined quick test native scene | `experiments/blender_apple_room/output/apple_room_quick_test_v2.blend` | Procedural Blender scene | Generated locally for inspection/revisions. |
| 10-second room/apple video POC | `experiments/blender_apple_room/output/apple_room_poc.avi` | Procedural Blender scene and JPEG frames | Generated locally; 10 seconds, silent MJPEG, 640×360 at 15 fps. User playback confirmation pending. |
| 10-second POC native scene | `experiments/blender_apple_room/output/apple_room_poc.blend` | Procedural Blender scene | Generated locally for inspection/revisions. |
| 10-second POC previews and frames | `experiments/blender_apple_room/output/` | Procedural Blender renders | First/middle/last PNG previews plus 150 JPEG frames. |
| 720p quality test video | `experiments/blender_apple_room/output/apple_room_quality_test_v1.avi` | Procedural Blender scene and JPEG frames | Generated locally; 5 seconds, silent MJPEG, 1280×720 at 12 fps and 24 EEVEE samples. User confirmed playback and quality. |
| 720p quality test native scene | `experiments/blender_apple_room/output/apple_room_quality_test_v1.blend` | Procedural Blender scene | Generated locally for inspection/revisions. |
| 720p quality test previews and frames | `experiments/blender_apple_room/output/` | Procedural Blender renders | First/middle/last PNG previews plus 60 JPEG frames. |

| Adhiraiyan 3D blockout scene | `experiments/3d_character_model/Adhiraiyan_3D_Proxy_DRAFT.blend` | Built locally with Blender from procedural geometry, referencing v5 on-device | DRAFT only; segmented posing rig and rudimentary facial shape keys, not a finished or approved character model. |
| Adhiraiyan 3D blockout previews | `experiments/3d_character_model/Adhiraiyan_3D_Proxy_Front.png`; `Adhiraiyan_3D_Proxy_ThreeQuarter.png` | Blender renders from the draft model | Still previews only; reviewed for basic proportions; substantial v5 likeness and geometry refinement remains. |
| Adhiraiyan 3D blockout builder | `experiments/3d_character_model/build_adhiraiyan_proxy.py` | Project-generated procedural Blender script | Rebuilds the draft `.blend` and preview stills locally. |
| Adhiraiyan 3D pose test | `experiments/3d_character_model/Adhiraiyan_3D_Proxy_PoseTest.png` | Local Blender pose with a raised arm, head turn, smile and partial blink | Technical still only; confirms basic armature/shape-key response and reveals rough segmented joints. |

| One-minute local sound sample | `experiments/one_minute_sound_sample/Funtastic_English_One_Minute_Sound_Sample_DRAFT.mp4` | Blender VSE with local still plates, scratch voice and procedural music | Test only; 63.167 seconds, 1280x720 / 12 fps, H.264 video + AAC audio; not an approved episode. |
| Sample subtitle sidecar | `experiments/one_minute_sound_sample/Funtastic_English_One_Minute_Sample_DRAFT.srt` | Timed from the DRAFT v4 scratch read-through | Initial caption timing estimate; user feedback on the sample is recorded, but exact subtitle timing remains unverified. |
| Sample native Blender project and build scripts | `experiments/one_minute_sound_sample/` | Local Blender/Python scripts and project assets | Rebuildable test setup; no production pipeline decision implied. |
| Derived v5 front cutout | `experiments/one_minute_sound_sample/Adhiraiyan_v5_front_cutout_test.png` | Local crop/key from the locked `Adhiraiyan_Reference_v5_Character_Sheet.png` | Test-only; face, hair and glasses not redesigned. Do not replace the canonical reference. |
| Temporary voice and music WAVs | `experiments/one_minute_sound_sample/voiceover_hazel_uk_temporary.wav`; `procedural_music_bed.wav` | Existing local Hazel UK scratch read-through; original procedural tone bed | Technical test only. Hazel is an adult voice, not the approved boy voice target. |
| Adhiraiyan silent action test | `experiments/3d_character_model/Adhiraiyan_3D_Action_DRAFT.blend`, matching AVI and three JPG previews | Local Blender derivative of the procedural proxy | DRAFT, four-second single-shot rig test. Builder: `build_action_preview.py`. |
| Revised Adhiraiyan reach and phonics overlay | `experiments/3d_character_model/Adhiraiyan_3D_Reach_v2_*` and `build_reach_v2.py` | Local Blender shot and editable Video Sequence Editor overlay | DRAFT; plain and overlay MP4s, 48 frames each. |

Do not add personal photos or voice samples to technical test assets. Record licence/provenance for any future external asset before production use.
