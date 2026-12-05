# Episode 001 — Character Animation and Voice Workflow v1

**Status:** Animation/tool route remains OPEN. Voice age target is APPROVED by the user: Adhiraiyan should sound like an approximately eight-year-old boy, not an adult man.  
**Purpose:** Correct the gap between Adhiraiyan’s story-character role and the full-screen talking Photo Avatar used in DRAFT v2.

## Diagnosis

The canonical character sheet remains the approved identity reference. The problem is the performance format: a still illustration was turned into a face-to-camera speaking avatar and used as a full-frame scene. That makes the image appear to speak as a presenter, while the story requires Adhiraiyan to act in his world. Separate story clips were muted and had no narration track underneath them, creating the reported silent patches.

A Photo Avatar is useful for scripted lip-sync and presenter moments. It is not the same thing as a rigged animated character that can act, move around a scene, handle props, and react continuously.

## Recommended character-led format

- Keep the approved face, hairstyle, glasses, proportions, and recognisable Tamil Nadu identity from `Adhiraiyan_Reference_v5_Character_Sheet.png`.
- Create production poses and expression assets as derivatives of that sheet; do not replace or alter the locked canonical reference.
- Let Adhiraiyan lead the action through the episode. Use a voice-over during story action and learning visuals. Use direct-to-camera lip-sync only when he intentionally addresses the viewer.
- Plan every shot with a clear action, facial expression, posture, prop state, and screen direction. Keep outfits flexible by story.
- Build a continuous narration/music/ambience mix in an editor that supports separate audio and picture tracks. Keep silence only for intentional response pauses, with a visible prompt to the child.

## HeyGen routes to evaluate

| Need | Candidate route | What it offers | Limitation / use |
|---|---|---|---|
| Illustrated Adhiraiyan speaks briefly | **Avatar IV** from the approved character look | HeyGen recommends Avatar IV for virtual, illustrated, 3D, and non-human characters; custom motion can be described per scene. | Still a talking-avatar performance; use sparingly and test expression and mouth movement on the approved design. |
| Expression and gesture tied to particular lines | **Avatar VI** in AI Studio, if available in this workspace/model picker | HeyGen says script cues can direct tone and gestures; custom motion can pair a gesture with the words that trigger it. | Still a speaking-avatar tool rather than a full animation rig; verify identity consistency and available model access before adopting. |
| A short acted moment (turn, reach, point, react) | Single Scene Cinematic / Avatar Shot | Prompt can describe action, pose, expression and camera behavior. | Short shots (custom duration 4–15 seconds in the published guide) and higher per-generation cost; reserve for story beats that cannot be shown well with a still or simple motion. |
| Voice-over across moving story visuals | Separate British-English audio track plus animated/story footage | Keeps Adhiraiyan visibly acting while his voice continues across cutaways. | Requires a multitrack editor or a HeyGen workflow that supports independent audio under picture; the prior 48-scene whole-frame assembly did not do this. |

## Voice and performance workflow

1. **Set the voice brief:** a natural, warm, playful voice that sounds like an approximately eight-year-old boy, not an adult man; clearly articulated with consistent `en-GB` pronunciation. Do not imitate a regional accent based on Adhiraiyan’s Tamil Nadu identity. The current adult-sounding Lewis voice is not approved for the character.
2. **Preview voices first:** HeyGen’s Studio voice preview can be auditioned without rendering avatar movement. A new avatar render is required to evaluate the actual face/gesture performance and may consume credits.
3. **Assign clear delivery:** use brief tone cues for curiosity, surprise, delight, thoughtfulness and reassurance. Keep sound exemplars slow and accurate; do not let excitement distort the phonemes.
4. **Direct one visible movement at a time:** e.g., “On ‘What do you notice?’, lean in slightly and raise the eyebrows; then hold still while the viewer answers.” Give separate cues for gaze, gesture and expression rather than stacking many actions.
5. **Align voice and body:** the emotional energy in the audio needs to match the requested expression. If the voice sounds flat, a gesture prompt alone may not produce a convincing reaction.
6. **Test a short scene before the episode:** check face/hair/glasses identity, lip-sync, eye line, posture, hands, expression, British pronunciation, background edges and whether the output still reads like a talking still. Do not repeat the full 8-minute render to test a voice or motion change.
7. **Assemble narration separately:** continue the voice-over through story-action shots. Mute original sound only when the clip has no useful production audio; then add the intended narration, ambience or sound effect on its own track. Keep designed child-response pauses deliberate and short.

### Example scene direction (draft)

**Dialogue:** “Wait—what sound do you hear at the start of *apple*?”  
**Voice:** curious and inviting; clear `en-GB`; give the child a short response pause.  
**Face/posture:** eyebrows lift; slight forward lean; then still, attentive listening.  
**Camera/action:** medium shot at the activity table; Adhiraiyan looks from the apple to the viewer.  
**Edit/audio:** narration stays audible over the cut to the apple close-up; a light response pause follows the question.

This is a production-direction example, not a script revision.

## Cost and approval boundary

The current composite is a review draft; do not spend credits replacing the full episode until the short character/voice test passes. HeyGen currently documents Avatar VI Turbo at 20 credits per minute and Avatar VI Pro at 40 credits per minute; a full-episode rerender can consume most or all of the remaining Creator balance. Confirm the live model, rate and balance before any paid test. No test, avatar change or video generation was started while preparing this workflow.

## References

- [HeyGen Photo Avatars: setup, motion engines and limitations](https://help.heygen.com/en/articles/10034438-how-to-get-started-with-photo-avatars)
- [HeyGen custom motion prompts for Avatar IV and V](https://help.heygen.com/en/articles/12805098-fine-tune-avatar-gestures-and-movements-with-custom-motion-prompts-avatar-iv-v)
- [HeyGen Avatar VI: line-linked voice, expression and gesture controls](https://help.heygen.com/en/articles/18491569-how-to-use-avatar-6-vi-in-heygen)
- [HeyGen single-scene Presenter and Cinematic modes](https://help.heygen.com/en/articles/12623520-animate-your-avatar-from-a-photo-using-the-single-scene-tool)
- [HeyGen Studio voice selection and custom audio](https://help.heygen.com/en/articles/11049837-create-your-first-video-in-our-studio)
- [HeyGen credit rates](https://help.heygen.com/en/articles/15126059-how-to-use-credits-on-heygen)


