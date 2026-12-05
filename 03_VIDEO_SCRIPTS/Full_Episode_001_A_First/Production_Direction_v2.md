# Episode 001 — Production Direction v2

**Status:** CODEX-SELECTED, REVERSIBLE WORKING DEFAULTS for preproduction. They are not new character canon. Nothing has been submitted to a generator.

## Look and performance

- **Animation:** polished stylised 3D storybook/toy-cartoon, rounded forms, warm daylight, clear facial acting and restrained camera. Match the quality direction of the pilot and the locked Adhiraiyan v4 sheet.
- **Identity:** use only the approved `Adhiraiyan_Reference_v4_Character_Sheet.png` for face, hair and glasses. Do not use older character references.
- **Episode wardrobe:** blue short-sleeved T-shirt, tan shorts, white socks and navy trainers, with no backpack indoors. This matches the v4 sheet and is only this episode's wardrobe choice.
- **Set:** contemporary school open-day activity room; stable table, board and props as shown in `Set_Layout_Reference_v1.svg`. Neutral display surfaces; no invented school name or decorative signage.
- **Blocking:** child-height eyeline, Adhiraiyan screen-left facing display screen-right. One clear action per clip; gentle moves, no rapid zooms.
- **Voice target:** warm, curious, youthful-sounding, contemporary British English without caricature or an inferred regional accent. Final voice/provider remains OPEN. The Hazel scratch WAV is a timing aid only.

## Master and sound

- Editorial master target: 16:9, 1920×1080 timeline, 24 fps, stereo. These are working editorial defaults, not tool-tested generation settings.
- Generate silent visual clips where the selected tool permits. Keep the separately checked narration as the sole dialogue source; layer restrained music and quiet foley in edit. Duck the bed for sound models and child response windows.
- Put exact spelling, captions and diagrams in post, never in generated footage. No IPA in child-facing graphics. English captions: maximum two lines, readable safe area.
- No extra installation is planned. Clipchamp is present locally, but its import/export route has not been exercised.

## Shot scope and continuity

Use `Shot_Manifest_v1.md` as a planning list: 19 six-second motion clips (114 generated seconds) plus authored diagrams, stills, inserts and continuous narration. This is a first-pass upper planning scope, not a generation commitment. Prefer replacing low-value motion with 2D moves or stills if cost requires. A maximum of 24 seconds replacement footage is a planning cap only.

Use one identity reference and the set SVG on each supported shot. Avoid input-video references until their additional pricing is understood. Check every clip for face, glasses, hairstyle, clothes, prop state, text hallucination and screen direction. Reject rather than conceal material drift.

## Candidate tool and current cost basis

Runway Seedance 2.5 was the initial model candidate. The current guide allows **4–30 seconds per generation**, so it cannot create this full 9-minute episode in one model call. A long result would need multiple generations and assembly. Runway documents a Final Cut timeline and a Stitch workflow for assembling separate clips; a local editor such as the already-installed Clipchamp is another route. The connected Runway workspace currently reports a Free plan with no video models available. The [Cost Mitigation Analysis v1](Cost_Mitigation_Analysis_v1.md) now recommends a single Hailuo 02 Pro image-to-video shot as the lowest-cost 1080p quality benchmark, with Kling 4.0 as the next option if Hailuo's character consistency does not pass. This is a recommendation only; model quality is untested and any paid sample needs explicit spend authorization.

The current shot manifest plans **19 × 6-second clips = 114 seconds** of AI motion footage (about 1:54). These are intercut with the continuous dialogue track, authored diagrams, captions, stills and prop inserts to make the 9:20 episode. At Runway Dev API list pricing ($0.01 per credit), 114 seconds is **3,420 credits / $34.20 at 720p**, or **7,752 credits / $77.52 at 1080p**. The existing 24-second replacement allowance brings that to **4,140 credits / $41.40 at 720p**, or **9,384 credits / $93.84 at 1080p**. This is the recommended hybrid budget basis; it assumes image references only and silent clip output. Reference images are free in the Dev API schedule; reference video adds cost.

For comparison, generating all picture time as AI video would take **18 × 30-second calls for exactly 9:00**, or **19 calls (18 × 30s + 20s) for the current 9:20 map**. At list rates, 9:00 costs **16,200 credits / $162 at 720p** or **36,720 credits / $367.20 at 1080p**. 9:20 costs **16,800 credits / $168 at 720p** or **38,080 credits / $380.80 at 1080p**. These totals exclude retries; allowing roughly 15% additional output for repairs would put 9:20 around **$193.20 at 720p** or **$437.92 at 1080p** at API list rates. This fully generated route is not recommended for this dialogue-led episode because generated visual continuity and exact educational graphics still need editorial control.

Runway Dev states that API credits cost $0.01 each; sales tax may apply. This is a published API-equivalent estimate, **not a quote for the Runway web app or this connected account**. Runway's current individual pricing page lists Max at $95/month for 9,500 credits (or $76/month when billed annually); that monthly credit allotment would cover the 9,384-credit 1080p hybrid estimate with little room left. It does not cover the full-generation estimate. Consumer plan credits and API credits are separate balances, and extra-credit pricing may differ. Check the connected account, model availability, current balance, tax and any plan/top-up price before generation. No credits have been bought or spent. Ask the user for explicit spend authorization only after the live estimate is available. Do not submit any generation before that.

## Sources checked 22 November 2026

- [Runway Seedance 2.5 guide](https://help.runwayml.com/hc/en-us/articles/53542207042323-Creating-with-Seedance-2-5): supported inputs, clip duration, reference limits and interface cost table.
- [Runway Dev API pricing](https://docs.dev.runwayml.com/guides/pricing/): 30 credits/second at 720p, 68 credits/second at 1080p, 80-credit minimum per Seedance 2.5 generation; reference images/audio free, reference video billed.
- [Runway Studio clip assembly guide](https://help.runwayml.com/hc/en-us/articles/52685547867667-Trimming-and-Assembling-Clips-in-Studio): arrange and trim separate clips on a timeline.
- [Runway pricing](https://runway.com/pricing): current individual monthly and annual plan credit allotments. [Runway credit FAQ](https://help.runwayml.com/hc/en-us/articles/15124877443219-How-do-credits-work) confirms app and API credits are separate.

**Generation status: NOT STARTED.** The next boundary is a live cost/account check and explicit spend decision.
