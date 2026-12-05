# Episode 001 — Cost-Efficient HeyGen Workflow v1

**Status:** DRAFT PRODUCTION PROPOSAL — researched 26 November 2026. This note does not approve a new production decision, alter the script, or authorise paid add-ons. At the time this proposal was written, no video had been generated. A later v5 test-scene generation is recorded in [Test Scene Record v1](Test_Scene_v5/Test_Scene_Record_v1.md).

## Recommendation

Use the already purchased HeyGen Creator subscription as the cloud production and assembly route. Do not attempt local AI video generation on the current laptop: it has 8 GB RAM and Intel UHD integrated graphics with 128 MB reported graphics memory. Keep the successful short test as the quality benchmark: Adhiraiyan's animation, a youthful boy's voice, sound and subtitles should work together. For longer episodes, combine short voiced story chunks with animated cutaways, designed cards, diagrams and simple movement. Avoid a static slideshow and avoid generating another take when an authored edit can solve the issue. Build Shorts from the completed episode rather than generating them as separate videos.

This is a cost-saving workflow proposal, not a change to the learning objective, script, storyboard or character canon.

## Evidence and account snapshot

- Before the test generation on 26 November 2026, the connected HeyGen account showed **Creator**, **43 of 600 plan credits remaining**; after the image keyframe and one video test, it showed 29 remaining. The test's actual charges and job status are recorded in [Test Scene Record v1](Test_Scene_v5/Test_Scene_Record_v1.md). The account reports its next credit reset at **22 December 2026**. No account email or other personal account data is recorded here.
- HeyGen's public pricing page currently lists Creator at **US$29/month** with 600 credits. This is the base subscription price, not a promise that every feature or generation fits inside the allowance.
- The current HeyGen Creative Studio guide lists HeyGen Video rates of **0.24 credits/second at 768p** and **0.67 credits/second at 1080p**. The rate and exact cost can vary by feature, model, account and output choice. The in-product estimate before generation is authoritative.
- The HeyGen credit guide lists full-video upscaling at **1 credit/second for 1080p**. Upscaling a 9-minute episode this way would use about 540 credits, so avoid full-length upscaling. Generate at a suitable native resolution instead.
- HeyGen Creator advertises up to 10 hours of HeyGen Voice text-to-speech. Confirm the chosen voice and the actual preview before using it as the episode's narration; an advertised allowance does not verify that the specific childlike British voice is available or suitable.
- Microsoft lists 8 GB RAM as Clipchamp's minimum, with 16 GB or more preferred, and warns that limited graphics hardware can cause slow performance or crashes. Prefer HeyGen's cloud Studio for assembly; use Clipchamp only as a simple fallback if it runs reliably. Do not depend on DaVinci Resolve on this laptop.

## Draft episode workflow

1. **Resolve the production references before any new generation.** The master overview locks v5, while the older Episode 001 production direction and parts of the shot prompt still name v4. Synchronise the working prompt to v5 and verify which existing shots actually match it. Do not regenerate or silently relabel v4-based media.
2. **Use a stable voice method.** Reuse the youthful British boy voice proven in the short test. Where HeyGen exposes a selectable voice, keep the same voice ID and speech settings across chunks. If the selected video model cannot lock a voice ID, put dialogue/narration into a single consistent HeyGen Voice track and use animation/action shots around it; check that visible mouth movement does not falsely suggest different spoken words. Keep music and effects below speech.
3. **Break the 8–10-minute episode into scene-sized chunks.** The current HeyGen Video guide lists 5, 8, 10 and 15-second outputs for HeyGen Video. A full 8–10 minutes would therefore be about 32–40 fifteen-second chunks if every second were generated video. Prefer fewer generated clips plus authored motion where that improves continuity or avoids low-value generation. Give each chunk one action and one short dialogue beat, and carry the same approved reference image, set, wardrobe and visual prompt forward.
4. **Generate in checkpoints.** Make the opening and the next connected scene first. Check face, hair, glasses, outfit, screen direction, story cause-and-effect, speech, voice quality, captions and the join between clips. Continue in small batches only when the material passes. Maintain a shot ledger and retain approved takes so a failed later scene does not force a full rerun.
5. **Use authored graphics for exact teaching content.** Put letters, words, diagrams and answer choices in controlled graphics, not model-rendered text. Give image-led learning moments a visible action: a reveal, a tile moving, a character reaction, a camera move or an interaction. Keep viewer response pauses intentional and short.
6. **Assemble scenes in HeyGen Studio** with the approved audio, generated motion, controlled graphics and subtitles checked against the final words. Listen to every join and watch the whole episode for continuity, missing audio, subtitle timing, pacing and objective coverage.
7. **Cut Shorts from the completed master.** Select self-contained hook-and-learning moments, crop/reframe, and check subtitles and context. Avoid new generations where an edit of the master supplies the same moment.

## Planning-only credit estimate

At HeyGen's currently published HeyGen Video rates, a fully generated 8–10-minute episode would use approximately **115–144 credits at 768p** or **322–402 credits at 1080p**, before retries or other charged assets. Allowing a 25% retry buffer gives approximately **144–180 credits at 768p** or **402–503 credits at 1080p**. Those are public-rate estimates, not a quote for this account.

The v5 test gives us a real account observation: one 15-second 1080p image-to-video request used **12 credits** (about 0.8 credits per output second for this request), versus the public-rate estimate of 10.05. If that observed rate scaled linearly, an all-generated 8–10-minute episode would be about **384–480 credits before retries** and **480–600 credits with a 25% retry allowance**. This is only a planning extrapolation from one clip. At ten minutes it would consume the entire monthly allowance, so do not plan a full-episode run without a live quote and a reserve for failed scenes and other assets.

No rate estimate proves that 32–40 clips will maintain character/voice continuity. The in-product estimate is the final cost check.

The preferred cost-control design is not to make all 8–10 minutes separately generated footage by default. Use the motion-rich story moments and spoken lines where they matter; fill the learning demonstration with authored animation and short controlled inserts. This reduces continuity risk and leaves more credits for repairs.

For the existing 19-shot manifest, assume eight-second generations trimmed to the six-second editorial target, because the model's listed fixed lengths do not include six seconds. Using the published rates as estimates:

| Motion-shot scope | Assumed generation | Approximate video-asset credits at 768p | At 1080p |
|---|---:|---:|---:|
| 19 planned shots | 19 × 8 seconds = 152 seconds | 36.5 | 101.8 |
| 19 shots plus four possible replacements | 23 × 8 seconds = 184 seconds | 44.2 | 123.3 |

These figures cover **video assets only**. They are not a complete episode quote and do not cover other asset types or feature-specific charges. With the live balance of 43 credits, the 768p estimate for all 19 shots leaves little room for repairs; the estimate for the maximum replacement case slightly exceeds the current balance. Existing tested clips may reduce new generation needs only after their identity, quality and reusability are verified. The in-product estimate is always the final cost check.

## Spending guardrails

- Keep the monthly spend at the existing Creator subscription; do not upgrade, buy add-on credits or start another paid tool for this workflow.
- Before each paid-credit generation, read the live in-product cost and compare it with the available balance. Stop if the displayed quote differs materially from this estimate or would exhaust the remaining balance before QA.
- Generate one high-value motion shot at a time and inspect its character identity, action, visual continuity, sound and duration before proceeding.
- Do not use full-episode AI upscaling. Do not use a model-generated letter, word or subtitle as authoritative educational text.
- If the first shot fails identity or quality checks, replace it with an authored still/graphic or a controlled edit before considering another attempt.

## Workspace records that need reconciliation

- [Project Overview](../../00_MASTER_DOCUMENT/Project_Overview.md) says v5 is the locked character reference. [Production Direction v2](Production_Direction_v2.md) and [Studio Assembly Scene Order v2](Studio_Assembly_Scene_Order_v2.md) still identify v4 as the source. The [Shot Manifest](Shot_Manifest_v1.md) also contains both v5 and v4 references.
- [First Video Production Plan](../../00_MASTER_DOCUMENT/First_Video_Production_Plan.md), [Pre-Generation Readiness v2](Pre_Generation_Readiness_v2.md) and the assembly order give conflicting generation/composite statuses. The assembly order records a 720p draft composite at 8:24.835 and 188 credits remaining, but the live HeyGen account now reports 29 credits after the test generation. The live account check should be used for current balance; historical notes should remain historical until reconciled.
- Older cost notes focus on Runway/fal pricing and are not a current HeyGen estimate. They should not be used as the live cost quote for this proposal.

Until those records are reconciled, this plan is **not** a generation-ready instruction. Existing approved content remains untouched.

## Sources checked

- [HeyGen Creator pricing](https://www.heygen.com/pricing)
- [HeyGen Creative Studio B-roll models and current rates](https://help.heygen.com/en/articles/17680953-how-to-create-b-roll-with-heygen-creative-studio)
- [HeyGen credit use and upscale rates](https://help.heygen.com/en/articles/15126059-how-to-use-credits-on-heygen)
- [HeyGen Voice and plan features](https://www.heygen.com/pricing)
- [Microsoft Clipchamp hardware guidance](https://support.microsoft.com/en-gb/clipchamp/why-is-my-hardware-unsupported)
