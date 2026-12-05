# Episode 001 — Local Scratch Read-Through Timing

**Status:** MEASURED TIMING REFERENCE — NOT FINAL PERFORMANCE OR PRONUNCIATION APPROVAL  
**Script:** `Script_Draft_v3.md` dialogue, with scene headings reflowed in `Script_Draft_v4.md`  
**Audio:** `Readthrough_Scratch_Hazel_UK_v1.wav`  
**Created:** 22 November 2026

## Method

The full dialogue was synthesized locally with the installed Microsoft Hazel Desktop voice (English, Great Britain) through Windows SAPI. It costs nothing and was not sent to an external service. SAPI rate was `-3`; 788 spoken words were counted, with 36 seconds of explicit response/action pauses preserved. IPA `/æ/` instructions were encoded as a short SAPI phoneme cue so the scratch track did not read slash notation aloud. This is a timing model only: the local SAPI phoneme mapping and voice quality have not been acoustically validated as the final British performance. The track is not approved narration and must not be sent to the video model as final audio.

## Measured scene timings

| Beat | Reflowed edit slot | Scratch audio duration | Remaining time in slot | Note |
|---|---:|---:|---:|---|
| Visitor game and question | 0:00–0:45 | 0:32.6 | 0:12.4 | Use the opening remainder for the apple catch, game-board reveal and motivated transition; no logo intro. |
| Why phonics helps | 0:45–1:50 | 1:01.9 | 0:03.1 | Dense; animate the diagram under the explanation instead of adding another explanation. |
| Listen before looking | 1:50–3:00 | 1:06.4 | 0:03.6 | Preserve every response pause; keep the apple/ant images uncluttered. |
| Match sound to spelling | 3:00–4:15 | 1:10.9 | 0:04.1 | Card flip, paper strip and A/a comparison can happen during dialogue. |
| Test the key | 4:15–5:15 | 0:58.3 | 0:01.7 | Tile installation and covered-word demonstration must overlap the spoken explanation. |
| Listening game | 5:15–6:50 | 1:30.7 | 0:04.3 | Present the picture choices and reveal answers during the spoken prompts. |
| Build the display card | 6:50–7:40 | 0:39.1 | 0:10.9 | Use the remaining time for drawing, air-tracing and a short visual response; do not hold a static writing pose. |
| Why the next key matters | 7:40–8:30 | 0:39.1 | 0:10.9 | Let the unclip/open/turn actions complete visibly while the teaser is spoken. |
| Recap and close | 8:30–9:20 | 0:49.3 | 0:00.7 | Dialogue nearly fills the slot; keep the recap graphic visible during speech. |
| **Total** | **9:20** | **8:28.3** | **0:51.7** | The 51.7 seconds are scene-level edit headroom, not permission to add static holds. |

The measured scratch audio itself falls within the requested 8–10-minute range at 8:28. The 9:20 cut is a provisional edit map that uses 51.7 seconds for purposeful silent action and transitions. Do not stretch the read to fill the map. The selected production voice may change the timing; retime the final cut against that voice before generation.

## Read-through observations

- The game goal and A-name question appear immediately in the opening, before any explanation.
- The “why phonics” segment is dense but fits 1:05 in the scratch voice; keep the diagram synchronized and avoid extra exposition.
- The close also needs most of its slot for speech. Preserve the retrieval pauses and end promptly after the final line.
- Sound-model quality cannot be judged from this timing report. Compare the actual chosen voice output to the source pronunciation references in the educational review.

## Result

**Scratch duration:** 8:28.3  
**Measured with:** Python standard-library WAV frame count after local SAPI synthesis  
**Final production voice:** OPEN  
**Final video generation:** NOT STARTED
