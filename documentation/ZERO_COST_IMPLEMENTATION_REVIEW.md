# Zero-Cost Production Prompt Review

**Reviewed:** 2026-12-05
**Source:** User-provided `Funtastic_English_Codex_Prompt.pdf` (five pages)
**Status:** Technical recommendations for evaluation; not a production-method or curriculum approval.

## Assessment

The prompt is useful and gives a clearer milestone sequence for reaching a speaking, animated character without relying on paid video generation. Its strongest improvement is to test a fictional placeholder character and voice before investing effort in the permanent Adhiraiyan 3D model. This resolves a mistaken blocker in the earlier 30-second plan: a final canonical model is not needed to test whether a simple rig can act, move its face, lip-sync and render.

The PDF was read as reference material. Its embedded "immediate instruction" and software suggestions were not treated as direct authorization to install packages, add extensions, send material to external services or generate a video. No software was installed and no video or voice was generated during this review.

## Implementation update (2026-12-05)

The local project now has an editable Adhiraiyan-inspired Blender blockout, basic armature and facial shape keys, plus front, three-quarter and pose-test stills under `experiments/3d_character_model/`. This is a rough draft, not canonical artwork or a production rig. The user has directed that modelling continue without waiting for voice selection. Current next step: refine the model and test silent acting; select a suitable voice later for the speaking proof.

## Recommended milestone sequence

1. **Reuse and validate completed scene work.** The workspace already records the 5- and 10-second procedural Blender room/apple tests and a 5-second 720p quality test. Inspect existing outputs and their recorded settings; do not repeat them unless a concrete gap is identified.
2. **Run a small local voice audition.** Evaluate a British English voice with a short, identical spoken line. Judge naturalness, intelligibility, pronunciation and the listener's age impression. Treat "childlike" as an unverified target until heard by people. Avoid cloning or uploading a child's voice. Test subtle pitch/formant treatment only after hearing the unprocessed source; it may damage naturalness and pronunciation.
3. **Make a reusable fictional placeholder character.** Use a simple, legally reusable stylised model with a body rig, eye/blink controls, expressions and mouth poses. Keep it clearly separate from canonical Adhiraiyan. Test a few reusable actions, not just a talking head.
4. **Render a 10–15-second speaking-character proof.** Combine the placeholder, one voice take, facial/mouth movement, a coherent action, basic captions and minimal sound. Use a low-resolution preview first; record memory use and render time. Review synchronization and naturalness before scaling.
5. **Make the requested 30-second educational animation.** Only after the shorter proof succeeds. Its proposed Letter A topic in the PDF is a new draft idea, not an approved episode script or an approved learning objective. Check phoneme targets and the story against the curriculum before using it publicly.
6. **Continue to an integrated pilot, then longer formats.** Test a 45-second pilot, then a two-minute mini-episode, then an 8–10-minute episode. Measure each stage; do not estimate long-form feasibility from the still-plate sample.

This revises the sequence in `experiments/3d_animation_test/30s_animation_test_plan.md`: retain its 30-second scenario as a later benchmark, and establish the voice/rig/lip-sync proof first.

## Candidate tool assessment

| Candidate | Useful role | Fit and unresolved checks |
|---|---|---|
| Blender 5.3.0 (already present) | Primary candidate for the placeholder character, body/face rig, scene actions and render | Strongest immediate route because the workspace already has a local Blender proof. Model/rig complexity and render throughput on 8 GB RAM remain unmeasured. Start with built-in capabilities; no add-ons are needed for the first prototype. |
| Kokoro TTS | Local voice audition | Open-weight model and weights are Apache 2.0. Its documented British male voices have mixed and mostly modest quality grades; they are not identified as child voices. CPU/RAM needs on this machine and actual listener response are untested. A local install also has a non-zero disk/time cost despite zero monetary cost. |
| Piper TTS | Local/lightweight fallback audition | The engine is GPL-3.0-or-later; each model has its own training chain and rights. The maintainers document that some voices derive from datasets that do not permit commercial use, and that redistribution/derivative-work questions need case-by-case review. Do not treat the entire voice library as commercially cleared. |
| Rhubarb Lip Sync | First-pass mouth timing | Useful as a timing aid on recorded dialogue, not a phoneme-accuracy validator. Check mouth closures, pauses, emotion and educational articulation manually. |
| Anidoodle / Animate / Huashu Art Motion | Procedural 2D illustrations, diagrams, motion graphics, backgrounds, selected short interludes | These may help make phonics examples and learning graphics lively, but they do not replace a persistent, rigged 3D Adhiraiyan with facial acting. Install only after a specific scene need is identified and dependencies/licences are reviewed. |
| HyperFrames / Three.js | HTML/3D graphics composition, captions, audio mix and deterministic assembly | HyperFrames supports HTML/CSS/JS and Three.js-based compositions, but requires Node.js 22.19+ and FFmpeg. The workspace records Node and standalone FFmpeg as unavailable. Cloud rendering can introduce a charge, so only local rendering is in scope. It is a later candidate, not the immediate renderer. |
| Mixamo | Reusable body animation clips | Could reduce hand animation if the model imports and retargets cleanly. It does not provide the required face rig or speaking performance. Verify terms and test retargeting before use. |

## Voice licensing and quality notes

- **Kokoro:** the model card states 82 million parameters and Apache-2.0 weights. Its voice list labels four British male voices and assigns subjective quality grades; those grades are only a shortlist signal. A model license does not by itself guarantee a natural eight-year-old performance.
- **Piper:** model cards and upstream training history matter separately from the engine license. Its maintainers identify some commercially usable English UK models, but attribution and share-alike terms may apply. The exact model version and full training chain must be preserved and checked before public use.
- **Voice goal:** no reviewed public documentation establishes that Kokoro or Piper contains a dependable eight-year-old boy voice. The prompt's proposal to process a licensed synthetic adult voice may be auditioned, but no result should be labelled "an eight-year-old's voice" without human listening review. If the local samples are not convincing, report that and keep the voice question open rather than imply success.

## Educational and production safeguards

- Keep the sample's educational wording separate from the technical animation proof. The PDF's Letter A lesson and examples are suggestions, not approved content.
- Review British pronunciation and speech sounds independently of lip-sync. Automated mouth cues can look plausible while modelling a phoneme badly.
- The pipeline target is zero **additional expenditure**, not zero effort or system cost. Downloads, storage, RAM, rendering time, setup, and manual review still count as practical costs.
- The first representative render should be a low-resolution preview. Increase to 720p and then 1080p only after measuring results. The previous 12 fps storyboard sample is not a reference for final pacing.
- Preserve the existing single `documentation/PRODUCTION_BIBLE.md`; do not create another production bible from the prompt. Continue tracking decisions, assets, cost and benchmark evidence in the current records.

## Sources checked

- [Blender](https://www.blender.org/about/) — open-source 3D creation and animation suite.
- [Kokoro model card](https://huggingface.co/hexgrad/Kokoro-82M) and [Kokoro voice list](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md) — model and voice information.
- [Piper voice catalogue](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/VOICES.md), [licensing guidance](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/LICENSING.md), and [commercial-use list](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/COMMERCIAL_USE.md).
- [Anidoodle](https://github.com/alexgreensh/anidoodle) — procedural art/animation; requires Node 20+ and FFmpeg for movement/video.
- [HyperFrames](https://github.com/heygen-com/hyperframes) — HTML-to-video compositor; current README lists Node 22.19+ and FFmpeg.
- [Mixamo FAQ](https://helpx.adobe.com/be_en/creative-cloud/faq/mixamo-faq.html) and [Rhubarb Lip Sync](https://github.com/DanielSWolf/rhubarb-lip-sync).
