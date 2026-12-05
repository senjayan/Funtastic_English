# Episode 001 — HeyGen Generation Run Log v1

**Status:** GENERATION IN PROGRESS — working clips only; no final episode assembled or approved.
**Source:** Draft v4 and a clearly labelled internal production read-version derived from it. The locked v4 character sheet is the visual identity source.
**Budget boundary:** Use only the Creator subscription's included premium credits (maximum 600 for this run). No add-on credits, overage, paid upscaling or outside purchases.

## Route decisions after three refinement passes

1. **Full-script route:** HeyGen Video Agent returned a generic non-retryable HTTP 500 three times before creating a session. The session list remained empty and no credits were charged. The service response did not identify a more specific cause. Further retries of that request are not the current path.
2. **Motion route test:** A 30-second reference-to-video spoken scene completed, but used 60 credits. Its voice consistency with the selected Avatar IV voice has not been verified, so it is an experiment and is not designated for the final cut.
3. **Hybrid route:** Use the locked Photo Avatar with Avatar IV for spoken sections, and short silent reference-to-video inserts for story actions. Studio assembly will place the completed scenes in order. This preserves script control and leaves most of the credit balance for story footage, assembly and repairs.

## Confirmed samples and usage

| Asset | HeyGen ID | Output | Status / use | Observed debit |
|---|---|---:|---|---:|
| Photo Avatar — Adhiraiyan v4, Episode 001 | `65e77d90debbcecc7e4fe0bcb902cb0a` | Avatar look | Created from the approved reference crop | 1 |
| Opening apple-catch test | `7b93e6797d9841e29f0485c3eed4af0c` | 6 s silent | Complete; opening action candidate, visual QA pending | 6 |
| Spoken reference-to-video opening test | `841d9feb5e40497b8bacfef4deddd4c2` | 30 s | Complete; route/voice test, not yet selected for final | 60 |
| Avatar IV voice/cost test | `6290053b3a81bdb17708545063cd9959` | 19.75 s | Complete; avatar narration sample | 6 |
| Narration: phonics purpose and links | `89affa43286b21905fdc4d8f5ab95023` | 32.29 s | Complete; production dialogue sample | 9 |
| Silent set-up/listening insert | `64cbc6c700554852950e3041189f1dd6` | 6 s | Complete; insert candidate, visual QA pending | 6 |
| Narration: First Sound Finder opening | `1cb19d78d4b629830b278c8230d49dda` | Pending at log update | Planned opening A-roll, 0.8 speed | Pending debit |
| Narration: first-sound listening practice | `ae57ddcd14d34a657619043eed488675` | Pending at log update | Draft-derived production wording | Pending debit |

Balance last verified after the first completed Avatar IV segments: **512 Creator premium credits**. Recheck after pending renders complete before further batches. HeyGen consumption is measured from actual account debits, not a projected rate. Sample Avatar IV narration used about 16–18 credits per finished minute; the 30-second reference-to-video test used 60 credits. Small-sample estimates may vary.

## Voice and learning controls

- Selected voice: `Lewis - Imaginative & Expressive` (`80b17a1be1594e578b92c0ddf4a37fc8`), `en-GB`, HeyGen Voice 1. Accent nuance and child suitability remain to be checked by listening.
- The 0.9 speed test delivered approximately 149 words per minute for its sample. Opening A-roll has been set to 0.8 for a calmer pace; compare the rendered timing and naturalness before applying it to all remaining scenes.
- IPA and bracketed direction cues are not sent to speech synthesis. Production wording uses natural spoken examples (especially *apple* and *ant*) to let the audience hear the initial sound. This is a clearly labelled DRAFT production read-version, not a rewrite of the source draft or an approved script.
- Do not display IPA or ask the audience to decode the full words *apple* or *ant*. Verify the selected voice's actual British pronunciation before final approval.

## Assembly and quality gates

1. Finish and review the narration samples; choose one speed and voice treatment for every spoken scene.
2. Generate only storyboarded, silent action inserts with the approved character reference; use no generated writing or labels.
3. Keep a usable credit reserve for assembly and a small number of repairs. Pause new renders if the live balance would fall below 100 credits.
4. Assemble the 8–10-minute episode with ordered whole-frame scenes in HeyGen Studio. Confirm whether Studio assembly itself changes the credit balance before any optional extras.
5. Check total runtime, dialogue sequence, sound-model wording, captions/graphics, character identity, costume, room direction, prop states, audio joins and the silent `i` teaser. Final QA status remains OPEN until the assembled video is available and reviewed.

## Open production checks

- Whether Studio can combine these specific avatar and motion outputs without unwanted crop, black frames or audio discontinuity.
- Whether the speaking avatar's appearance/style matches the story motion clips closely enough for one episode.
- Whether the 30-second reference-to-video opening sample's voice can be aligned with the selected Avatar IV voice; exclude it if it cannot.
- Actual final duration and remaining credits after the assembly and QA pass.

## Visual integration revision — 22 November 2026

- Inspected an Avatar IV thumbnail. Identity anchors matched the approved reference, but the portrait had a white backing against a blank background. A first room-background trial retained a white rectangle.
- Created [`Adhiraiyan_Activity_Room_Background_v1.png`](Production_Graphics/Adhiraiyan_Activity_Room_Background_v1.png), using the approved character sheet only as a style reference. It contains no extra characters or readable text. HeyGen asset ID: `073dc9cfe79545608c4ddf3af3bb9f70`.
- Tested `removeBackground: true` with that background (test video `071b9f4c116f3b01778743c2119fc8a2`). The thumbnail shows the clean portrait over the classroom without a white rectangle. This treatment is selected for the replacement A-roll scenes.
- A new 20-scene A-roll set is rendering against the same background. The first 6 replacement scenes are complete; the other 14 are still processing as of the latest check. The final composite v1 (`4018ed99d0d3e4443df219628584504d`) is preserved as a prior draft and will not be treated as the review master.
- Current Creator premium balance at the latest check: **237 credits**. Remaining clip debit is still settling; keep at least 100 credits reserved. The two brief background tests together cost approximately 2–3 credits.

| Read-version scene | Replacement Avatar IV video ID | Status at latest check |
|---|---|---|
| A01 | `8511cb0fdb00d2d52c7b905370d5e770` | Complete |
| A02 | `057117ca8eefc0f551bdda6ef6f49742` | Complete |
| A03a | `67235a7d11f46d487d562b40f8b74328` | Complete |
| A03b | `19e1fb0f7b358587c004a72d6a21ca19` | Complete |
| A04 | `8a5fccfd23987ca41868b22de939a098` | Complete |
| A05 | `d3dba6272bba36dab1ac081729381a31` | Processing |
| A06 | `5ae3ac8da7e9ad5bdcaed507845ef7e4` | Processing |
| A07 | `7adf4cafee77a4e755cf1a4bb4ea6f43` | Processing |
| A08 | `eb346cb4554f2229054a0d1ddfdf90c5` | Processing |
| A09 | `6420b5fa5dc4561fb7bd90272a09c139` | Processing |
| A10 | `f3f3cd57310312e0a86402bcb5bc1320` | Processing |
| A11 | `8b7459719e5c01f352d7849742aa4abc` | Processing |
| A12a | `4797ccba1aae55db48f295cd7f7d94a8` | Processing |
| A12b | `f64d874c5fcdfad395e5c3d35e19c156` | Processing |
| A13 | `b0280dd06bcf3e498d34255b2163b04f` | Processing |
| A14 | `eb460929e9de168af2d2af24f7f8fb35` | Processing |
| A15 | `889f59544cf63dbc87467f3f865a8ac7` | Processing |
| A16a | `dd1ab72020345d77ed28a9ce5aad4a63` | Processing |
| A16b | `b02208ca70c564f95b19aa27bb8fc46c` | Processing |
| A16c | `75992f444933e4bcf5cf0fcebca33f69` | Processing |

## Composite status update — 22 November 2026

- All 20 replacement Avatar IV clips completed with the tested background removal and classroom background. Their spoken wording and Lewis `en-GB` voice are unchanged; the revisions address visual integration.
- The first completed full composite, `4018ed99d0d3e4443df219628584504d`, measured **502.385 seconds (8:22)**. This proves the split-and-assemble route can reach the target duration. It remains DRAFT v1 and is superseded for review by the improved cut.
- Submitted the 48-scene classroom-background composite as **Episode 001 — The First Sound Key — DRAFT v2**, HeyGen video ID `fe199cb637ef0ec6cce4de69a6e7c41b`. HeyGen reports it as processing; its self-updating player is open. Do not submit another render to check status.
- A one-scene Studio schema/connection check, `08dcf73545f94a70c4d365df71242140`, also submitted successfully. It was a tiny validation render, not an episode deliverable.
- Creator subscription balance after the full composite and the small validation render: **188 premium credits**. No add-on credits or overage were used.
- Final duration, caption accuracy/placement, scene-to-dialogue match, audio joins, classroom cutout edges and pronunciation remain OPEN until the v2 export is available for playback and inspection. The source script remains DRAFT v4; video generation does not change its approval status.

## Completion status — 22 November 2026

- Improved composite v2 `fe199cb637ef0ec6cce4de69a6e7c41b` is **completed**. Measured HeyGen duration: **504.835 seconds (8:24.835)**. The captioned player has been opened for review.
- The generation met the requested 8–10-minute length. The script and video are still DRAFT; user review and final QA have not yet been recorded.
- Current Creator balance checked after completion: **188 premium credits**. No add-on credits or overage were used.
- Remaining QA: watch through the full export; verify caption wording/timing, scene-dialogue match, pronunciation, audio joins, image crops, background removal edges, and ending continuity. Record findings before changing any source material.

## Character reference update — 22 November 2026

- The user approved and locked `Adhiraiyan_Reference_v5_Character_Sheet.png` as the new canonical reference. It carries the v3 3D sheet presentation and teal/navy outfit while retaining the v4 face identity.
- The existing Avatar IV Photo Avatar, generated A-roll, silent inserts, and DRAFT v1/v2 composites were produced from v4-era assets. They remain historical outputs and have not been regenerated with v5.
- Any future regeneration or new episode should use v5. Create/update the HeyGen continuity avatar from v5 before character-generation work; do not assume existing v4 assets now match v5.
