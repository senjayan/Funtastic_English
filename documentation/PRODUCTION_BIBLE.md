# Production Bible — Funtastic_English

**Status:** Initial technical working document. The project overview remains authoritative for creative and curriculum decisions.

## Objective

Develop a sustainable production pipeline with no additional spend as the default. The initial engineering proof was a small procedural Blender scene. It is complete. Current work is refining a rough local Adhiraiyan blockout. A four-second silent acting preview exercises the weighted limb meshes and head controls; this remains technical work, not an approved character design or episode. No cloud use or paid services are authorised.

## Source of truth

- Project and creative direction: `00_MASTER_DOCUMENT/Project_Overview.md`.
- Episode stages and approval/status rules: `00_MASTER_DOCUMENT/Script_Approval_Workflow.md`.
- Character identity: `01_CHARACTER_BIBLE/Adhiraiyan_Character.md` and locked v5 model sheet.
- Technical implementation state: `PROGRESS.md`, `IMPLEMENTATION_PLAN.md`, `TECHNOLOGY_REGISTRY.md`, `DECISION_LOG.md`.
- Measured performance: `BENCHMARKS.md`.
- Spending: `COST_LEDGER.md`.
- Generated and source assets: `ASSET_REGISTRY.md`.

Do not duplicate project facts as new approvals here. If records conflict, preserve the more specific approved source and log the discrepancy for resolution.

## Production principles

1. Prefer deterministic, local and reusable assets where quality permits.
2. Use proxy/blockout assets before costly or detailed production.
3. Keep voice, music and effects in separate, replaceable tracks; dialogue intelligibility takes priority.
4. Build captions from reviewed dialogue and check timing and spelling.
5. Render a short representative scene before committing to a longer sequence.
6. Record render settings, duration, machine state and observed quality. A successful script or scene build is not a successful render.
7. Keep generated test work away from approved scripts and final deliverables.

## Cost/privacy gates

Default additional spend is $0. No paid API, credit purchase, cloud render or paid generation is authorised by this document. No personal photograph or voice recording may be sent to an external service without explicit authorisation. Free software downloads may be considered, but inspect source, licence, scripts, network behaviour and install footprint before use.

## Technical test scope

`experiments/blender_apple_room/` describes a 10-second 640×360, 15 fps procedural scene. It uses only primitive meshes and generated materials; it excludes Adhiraiyan, personal images, dialogue and educational text. The test should create a native `.blend`, a video if Blender is available, and preview frames. The project’s hardware screenshot lists i5-1235U, 8 GB RAM, Intel UHD Graphics with 128 MB reported graphics memory, and 477 GB storage. This is a low-memory integrated-graphics machine; the test must use conservative resolution and CPU-aware settings.

## QA checklist

- Verify output file exists and has non-zero size.
- Confirm expected frame dimensions, frame rate and duration using Blender metadata or ffprobe when available.
- Inspect beginning, middle and final frames for framing, clipping, flicker and continuity.
- Listen to the full mix if audio is present; check dialogue intelligibility and caption alignment.
- Record unverified checks explicitly. Never mark missing tool-based checks as passed.
