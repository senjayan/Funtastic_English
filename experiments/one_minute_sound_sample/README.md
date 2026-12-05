# Funtastic_English One-Minute Sound Sample

**Status:** Local technical sample rendered. This is not an approved episode or a locked production method.

## Sample

- Video: `Funtastic_English_One_Minute_Sound_Sample_DRAFT.mp4`
- Subtitle sidecar: `Funtastic_English_One_Minute_Sample_DRAFT.srt`
- Native Blender project: `Funtastic_English_One_Minute_Sample_DRAFT.blend`
- Picture: 1280 x 720, 12 fps, 758 frames, H.264 MP4; 63.167 seconds.
- Audio: AAC, stereo, 48 kHz; 63.189 seconds. The MP4 contains both a video and an audio stream.
- Cost: $0. Rendered locally with Blender 5.3.0 and Python standard library tools; no paid service or external upload was used.

## What is in it

- The visuals use the existing activity-room background and a local cutout derived from the locked v5 character reference. The face, hairstyle and glasses were not redesigned.
- Adhiraiyan appears in the silent opening plate; the remaining visuals focus on the learning clues while the dialogue plays as voiceover. There is no lip-sync or full character animation, so the still image is not shown pretending to speak.
- The dialogue excerpt comes from the opening of Episode 001 `Script_Draft_v4.md`, which remains **DRAFT**. The script was not changed.
- The temporary voice is the existing locally synthesized Microsoft Hazel English (Great Britain) scratch read-through. Hazel is an adult voice and does **not** meet the approved approximately eight-year-old boy voice target.
- A quiet original music bed was generated locally from tones; no third-party music or audio was used.
- Captions are burned into the video and provided as an SRT sidecar. Timing is an initial estimate against the scratch read-through; exact subtitle sync remains unverified.

## Review limits

The video and audio stream durations and file structure were checked, and representative stills were visually inspected. The user reviewed the sample and said the visuals looked nice but did not feel like a natural animated video; the pace felt slow, the scenes lacked coherence, and the voice did not sound like a child. The assistant did not independently listen to the final file in this session, so exact audio balance and subtitle timing remain unverified. These comments are feedback on a technical sample, not approval of its voice, script, style or pipeline.

Keep this sample in `experiments/`. Do not move it to approved scripts or final video delivery folders. The approach remains a **test direction**, not a permanent style or pipeline decision.

## Rebuild

From this directory, prepare the audio with `py -3 prepare_audio.py`, then run `build_sample_video.py` with the portable Blender executable. `make_character_cutout.ps1` recreates the derived local cutout from the canonical v5 sheet. `encode_sample.py` re-encodes the saved storyboard plates after audio-level changes.
