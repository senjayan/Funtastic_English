# Technology Registry

| Component | Status | Evidence / notes | Decision |
|---|---|---|---|
| Python 3.13 | Available | Python launcher `py -0p` found local 3.13 | Use standard library for workspace automation |
| Git | Available | Git for Windows executable found; workspace is not currently a Git repository | Repository initialization pending because `.git` is read-only in current sandbox permissions |
| Blender 5.3.0 portable | Downloaded and extracted locally | Official requirements list 8 GB minimum RAM; user machine has 8 GB. `blender --version` succeeds. Available memory during setup was below 1 GiB | Engine available; POC rendering deferred by memory preflight |
| FFmpeg / ffprobe | Not available on PATH or checked common locations; this Blender build lacks FFmpeg output support | Quick technical test used JPEG frames packed into silent MJPEG AVI with standard-library code. For production encode/edit workflow, evaluate an encoder and verify licence/source before adoption | Not installed |
| Node.js / npm | Not available | Not required for the initial standard-library tooling | Defer |
| Python media modules | Not available in current Python | PIL, cv2, numpy, imageio, moviepy, psutil and matplotlib were absent in inspection | Avoid dependency installation for initial test |
| Blender Skills (EL4CTEO) | Candidate only | MIT-licensed public repository; supports Codex and requires Blender 5.2+; includes automation/install scripts that require inspection | Do not install until Blender baseline works and every installer/script is reviewed |
| Blender MCP | Not selected | Repository indicates telemetry is enabled by default | Not needed for deterministic local scene generation |

See official sources in `documentation/TECHNICAL_SOURCES.md` for requirements, download, licence and candidate repository details. No external tool was installed during this setup.
