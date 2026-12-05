# 30-Second 3D Character Performance Test

**Status:** DRAFT technical test plan — not an episode, not an approved script, and not a production method decision.
**Purpose:** A later-stage test of visible 3D body performance, facial expression, dialogue timing, scene continuity and pacing in one short sequence.
**Target:** 30 seconds, 16:9, British English, youthful boy-character voice, subtitles, simple local render.

**Prerequisite order:** A four-second silent acting test has been rendered. Continue refining the character and rig. Before the 10–15-second speaking proof, audition a British-English boy-character voice and review its actual sound, rights and cost. The 30-second test follows the speaking proof.

## Current character-model status

The [silent action test](../3d_character_model/README.md#silent-action-test) exercises the head turn, gesture and smile in one shot. It uses an editable DRAFT proxy with weighted elbows and knees. The character needs further v5 likeness and joint refinement.

## Story idea

In a cosy discovery room, a wooden puzzle box gives a tiny rattle. A golden key slides off the table and bumps Adhiraiyan's shoe. He picks it up, follows its moving glint to the box, unlocks it and discovers a star map. His curiosity turns into excitement; the final question points to a larger adventure.

This is a technical animation scenario, not a curriculum lesson. Props and action must visibly cause each next beat; no unexplained missing object, arbitrary card changes, or long static holds.

## Timed performance and dialogue

| Time | Picture / action | Dialogue and facial performance | Sound / edit |
|---|---|---|---|
| 0–3 s | Start close on the puzzle box rattling. A key skitters off the table and taps Adhiraiyan's shoe. He looks down. | No line. Eyes track down; brows lift at the tap. | Small wooden rattle, key tap. Cut on the tap. |
| 3–7 s | Medium shot. He crouches and picks up the key, turning it between his fingers. | Curious half-smile, eyes follow the key. | Light room tone; no music under the handling sound. |
| 7–11 s | Three-quarter close-up. The key catches a warm glint in his glasses. | “Did that key just roll right to me?” Curious, natural pace, rising question. | Soft sparkle accent on the glint. |
| 11–15 s | The key glints again towards the box. Adhi turns his head, then shoulders and feet towards it. | Expression changes from puzzled to excited as he sees the box. | Motivated camera pan follows his eyeline. |
| 15–19 s | Over-shoulder view. He tests the key in the visible lock. | “Wait… it fits that box!” Small surprised smile; mouth closes during the pause. | Key slides into lock. Keep the action sound clear. |
| 19–24 s | Close on his hand turning the key; the lid clicks and opens. Cut to his face leaning in. | No line during the click; eyes widen as the lid opens. | Click, gentle lid creak, short musical lift. |
| 24–30 s | A folded star map rises from the box. Adhi catches it, opens it, then looks from the map to camera with a delighted, curious expression. | “A map! Where does it lead?” Bright but conversational; final question lands by 29 s. | One magical shimmer, music resolves on the map. End on his curious look, not a title card. |

## Timing and pace targets

- Seven story beats in 30 seconds; action changes every 3–5 seconds, with no silent establishing intro.
- Dialogue occupies about 9 seconds total, with short natural gaps for key actions and viewer comprehension.
- Aim for lively character motion without rushing the line delivery. Expressions must change with the events: alert → curious → puzzled → excited → surprised → delighted.
- Subtitles follow the recorded voice exactly, maximum two lines, high-contrast and inside the safe area.
- Use one consistent room, key, box and light direction. Preserve screen direction and eyelines across cuts.

## Voice and animation requirements

- Target: a convincing youthful boy-character performance in British English. Do not use the adult Hazel, David or Zira SAPI voices as if they meet this target; pitch shifting alone is not accepted.
- Record/obtain the final test voice before setting mouth cues. Voice provider, usage rights, service cost and whether the generation consumes credits must be verified first.
- Facial rig needs a neutral/rest mouth, open vowel, wide vowel, rounded lips, closed lips, smile, curious brow, surprise and blink controls at minimum.
- Automated lip cues are a first pass only. Check the exact spoken consonants, mouth closures, pauses, blinks and emotion manually.
- The visual model should be a reusable 3D interpretation of the locked v5 face, hairstyle and glasses. Do not approve a generic proxy as canonical Adhiraiyan.

## Render target for the benchmark

First target: Blender EEVEE, 1280×720, 24 fps, 30 seconds. Keep geometry, lighting, textures and motion modest enough for the i5-1235U / 8 GB RAM / Intel UHD machine. Log actual render duration, peak memory if available, dropped/crashed frames, visual quality and editing time. Do not estimate an 8–10 minute episode until this test completes reliably.

## Current blockers and sequence

1. The current model is only a rough blockout. Improve the v5 likeness, hair/glasses proportions and natural limb transitions before relying on it for a polished performance.
2. A short silent action check is still needed to assess readable acting and continuity. No character animation clip has been rendered.
3. The approved voice target is an approximately eight-year-old boy in British English. The existing Hazel scratch voice is an adult voice and does not meet that target; no replacement has been selected or auditioned for this character.
4. A 10-15-second speaking proof depends on a suitable voice and a more usable face/body setup. Voice does not block the modelling work.
5. No 30-second animation has been generated. The puzzle-box scenario remains a technical-story draft, not curriculum-approved educational content.

## Order before the 30-second benchmark

1. Refine the current character and make a short silent pose/action sample.
2. Select and review the voice source, spoken output, rights and any cost before generating the speaking proof.
3. Complete a 10-15-second speaking-character proof with captions and manually checked mouth timing.
4. If that proof is useful and technically feasible, build this 30-second technical animation. Keep it separate from Episode 001 and educational content until the learning objective and wording have been reviewed.

## Review checklist after render

- Does the face, hair and glasses read as the approved Adhiraiyan design?
- Is he visibly acting through body, head, eyes and brows, rather than a still image speaking?
- Does each shot follow naturally from the previous action?
- Does the voice feel youthful, clear and British without sounding rushed or synthetic?
- Do mouth movement and expression match the dialogue and pauses?
- Is 30 seconds lively but understandable, with captions in sync?
- Does local rendering stay within acceptable time and memory limits?
