# 3D Character Animation Route — Funtastic_English

**Status:** Proposed technical route for evaluation. Not a locked production method.
**Scope:** Find a repeatable, low-cost way to make Adhiraiyan visibly act and speak in coherent 3D scenes, with dialogue, music and subtitles. No generation or external upload is authorised by this note.

## Current modelling state (2026-12-05)

A first local Blender blockout now exists in `experiments/3d_character_model/`. It is built from procedural geometry, references v5 on-device, and includes an editable segmented armature plus basic mouth and blink shape keys. A separate still confirms basic arm/head pose response. The torso and hair cap have received several refinement passes; the Blender scene is organized into collections and a separate pose still tests basic arm/head and facial control response. The result is still visibly rough, with simplified facial geometry, a helmet-like hair mass, primitive limbs and hard joints. It is not a final likeness or production rig.

The immediate modelling work is to improve head/hair/glasses fidelity and replace separated limb components with joined/deformable geometry. Voice remains a separate concern and does not block this modelling work. No paid service, external model-generation service or personal-photo upload was used.

## What the one-minute sample taught us

The sample proved that the current laptop can assemble and render a short local video with voice, music and captions. It is a storyboard animatic: a still cutout, static plates and an adult Hazel scratch voice. It does not prove full 3D character animation, natural childlike performance, facial acting or a suitable pace. Those gaps explain the user feedback that it felt slow and incoherent.

## Proposed production shape

Use one reusable, stylised 3D Adhiraiyan model in Blender, with a body rig, facial controls and a small library of reusable actions. Build scenes as connected cause-and-effect beats in a single location where possible. Make the character perform an action, react, speak, listen and move the story forward; avoid presenting a still character over unrelated cards.

The character model must follow the approved v5 identity anchors (face, hairstyle and glasses). The v5 sheet is a visual reference, not a finished 3D model or animation rig. The model should be custom-matched and reviewed against the sheet before it becomes a reusable asset. Clothing can be separate/swappable meshes. Use generated/procedural assets for tests; do not upload personal photos or voice recordings to external services.

## Candidate pipeline

1. **Character:** Create or obtain one stylised humanoid mesh that is deliberately modelled to match the v5 sheet. Keep it simple enough for the i5-1235U / 8 GB RAM / Intel UHD laptop. A one-time paid model/rig commission is an optional future route, not approved spending.
2. **Body rig and actions:** Test Blender's native rigging/animation workflow first. Reuse a small set of actions (idle, walk, turn, point, pick up, celebrate, think) and hand-key story-specific gestures. Mixamo may supply compatible biped motion clips, subject to checking current terms and testing retargeting on the actual custom model. AccuRIG is a free body-rig candidate, but its FAQ says it strips morph data; do not depend on it to preserve facial shape keys.
3. **Face and speech:** Give the face a small, designed set of mouth shapes, blinks and expressions. Rhubarb Lip Sync is a free/open-source candidate for an initial audio-to-mouth-cue pass; it is a timing aid, not a substitute for checking articulation, expression and phonics. Test it against the exact voice recording and edit cues manually where needed.
4. **Voice:** The existing Hazel voice is not suitable. Evaluate a British English youthful boy-character performance for naturalness, intelligibility, age impression, pronunciation and commercial-use terms. Do not describe a synthetic/adult-performed voice as a real child's voice. Keep dialogue recording separate from animation so the voice can be replaced without rebuilding scenes. Any external voice service, paid plan or voice upload requires a separate explicit decision; no child or family voice recordings go to a provider without explicit authorisation.
5. **Scene assembly:** Build short shots in Blender with motivated transitions, expressive staging, varied shot sizes, clear eyelines and a changing story state. Edit dialogue, music and effects as separate tracks; make subtitles from the final reviewed dialogue. Use a fresh visual/action beat every few seconds for this sample, and retain longer holds only when viewers need thinking time.
6. **Rendering:** Use conservative 720p, 24 fps and Blender EEVEE as a first benchmark, with simple lighting/materials and limited geometry. The earlier 12 fps still-plate sample is not a quality or pacing target. Render a representative 10–15 second character-performance test before estimating a full episode. Record render time, memory, crashes, visual quality and edit time; do not extrapolate from a still-plate render.

## Voice options to compare

- **Local / no-cost first:** audition available licensed local voices only as a technical fallback. The current Hazel sample already fails the desired age impression, so changing pitch alone is not an acceptable fix.
- **External TTS:** compare providers only after checking present voice catalogue, British pronunciation, commercial terms, child-safety/voice policies, privacy, export rights and cost. Prefer a clearly fictional youthful character voice; never clone a real child voice.
- **Specific lead to audition:** Acapela lists UK English voices for children, including Harry, and markets child voices designed for authentic age representation. This is a promising voice candidate, but commercial YouTube/video licensing, expressive range, download/API access and current price must be confirmed directly before use.
- **Human voice actor:** a professional performer able to deliver a youthful, warm British-English character voice is a quality benchmark. This has an ongoing cost and is not currently budget-approved.

No voice option is selected. The target is a convincing young boy character voice; whether it must be an actual child performer or an approved synthetic performance remains **OPEN / TO BE CONFIRMED**. Do not claim a voice is age-eight until listeners confirm that impression.

## Low-cost proof sequence

1. **COMPLETE AS A ROUGH BLOCKOUT:** Blender produced an editable local proxy with approximate hair silhouette, glasses, simple body controls and preliminary facial shape keys. It is labelled **DRAFT - NOT CANONICAL CHARACTER ART**.
2. Refine the model against the locked v5 sheet and replace primitive forms only where needed. Continue checking proportions and materials in front and three-quarter views.
3. A disposable still has exercised an arm pose, head turn, smile and blink. Improve shoulder, elbow, wrist and hip transitions so the character can hold natural gestures without visible gaps.
4. When the silent acting is visually useful, add a separately reviewed voice and test lip-sync. Voice selection is not a prerequisite for further modelling.
5. Render a short speaking test only after the model, local render stability and voice choice are ready. Keep educational content separate until script accuracy review is complete.

## Known constraints and decisions

- Machine baseline: Intel Core i5-1235U, 8 GB RAM, Intel UHD integrated graphics. 3D modeling and animation are feasible as a low-complexity test, but quality and throughput for longer output are unmeasured.
- The sample already confirms Blender 5.3.0 is locally available and short local rendering works. Do not infer that 8–10 minute rendering will be practical until measured.
- Character asset creation and facial rigging are the highest setup effort; once stable, actions, rooms, props, lighting and subtitle templates can be reused.
- **OPEN:** canonical model design approval; who creates the final model; body rig method; facial rig/lip-sync method; voice source; rendering profile; whether any paid service or commission is acceptable.

## External references checked

- Blender describes itself as free/open-source and includes modelling, rigging, animation and rendering: [Blender About](https://www.blender.org/about/).
- Adobe's Mixamo FAQ describes royalty-free use for personal, commercial and non-profit projects and limits auto-rig/animation to biped humanoids: [Mixamo FAQ](https://helpx.adobe.com/be_en/creative-cloud/faq/mixamo-faq.html). Recheck current terms before production.
- Reallusion's AccuRIG FAQ says its rigging process strips superfluous morph data: [AccuRIG FAQ](https://faq.reallusion.com/en/Product/Character-Creator/AccuRIG). This makes it a body-rig candidate only unless a verified facial workflow is added.
- Rhubarb Lip Sync is an open-source command-line tool for deriving mouth cues from voice recordings: [Rhubarb Lip Sync](https://github.com/DanielSWolf/rhubarb-lip-sync). Its output must be reviewed; automatic cues do not ensure expressive or phoneme-perfect animation.
- Acapela's official pages list child voices in UK English, including Harry: [UK English voice catalogue](https://www.acapela-group.com/voices/repertoire/uk-english-text-to-speech-voices/) and [children's voices](https://www.acapela-group.com/voices/children-voices/). Their public pages do not establish commercial video rights or current production pricing, so those remain to be confirmed.
