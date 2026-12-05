# Adhiraiyan 3D Character Draft

**Status:** DRAFT / local blockout. Not approved character artwork and not ready for production.

This editable Blender blockout is built locally from procedural geometry while referencing the locked v5 sheet. Recent modelling passes added a shaped shirt torso, softened the arms, formed an irregular hair cap with fine swept strands, and organized the Blender scene into collections. It approximates the identity cues (child proportions, medium-brown skin, black hair, dark blue rectangular glasses) and uses the v5 teal shirt and navy trousers as a test outfit. No personal photograph was uploaded.

## Files

- `Adhiraiyan_3D_Proxy_DRAFT.blend` — editable Blender scene and character components.
- `Adhiraiyan_3D_Proxy_Front.png` — front view for visual comparison.
- `Adhiraiyan_3D_Proxy_ThreeQuarter.png` — three-quarter studio view.
- `Adhiraiyan_3D_Proxy_PoseTest.png` - disposable raised-arm/head-turn/expression still.
- `render_pose_test.py` - rebuilds a separate pose-test still from the saved draft scene.
- `build_adhiraiyan_proxy.py` — procedural scene and model builder.

## Current controls and limits

- A draft armature includes root, torso, head, arm, leg and foot bones. Separate primitive components are bone-parented, so this is a segmented posing rig rather than a deformation-ready character rig. A still pose confirms the left arm and head can move, while also exposing hard joints and awkward intersections.
- The mouth has `Mouth_Open` and `Smile` shape keys. Each eye has a `Blink` shape key. Smile/blink and bone posing were exercised in a single still; there is no speaking clip.
- Hands, hair, face and clothing are simple geometric forms. There is no finished topology, UV layout, texture set, clothing system, polished facial rig, phoneme set or body-action library.
- Render previews are stills; no animation, voice, lip-sync or video was generated.
- The model is a draft interpretation and must be refined against v5 before use as canonical Adhiraiyan.

## Rebuild

From the workspace root, run:

```powershell
& .\tools\blender\portable\blender-5.3.0-windows-x64\blender.exe --background --python experiments/3d_character_model/build_adhiraiyan_proxy.py
```

This writes the `.blend` and two PNG previews in this folder. Blender logs a thumbnail-cache write warning for a user-profile path in this environment; the project renders and `.blend` were still written successfully.

## Next modelling work

1. Refine the head silhouette, fringe texture and glasses proportions against v5.
2. Replace primitive limbs with cleaner joined/deformable geometry and improve shoulder, elbow and hip transitions.
3. Improve neutral, smile, blink and open-mouth shapes; then test a short silent action with head, eyes and hands.
4. Keep the model labelled DRAFT until visual consistency and rig behaviour are reviewed.

## Silent action test

**Status:** DRAFT technical test. The new scene derives from the local proxy, with the v5 sheet used for visual comparison. The locked v5 sheet remains the character reference.

- `Adhiraiyan_3D_Action_DRAFT.blend` contains the editable four-second animation.
- `Adhiraiyan_3D_Action_DRAFT.avi` contains the silent preview at 640×480 and 12 fps.
- The Start, Gesture and End JPEGs show frames 1, 24 and 48.

Adhiraiyan turns towards a red ball on a stand, raises his arm towards it, then returns his attention to the viewer and smiles. The limb meshes blend weights around the elbows and knees. The glasses, brows and continuous scalp follow the head. There is no dialogue or lip-sync in this test.

Rebuild from the workspace root with:

```powershell
& .\tools\blender\portable\blender-5.3.0-windows-x64\blender.exe --background --python-exit-code 1 --python experiments/3d_character_model/build_action_preview.py
```

Blender renders 48 EEVEE frames at eight samples, packages them with the existing Motion-JPEG AVI writer and retains three reference stills. The proxy source scene and existing pose render are preserved.

### QA

Blender 5.3.0 completed the build and render in 118.7 seconds. The sampled Blender peak working set was approximately 1.84 GiB. The local thumbnail-cache warning did not prevent the scene or video from being written.

Validated the AVI header, all 48 indexed JPEG frames, 640×480 dimensions, 12 fps and the single video stream. Inspected the opening, turn, reach and final pose. The glasses and brows follow the head, the elbow reads as continuous in the reach, and the full character stays in frame. The hand overlaps the ball at peak reach. The shoulders, hips, hair and facial likeness remain rough. Deep knee bends, continuous playback and speech remain unverified. Total spend was $0.

## Revised reach and phonics overlay

**Status:** DRAFT technical comparison. Adhiraiyan gestures towards a procedural apple, then looks back at the viewer. The apple and stand are repositioned so the existing gesture clears them. The clip has no dialogue or sound model.

- `Adhiraiyan_3D_Reach_v2_Plain.mp4` is the revised four-second shot.
- `Adhiraiyan_3D_Reach_v2_Phonics.mp4` uses that same shot and reveals lowercase `a` and `apple` as Adhiraiyan turns towards the prop.
- `Adhiraiyan_3D_Reach_v2_DRAFT.blend` contains the revised 3D scene and the editable overlay timeline. Keep the plain MP4 beside it so the timeline can load the source footage.

The reusable overlay function takes a grapheme, example word and reveal and end frames. The settings here show a short example label. The Episode 001 draft has its own teaching timing, reveal and caption requirements. Both versions use existing local Blender tools; this test did not benchmark HyperFrames.

Rebuild both versions from the workspace root:

```powershell
& .\tools\blender\portable\blender-5.3.0-windows-x64\blender.exe --background --python-exit-code 1 --python experiments/3d_character_model/build_reach_v2.py
```

### QA

The minimum projected horizontal clearance between the hand and the apple, leaf, stem and stand was 13.7 pixels at frame 26, checked across all 48 frames. The overlay is absent from the opening frame and visible in the reach and closing previews. Both MP4s were verified as 640×480 H.264, 48 frames at 12 fps over four seconds, with a single video stream and no audio. The plain shot took about 117 seconds including Blender startup. The successful overlay export and three QA stills took about 2.5 seconds including startup. No spend or external transfer. The shoulder, hip and character likeness remain DRAFT.
