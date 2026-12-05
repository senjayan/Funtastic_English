# Episode 001 — Video Cost Mitigation v1

**Checked:** 22 November 2026. **Status:** researched planning options; no model tested and no generation submitted. Runway Dev estimates use published credits at $0.01/credit; fal.ai estimates use published dollars per second. Taxes may apply.

## Main conclusion

Do not generate every second of the 9:20 episode as AI video. Keep the 114 seconds of planned character motion, plus a bounded 24-second replacement allowance. Let the continuous voice track, editable 2D diagrams, close-up prop inserts, and controlled stills carry the rest. This preserves the story pacing and teaching graphics while sharply lowering generated footage.

## Runway model comparison for the current shot budget

The budget assumes 19 six-second first-pass clips plus up to four six-second replacement clips: 23 charged clip calls, 138 generated seconds. Costs include per-call rounding where documented.

| Model | Resolution and input notes | Published rate | Current-budget estimate | Consideration |
|---|---|---:|---:|---|
| Seedance 2.5 | 720p; up to 30s; up to 30 image references | 30 credits/s | 4,140 credits / $41.40 | Highest-cost current baseline; strong reference capacity. |
| Seedance 2.5 | 1080p; up to 30s | 68 credits/s | 9,384 credits / $93.84 | Near the full 9,500-credit Max monthly allotment. |
| Seedance 2.5 Flash | 720p; cost-focused variant | 20 credits/s | 2,760 credits / $27.60 | 33% lower than Seedance 2.5 720p; comparable quality is not established. |
| Kling 4.0 | 720p or 1080p; 3–30s; image/keyframe references | 15.7 credits/s at 720p; 23.5 at 1080p | 2,185 credits / $21.85 at 720p; 3,243 / $32.43 at 1080p | Best apparent quality/cost balance to test; multi-reference/keyframe controls. API rate includes a temporary 20% discount through 30 November 2026, which would reduce these estimates to about $17.48 / $25.99. |
| Kling 4.0 Flash | 720p; 3–20s; up to 10 images and 5 short video references; audio included | 9.4 credits/s | 1,311 credits / $13.11 | Lowest-cost candidate with image references. Muting generated audio is required. “Flash” quality/identity match is untested. |
| fal.ai MiniMax Hailuo 02 Standard | 768p; image-to-video; max 6s; one shot image as input | $0.045/output second | **$6.21** | Cheapest fit to the planned six-second clips; needs a suitable shot-start frame and identity match is untested. |
| fal.ai MiniMax Hailuo 02 Pro | 1080p; image-to-video; max 6s; one shot image as input | $0.08/output second | **$11.04** | Lower-cost 1080p benchmark candidate; quality and cross-shot consistency still need a paid sample. |

For the fal.ai Hailuo rows, the 138-second cap is 23 six-second generations. The estimates include the four replacement clips but exclude creating any shot-start images. The endpoint documents image input, an optional end image, commercial use, 25 fps output, and the six-second maximum. Image-to-video means the correct composition/character appearance must already be in each first frame; it does not accept the multiple independent character/scene references supported by some other endpoints.

Runway consumer-plan credit allotments/pricing differ from API billing and are separate balances. The public current Max plan provides 9,500 credits/month for $95; the 1080p Seedance hybrid cap consumes 9,384, leaving only 116 credits. Check the user's actual plan and estimate before spending.

## If every second were AI-generated

At 9:20 (560 seconds), the approximate Runway Dev API totals are:

| Model | Clip plan | Base estimate | With 15% repair allowance |
|---|---|---:|---:|
| Seedance 2.5, 720p | 18 × 30s + 1 × 20s | 16,800 credits / $168 | about $193.20 |
| Seedance 2.5, 1080p | 18 × 30s + 1 × 20s | 38,080 credits / $380.80 | about $437.92 |
| Kling 4.0, 720p | 18 × 30s + 1 × 20s | about 8,792 credits / $87.92 | about $101.11 |
| Kling 4.0, 1080p | 18 × 30s + 1 × 20s | 13,160 credits / $131.60 | about $151.34 |
| Kling 4.0 Flash, 720p | 28 × 20s | 5,264 credits / $52.64 | about $60.54 |
| fal.ai Hailuo 02 Standard, 768p | 94 × 6s (564s generated; trim 4s) | **$25.38** | about $29.19 |
| fal.ai Hailuo 02 Pro, 1080p | 94 × 6s (564s generated; trim 4s) | **$45.12** | about $51.89 |

The full-generation approach would still require dozens of separately generated shots, continuity checks, and editing. Lower credit cost does not remove character drift or guarantee usable takes.

## Recommendation

For a cost-conscious first episode, the lowest-cost credible route to evaluate is **Hailuo 02 Pro at 1080p**, using a carefully prepared shot-start image. Its planned-footage budget is $11.04 (including the bounded replacements), compared with $25.99 for the current Kling 4.0 1080p API rate and $93.84 for the Seedance 2.5 1080p API rate. The Hailuo route requires shot-specific start images, which adds asset-preparation work and may add image-generation cost if suitable frames cannot be composed from existing approved assets.

Before choosing it, compare one six-second shot at $0.48 against Kling 4.0 at $1.41 and Seedance 2.5 at $4.08 (all 1080p published API rates). Check whether the clip preserves Adhiraiyan's face, hair, glasses and clothing, and whether its motion suits the action. If Hailuo fails that check, test Kling 4.0 next for its multi-reference/keyframe controls. Do not conclude the lower-priced option has equal quality before viewing the sample. The connected Runway workspace currently reports a Free plan with no video models enabled; Runway generations would require an account/plan change. The fal account's available credit balance has not been checked.

A small paid comparison should be budgeted before choosing; testing model quality by generation cannot be replaced by published price pages. No test generation is authorized by this research note.

## Sources

- [Runway Seedance 2.5 guide](https://help.runwayml.com/hc/en-us/articles/53542207042323-Creating-with-Seedance-2-5): max 30 seconds, reference capacity and Seedance pricing.
- [Runway Dev API pricing](https://docs.dev.runwayml.com/guides/pricing/): Seedance 2.5, Seedance 2.5 Flash, Kling 4.0 and Kling 4.0 Flash rates; $0.01 per API credit; Kling 4 promotional period.
- [Runway model changelog](https://docs.dev.runwayml.com/api-details/api_changelog/): Kling 4.0 and Flash duration, resolution, references and output audio details.
- [Runway input requirements](https://docs.dev.runwayml.com/assets/inputs/): reference input limits and supported modes.
- [Runway plans and pricing](https://runway.com/pricing): consumer plans, current credit allotments and prices.
- [Runway credit FAQ](https://help.runwayml.com/hc/en-us/articles/15124877443219-How-do-credits-work): monthly app credits, minimum top-up and separation between app and API balances.
- [fal.ai Hailuo 02 Standard image-to-video](https://fal.ai/models/fal-ai/minimax/hailuo-02/standard/image-to-video) and [Hailuo 02 Pro image-to-video](https://fal.ai/models/fal-ai/minimax/hailuo-02/pro/image-to-video): live endpoint resolution, six-second maximum, input form and per-second pricing.
- [fal.ai Kling 4.0 image-to-video](https://fal.ai/models/kling/v4/image-to-video): current endpoint pricing and supported modes.
