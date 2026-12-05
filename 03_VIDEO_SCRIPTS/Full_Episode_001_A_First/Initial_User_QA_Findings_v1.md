# Episode 001 — Initial User QA Findings v1

**Review item:** `Episode_001_—_The_First_Sound_Key_—_DRAFT_v2_with_captions.mp4`  
**HeyGen video ID:** `fe199cb637ef0ec6cce4de69a6e7c41b`  
**Duration reported by HeyGen:** 504.835 seconds (8:24.835)  
**Status:** DRAFT — user feedback received; production revision decision OPEN.

## User observations

- The 8-minute generation is a success, but the output does not yet feel as expected.
- Adhiraiyan's talking shots can look like an image speaking, which may confuse viewers.
- Some visually strong sections have no audio.
- The user asks whether the avatar presenter is needed and whether missing audio comes from HeyGen or the production input.

## Evidence from the assembled scene settings

- The 48-scene composite contains 20 video scenes with audio enabled and 28 scenes with audio muted or no audio track (silent action inserts and still graphics).
- The assembly used whole-frame sequential scenes. It did not place continuous narration underneath the silent action scenes.
- Therefore, silent stretches are an expected consequence of the current input and edit design. There is no evidence from the scene settings that HeyGen unexpectedly dropped the audio track.
- The talking shots use a Photo Avatar as the full scene image. This route produces a speaking portrait and does not by itself make Adhiraiyan feel physically present in the story world.

## Assessment and open revision direction

The duration and render pipeline worked; the creative integration needs revision. A full-time talking Photo Avatar is not required to keep Adhiraiyan central. A candidate approach for review is to carry a consistent Adhiraiyan through story/action visuals, use one continuous British-English voice track over those visuals, and reserve on-camera speaking moments for brief, purposeful beats. The identity anchors (face, hairstyle, glasses) should remain fixed while clothing may follow the episode setting.

This is a recommendation only, not an approved production decision. Before a revised render, determine whether the assembly tool supports independent narration over picture; if not, select an editing route that does. Add narration under cutaways, and leave silence only for intentional child response pauses with a clear visual cue and optional light ambience.

## Inspection limitation

The supplied MP4 was present in Downloads. This session could not open a local playback window because the computer-use bridge was unavailable. The assessment above combines the user's direct viewing feedback with the HeyGen scene configuration, not a claim that the entire MP4 was independently watched or listened to in this session. Check the rendered export directly before final approval.

## Voice age-fit finding — user feedback

- The user says the selected voice does not sound like a child's voice. This is accepted as a character/creative mismatch for an 8-year-old lead.
- Current voice is Lewis (`en-GB`, voice ID `80b17a1be1594e578b92c0ddf4a37fc8`), catalogued by HeyGen as “Imaginative & Expressive”; it is perceived by the user as adult-sounding.
- A no-generation catalogue check found no dedicated result for “child” in HeyGen's public British-English voice list. The search for “young boy” returned several male adult-presenting voice options, so catalogue metadata alone cannot establish a convincing child voice.
- Proposed QA requirement for a future voice test: youthful, warm, playful, clearly articulated British English; no caricature or exaggerated pitch. Listen to native sample previews and verify the phonics exemplars before choosing. Do not treat the current Lewis voice as approved for Adhiraiyan.
- Any voice replacement requires regenerating affected narration and reassembling the video. No voice samples were generated and no credits were spent in this check.

## Approved voice target update — 22 November 2026

- The user clarified that Adhiraiyan voice should sound like an approximately eight-year-old boy, not a man.
- This is an **APPROVED character voice requirement**. The voice model/provider and final voice selection remain **OPEN**.
- Keep the accent consistently British English; do not infer or imitate a Tamil accent from his identity.
- The existing Lewis adult-male track does not meet the requirement. A replacement must be previewed and evaluated before use; no new voice or video was generated as part of this update.

## Subtitle requirement update — 22 November 2026

- The user specified that subtitles must be included.
- Episode 001 DRAFT v2 has a captioned export; subtitle wording, timing, readability and placement remain unverified and must be checked against the final audio before approval.
- The existing Episode 001 text/caption spec sets English captions, maximum two lines, high contrast and a bottom safe area as working requirements. Subtitles should not reveal quiz answers during response pauses.
- Broader language policy and subtitle styling across the series remain OPEN. No new render was started for this update.

## Canonical character reference update — 22 November 2026

The user approved v5 as the new canonical reference. Existing Episode 001 video assets and composite remain based on v4 and should be treated as older drafts. Future character generation should use v5 after updating the corresponding tool reference asset.
