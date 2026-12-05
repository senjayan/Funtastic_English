# Episode 001 — Clip and Continuity Plan

**Status:** PRE-GENERATION PLANNING DRAFT — not approved or submitted to a generator  
**Source:** `Script_Draft_v3.md`, `Storyboard_v3.md`, `Production_Prompt_v3.md`  
**Picture target:** 16:9; main cut target 8–10 minutes, provisional storyboard estimate 9:20  
**Story premise:** FIXED FOR THIS PLANNING PASS. Adhiraiyan prepares a First Sound Finder activity for open-day visitors. He wants to give them a useful clue, questions whether the letter name A matches the first sound in *apple*, then listens, matches lowercase `a` to /æ/ in that word, and leaves the next map stop for the next episode. The apple catch is a brief visual beat, not the reason for the lesson.

## Production principle

Treat each generated shot as a short ingredient, not as a complete scene or episode. Current candidate video models have short clip limits; create a continuous episode in an editor from approved narration, short character animation, repeatable authored 2D motion, still/key art, diagrams, and post-produced text. A short generated clip should not carry critical spelling, phonics text, or an entire dialogue passage. Add all legible educational text in editing from verified source files.

No generation model can guarantee identical character identity, exact props, correct text, or seamless continuity across separate outputs. This plan reduces those risks with locked reference images, shot-level visual anchors, visible prop actions, screen direction, bridge frames, an edit continuity ledger, and review gates. Inspect every generated clip before using it; replace failures rather than hiding them in a cut.

## Episode-wide continuity locks

| Element | Canonical fact or proposed control | Change rule / check |
|---|---|---|
| Character identity | Canonical user-approved v4 sheet; same face, hair, glasses, skin tone, eye colour, proportions | Supply v4 as identity reference on every supported generation. Reject material facial, hairstyle or glasses drift. Never use v1 as the canonical image. |
| Wardrobe | One episode outfit, selected once before any character generation | Outfit is not yet selected. When selected, record exact colours, garment and accessories; keep identical across this episode. |
| Render style | One animation/render treatment, palette and character scale for all shots | Exact style is OPEN. Select and record before generation. |
| Location | Same contemporary, welcoming school display room and same display-table layout | Create one approved master set image/diagram; reuse/crop/reference it. No unexplained room, time-of-day or furniture changes. |
| Screen direction | PROPOSED DEFAULT (OPEN): establish Adhiraiyan screen-left facing the display screen-right; maintain the axis | Confirm the layout against the approved master frame. Record any motivated reversal. Avoid unmotivated mirror flips, which can reverse text and hand use. |
| Light/camera | PROPOSED DEFAULT (OPEN): soft consistent school-day lighting; stable eyeline and scale within each conversational beat | Confirm the look before generation. Use restrained moves and match angles across adjacent shots. |
| Spoken audio | One continuous locked dialogue master, one selected British English voice, consistent pronunciation and loudness | Voice is OPEN. Do not ask video models to invent essential dialogue, IPA, or phoneme models. Check the selected voice output against the documented pronunciation target before accepting the audio. |
| Child-facing text | Exact text authored separately; no model-generated writing | Add in post-production; use a spelling checklist and safe-area check. IPA stays out of viewer graphics and captions. |
| Sound-tile design | PROPOSED ARC-WIDE CONTROL (OPEN): establish one tile shape/type treatment for the opening arc | Reuse it for `a`, `i` and `m`; keep the character of the tiles consistent without assigning sounds to colours. |
| Music/foley | PROPOSED DEFAULT (OPEN): one restrained music bed and consistent foley palette; dialogue remains clear | Confirm production mix approach. Duck/stop under target sound models and response holds. Do not introduce effects implying a letter disappears or a tile moves by itself. |

## Prop state ledger

| State | Apple | Word card | Display / route map | `a` tile | Other cards / envelope | Continuity rule |
|---|---|---|---|---|---|---|
| P0 opening | Rolls toward edge | Face down beside apple | One intentionally empty first-sound space; map visible | Not yet introduced | Not yet visible | Show opening movement; no missing letter is implied. |
| P1 listening | Held, then set on table | Still face down | Unchanged | Not visible | Apple/ant/egg picture cards appear later | Hide all print during listening-only section. |
| P2 spelling match | On table | Turned face up; full word shown, then covered except initial lowercase `a` | Unchanged | Not yet installed | — | Show card flip and paper-strip placement or bridge with matching frames. |
| P3 first key | On table | Remains covered after initial `a` | `a` fills first-sound space; future stops remain unlabelled | Installed visibly | — | Tile cannot appear in place without hand action or explicit edit. |
| P4 game round one | Picture may be used, then set aside | Covered/out of viewer focus | Unchanged | Installed | Apple, egg and ant pictures presented singly | No printed labels in listening round. |
| P5 bonus retrieval | Apple picture turned face down | Covered | Unchanged | Installed tile persists | Loose `a` tile revealed | Use a visually identical duplicate loose tile so board state does not change. |
| P6 visitor card | On table | Put away or stays covered, consistently | Completed first clue | Installed | Card made with ear, lowercase `a`, apple illustration | Generated handwriting is never relied on; use a post-produced card insert. |
| P7 next-stop tease | On table | Out of focus/put away | Map visible | Installed | Envelope visibly clipped to next stop; opened to silent lowercase `i` tile | Show clip removal, envelope opening and tile reveal in order. |
| P8 final recap | Beside recap graphic | Printed `apple` only in verified overlay | Completed | Installed | `i` remains visible silently, preferably in map position | Match end state to P7; nothing disappears between shots. |

**Prop planning recommendation:** stage two visually identical lowercase `a` tiles: one stays installed, the second is the loose retrieval tile. This avoids an unnecessary remove/replace action. Confirm against the final storyboard before creating assets; this is not new story canon.

## Segment-to-clip map

Narrative segments keep the established story order. The durations below are EDIT timing targets, not promises of model clip length. Generate only discrete actions that benefit from character motion; use holds, cutaways, authored graphics and dialogue-led editing between them.

| Segment / edit time | Story beat and state | Suggested picture construction | Bridge / match requirement |
|---|---|---|---|
| S01 0:00–0:45 | Adhiraiyan prepares the open-day First Sound Finder activity; apple rolls and he catches it; he wonders whether letter name A is a useful first-sound clue. P0 | Short opening action clip, apple/card/display inserts, dialogue close-up | The game creates the learning need; apple catch is only a brief visual beat. End on his question, not just the empty display slot. No long logo intro. |
| S02 0:45–1:45 | Why phonics helps visitors read; spoken word → sounds → spellings. P0 | Character medium shot, intercut simple authored meaning-vs-sound/spelling diagram and arrow animation | Diagram post-produced and uncluttered. Return to same eyeline/side of table. |
| S03 1:45–2:55 | Hear *apple* and *ant* with print hidden. P1 | Apple/ant inserts, listening close-up, held response | No printed words. Preserve response hold; no movement/music over /æ/. |
| S04 2:55–4:10 | Turn card; isolate lowercase `a`; contrast A/a and name vs sound. P2 | Visible card flip, top-down insert, authored type overlay/highlight | Match card angle. All lettering in post. |
| S05 4:10–5:25 | Install first key; explain why one link is not enough to read *apple*. P3 | Hand/tile insert, reaction close-up, simple covered-word graphic | Show placement. Match tile location and board orientation. |
| S06 5:25–6:10 | Listening contrast: *egg* vs *ant*. P4 | Pictures appear singly; character listens; response hold and answer reveal | Pictures only, no labels. Answer follows response hold. |
| S07 6:10–6:50 | Hide picture/card; retrieve first sound; reveal loose tile. P5 | Hide-picture action, character prompt, tile reveal, reaction | Board-installed tile persists. |
| S08 6:50–7:50 | Make visitor card and air-trace lowercase a. P6 | Character writing motion, card insert with post-produced exact text, tracing | Card text appears only after action; do not teach handwriting formation. |
| S09 7:50–8:40 | Unclip envelope; show silent `i`; set up next episode. P7 | Hand close-up with clip action, reaction, map insert | Show each action in order; do not voice/caption a sound lesson for `i`. |
| S10 8:40–9:20 | Recap, listening invitation and close. P8 | Stable close-up, recap graphic, final hero frame | Reuse room/wardrobe/board. End state matches P7. |

### Clip IDs and generation grouping

Create the clip manifest from the final timed animatic, then assign each motion take an ID such as `E001-S01-C01`. Do not fix a speculative clip count before the animatic identifies which moments need motion. Expected action groups: opening catch; character listening/reaction; card flip; tile placement; game responses; visitor-card action; envelope reveal; final reaction. Prefer one clean action per generated clip. Every clip record must identify input reference, output version and accepted/rejected status.

## Join design

1. Create one approved episode master still for the room/table/display and one approved neutral character pose in the chosen outfit. Treat both as references, not new canon.
2. Create storyboard keyframes at the start and end of every action clip. For continuous action, use a prior accepted clip's last frame as next-clip input only where supported and only if the join passes inspection. Otherwise cut on a motivated action, insert or reaction.
3. Keep each clip to one action and one camera intention. Do not ask a clip to turn a card, explain, cross the room and reveal an envelope.
4. Build an editor-only dialogue master first, with locked timing and pause markers. Cut picture to this master; do not let independently generated speech reset voice or pacing.
5. Match hand position, prop position, eyeline and camera side. If an exact match fails, use a close-up insert or authored transition rather than a dissolve that exposes morphing.
6. Add all instructional words, letters, highlights, captions and diagram arrows in editing from a verified graphics list.
7. Inspect every selected shot at normal speed and frame-by-frame around joins. Record mismatches and repairs.

## Generation and edit register

| Clip ID | Script lines / time | Character & set refs | Start/end keyframes | Prop state | Prompt version / model / settings | Result file | Join checked | Status / notes |
|---|---|---|---|---|---|---|---|---|
| — | Not assigned until timed animatic | — | — | — | No model chosen; no generation | — | — | NOT STARTED |

## Pre-generation stop checks

- [ ] Final script and storyboard versions match; every action has a physical cause and prop state.
- [ ] Selected British English voice output checked against the documented /æ/ and letter-name A targets.
- [ ] Curriculum/scheme compatibility review completed or its limitation explicitly recorded.
- [ ] Human timed read-through and rough animatic confirm runtime and purposeful holds.
- [ ] Outfit, animation style, room master, frame rate, resolution, aspect ratio and sound approach recorded.
- [ ] Voice/pronunciation approved and recorded as one continuous dialogue asset.
- [ ] Clip manifest and start/end keyframes linked to exact script lines/time ranges.
- [ ] Character, set, prop, text, sound and screen-direction continuity checks completed on an authorized proof workflow.
- [ ] Tool access and credit estimate reviewed; no paid generation without an explicitly authorized budget.
- [ ] No unfinished script, unreviewed learning claim or unreviewed prompt sent to a video generator.

**Current readiness:** segmentation and continuity controls prepared. **NOT READY FOR VIDEO GENERATION:** selected voice/audio check, timed animatic, chosen outfit/render style/tool/settings and authorized spend are not recorded.
