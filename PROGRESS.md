# Progress

**Last updated:** 2026-12-05

## Completed

- Established and documented the Funtastic_English technical workspace and core project boundaries.
- Confirmed Python 3.13, Git and the portable Blender 5.3.0 installation are available.
- Rendered the earlier 5-second and 10-second silent procedural room/apple POCs, plus the user-confirmed 720p quality test. Their files remain under `experiments/blender_apple_room/output/`.
- Prepared and rendered a 63-second local sound sample at `experiments/one_minute_sound_sample/`. It uses the locked v5 reference as a still cutout, the existing activity-room background, eleven storyboard plates, burned-in captions plus an SRT sidecar, a temporary British Hazel scratch voice and a locally generated music bed.
- Verified the sample MP4 contains H.264 video and AAC audio streams: video 63.167 seconds at 1280x720 / 12 fps; audio 63.189 seconds. The output is 8,174,362 bytes.
- Inspected representative sample frames. The sample is a cut-based storybook animatic, not full character animation or an approved episode.
- No paid generation, cloud rendering, external media upload or added software was used for the sample.
- Built a local editable Adhiraiyan 3D blockout in Blender from procedural geometry, using v5 as an on-device reference. It has a draft segmented armature, mouth and blink shape keys, and front/three-quarter still renders. This is a rough DRAFT, not approved artwork or a deformation-ready rig; no animation, voice, lip-sync or video was generated.
- Refined the procedural blockout with a cleaner torso profile, custom hair-cap edge and fine strands, then rendered a separate raised-arm/head-turn/expression still. The pose shows the armature and basic mouth/eye shape controls respond, while exposing crude joints and awkward intersections. It remains a visual/rigging DRAFT, not a production-ready model.

## Open / not complete

- User review has been received: the sample looked nice, but did not feel like a natural animated video; pacing felt slow, scenes lacked coherence, and the voice did not sound like a child. The assistant did not independently listen to the final file; exact caption sync and audio balance remain unverified.
- The temporary Hazel voice is an adult voice and does not meet the approved approximately eight-year-old boy voice target. Final voice source/provider remains open.
- Adhiraiyan has no production rig or full animation in this local sample. The cutout is a test derived from the locked v5 reference only.
- The captions are an initial timing estimate. The excerpt is from Episode 001 `Script_Draft_v4.md`, which remains DRAFT; no script or storyboard approval is implied.
- Final animation style and reusable production pipeline remain open. Full 8-10 minute render performance is not benchmarked.
- The current working copy is `C:\Users\senja\Documents\Funtastic_English`, connected to `origin/main`. Current documentation and experiment changes are present there as uncommitted local changes; nothing has been pushed. The older OneDrive worktree remains a separate copy.
- Live free RAM, GPU support, peak memory, thermals and sustained render performance remain unmeasured.
- User feedback: the one-minute sample looks nice but does not feel like a natural animated video; Adhiraiyan should visibly act and speak in a youthful child voice, and the sample feels slow with weak scene coherence.
- A proposed Blender-based 3D character route is documented in `documentation/3D_CHARACTER_ANIMATION_ROUTE.md`. The procedural blockout and one pose still are tested; the route remains a draft, not a production-method decision. The target voice, facial rig, reusable body-action set and render performance remain unresolved.
- Prepared a 30-second action-driven performance plan in `experiments/3d_animation_test/30s_animation_test_plan.md`. It remains a technical-test draft. A rough 3D blockout and one pose still now exist, but there is no production-ready model, continuous animation or suitable selected voice; no 30-second video has been rendered.
- Reviewed the user-provided five-page zero-cost implementation prompt. It recommends a better staging order: reuse the completed procedural room test, audition local voices, build a fictional placeholder rig, prove a 10–15-second speaking character, and only then attempt the 30-second educational animation. The sequence and tool findings are recorded in `documentation/ZERO_COST_IMPLEMENTATION_REVIEW.md`.
- The current blockout is a draft interpretation of the locked v5 anchors, not canonical artwork. Its face, hair and limbs need significant refinement. The user has directed that character modelling continue without waiting for voice selection.


## Latest local character test

- Built a separate editable DRAFT with weighted elbow and knee meshes, a reshaped swept scalp, finer glasses rims and head parenting for the glasses and brows.
- Rendered a four-second silent shot in which Adhiraiyan turns towards a ball, gestures and settles into a smile. See the [character test record](experiments/3d_character_model/README.md#silent-action-test) for QA.

## Revised reach and overlay

- Repositioned the target and stand, reshaped the target into an apple and checked the hand-to-prop screen-space gap over all 48 frames.
- Rendered and validated both four-second MP4s and saved an editable Blender timeline for a shared-shot comparison with a timed lowercase `a` and `apple` overlay. The [reach and overlay test record](experiments/3d_character_model/README.md#revised-reach-and-phonics-overlay) contains the rebuild command and QA.

## Next actions

1. Refine the draft head, fringe, glasses and child proportions against the locked v5 sheet.
2. Replace or reshape segmented limb pieces and test natural poses without visible gaps.
3. Review the revised gesture in continuous playback and test deeper joint bends before adding speech.
4. When the character is ready for speech, select and listen to a suitable British-English boy-character voice; confirm rights and cost before any paid service.
5. Keep all work in the local Documents copy; nothing has been pushed to GitHub.

## Current status

A 63-second local cut-based audio/subtitle sample and a rough editable 3D Adhiraiyan blockout are **TECHNICAL TESTS ONLY**. The blockout has basic segmented armature and facial shape-key controls; one still pose is rendered. It is not an approved character model, final style, finished animation or episode. The latest modelling pass adds a separate four-second silent motion test. Voice and final episode production remain OPEN. No paid services or external media uploads were used.
