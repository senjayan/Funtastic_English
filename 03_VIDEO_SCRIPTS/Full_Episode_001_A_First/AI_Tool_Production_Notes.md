# Episode 001 — AI Tool Production Notes

**Checked:** 21 November 2026  
**Purpose:** plan a continuity-safe production workflow before generation. Product limits and prices can change; recheck the chosen account immediately before paid work. No tool has been selected or authorized for use.

## Current documented capabilities

| Candidate | Verified capability | Implication |
|---|---|---|
| Runway Gen-4.5 | Text-to-video and image-to-video; 2–10 seconds; 12 credits/second; supports 16:9 and other ratios. [Official specifications](https://help.runwayml.com/hc/en-us/articles/46974685288467-Creating-with-Gen-4-5) [Credit guide](https://help.runwayml.com/hc/en-us/articles/15124877443219-How-do-credits-work) | Candidate for selected short motion shots based on approved still references. It cannot create this episode as one generation. Credit use can grow quickly with retries. |
| Runway-hosted Seedance 2.0 | 5–15-second clips; text/image/video/audio inputs; up to 9 image references and limited video/audio references per generation; listed as available on Standard or higher. [Official specifications](https://help.runwayml.com/hc/en-us/articles/50488490233363-Creating-with-Seedance-2-0) | More reference inputs and longer individual clips may help bounded actions, but a 9-minute show still needs many shots and editing. References do not guarantee exact identity or seamless joins. |
| HeyGen Creator / Pro | Current pricing page lists up to 30 minutes/video for Creator and Pro; Creator lists 600 monthly credits and Pro 1,000, with model features varying by plan. [Official pricing](https://www.heygen.com/pricing) | The timeline/export duration limit does not guarantee coherent, consistently animated story video. Video Agent guidance targets short natural scenes, typically 5–10 seconds, and is aimed at knowledge-based explainers. [Official prompting guide](https://help.heygen.com/en/articles/13566094-video-agent-prompting-guide) |
| HeyGen Video Agent usage | Help documentation estimates 60–80 credits/minute for Standard Video Agent and 180–240 credits/minute for Seedance Mode; consumption varies and an estimate is shown before generation. [Official usage guidance](https://help.heygen.com/en/articles/12402907-how-to-get-started-with-video-agent) | Check the account's live estimate before submission. An explainer-oriented route may not meet the project's story-animation/identity standard without substantial asset direction and editing. |

**Cost illustration, not authorization:** 9 minutes of continuous Gen-4.5 at the published 12 credits/second would nominally be 6,480 credits before retries. This is not a recommendation to generate continuous footage. The proposed mixed-media approach reserves model output for selected short action shots. Recheck rates, availability, plans and credits in the account before deciding.

## Recommended pilot approach

Use a **hybrid, editor-led pipeline**. Keep dialogue as one reviewed continuous master; do not attempt to produce all 8–10 minutes as one model output. Build a timed animatic first. Generate only character-motion shots that cannot be made more reliably with authored graphics or controlled 2D movement. Fill the episode with short action clips, held approved key art, prop inserts, custom diagrams, post-produced text, music/foley and deliberate breathing space. Assemble and mix in a timeline editor.

For a bounded visual-consistency proof, a reference-capable image-to-video workflow (Runway Gen-4.5 or Seedance 2.0 where available) is a more direct candidate than asking an explainer agent to invent the whole episode. This recommendation is based on documented inputs and duration limits, not a claim that its output quality is proven. Run one short test only after settings, cost and budget are cleared; review identity and joins before scaling.

HeyGen may be useful for voice assets or timeline assembly if the current connected workflow supports required controls, but it should not be assumed to be the sole animation renderer. Previous free quota status and account features must be checked at use time.

## Order of operations

1. Use source-reviewed script text to create a dialogue track in the selected British English voice and time it. Check the actual audio against the documented pronunciation targets; mark response holds and retain them where a child has an actual task.
2. Make an animatic with stills, exact text cards, rough timing and transitions. Check that pacing reaches 8–10 minutes without filler.
3. Choose one wardrobe, animation/render look, master room view and set layout. Make approved key stills and action start/end frames; use character reference v4 as the identity anchor.
4. Build the clip manifest and prop-state ledger in `Clip_Continuity_Plan_v1.md` from the animatic. Give each shot a unique ID and one action.
5. Check current model access, output settings and per-clip cost; record aggregate expected cost including a bounded retry allowance. Stop if estimate exceeds an authorized budget.
6. Generate a representative test clip only if account access and budget permit. Compare it against v4 and the storyboard. Do not scale if face, glasses, hair, outfit, proportions or set layout drift materially.
7. Generate accepted shots with the same references/settings. Avoid model-generated dialogue, typography and learning labels.
8. Assemble against locked dialogue. Add exact words/letters/captions as graphics, mix sound, and preserve response windows.
9. Check every shot and join against the ledger; repair mismatches with replacement shots, inserts or authored animation. Perform pronunciation, text, pacing, learning and visual QA before marking complete.

## Open variables

- Paid/free production tool and account access; no tool selected.
- Authorized budget and acceptable retry ceiling.
- Human voice/voice reference and British accent target within the broad British English requirement.
- Outfit, animation style, edit software, frame rate, resolution and caption treatment.
- Human pronunciation validation and specialist curriculum check.
- Measured runtime from read-through/animatic. Current ~9:20 is a target, not measured duration.
