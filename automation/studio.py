#!/usr/bin/env python3
"""Small, dependency-free workspace doctor for the Funtastic_English pipeline."""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POC_SCRIPT = ROOT / "engines" / "blender" / "scripts" / "create_apple_room_poc.py"
AVI_PACKER = ROOT / "automation" / "make_mjpeg_avi.py"
OUTPUT = ROOT / "experiments" / "blender_apple_room" / "output"


def find_blender() -> str | None:
    explicit = os.environ.get("BLENDER_EXE")
    if explicit and Path(explicit).is_file():
        return explicit
    local_portable = ROOT / "tools" / "blender" / "portable" / "blender-5.3.0-windows-x64" / "blender.exe"
    if local_portable.is_file():
        return str(local_portable)
    return shutil.which("blender") or shutil.which("blender.exe")


def doctor() -> int:
    blender = find_blender()
    print(f"Workspace: {ROOT}")
    print(f"Python: {sys.version.split()[0]} ({sys.executable})")
    print(f"Git: {shutil.which('git') or 'not found on PATH'}")
    print(f"Blender: {blender or 'not found (set BLENDER_EXE to a local executable)'}")
    print(f"FFmpeg: {shutil.which('ffmpeg') or 'not found'}")
    print(f"ffprobe: {shutil.which('ffprobe') or 'not found'}")
    print(f"Scene recipe: {'present' if POC_SCRIPT.is_file() else 'missing'}")
    print(f"Git repository: {'yes' if (ROOT / '.git').exists() else 'no'}")
    return 0 if POC_SCRIPT.is_file() else 2


def resources() -> int:
    try:
        import ctypes

        class MemoryStatus(ctypes.Structure):
            _fields_ = [
            ("length", ctypes.c_ulong), ("memory_load", ctypes.c_ulong),
                ("total_phys", ctypes.c_ulonglong), ("avail_phys", ctypes.c_ulonglong),
                ("total_page_file", ctypes.c_ulonglong), ("avail_page_file", ctypes.c_ulonglong),
                ("total_virtual", ctypes.c_ulonglong), ("avail_virtual", ctypes.c_ulonglong),
                ("avail_extended_virtual", ctypes.c_ulonglong),
            ]

        status = MemoryStatus()
        status.length = ctypes.sizeof(status)
        if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
            raise OSError("GlobalMemoryStatusEx failed")
        print(f"Physical RAM total: {status.total_phys / 1024**3:.2f} GiB")
        print(f"Physical RAM available: {status.avail_phys / 1024**3:.2f} GiB")
        print(f"Memory load: {status.memory_load}%")
    except Exception as exc:  # report limits instead of failing the whole doctor
        print(f"RAM metrics unavailable: {exc}")
    try:
        usage = shutil.disk_usage(ROOT)
        print(f"Workspace drive free: {usage.free / 1024**3:.2f} GiB")
    except OSError as exc:
        print(f"Disk metrics unavailable: {exc}")
    print("Temperature/GPU metrics: not collected")
    return 0


def run_blender_poc(quick_test: bool = False, refined_test: bool = False, quality_test: bool = False) -> int:
    blender = find_blender()
    if not blender:
        print("BLOCKED: Blender is not installed/found. Set BLENDER_EXE to an existing Blender executable.")
        return 3
    if os.name == "nt":
        try:
            import ctypes
            class MemoryStatus(ctypes.Structure):
                _fields_ = [
                    ("length", ctypes.c_ulong), ("memory_load", ctypes.c_ulong),
                    ("total_phys", ctypes.c_ulonglong), ("avail_phys", ctypes.c_ulonglong),
                    ("total_page_file", ctypes.c_ulonglong), ("avail_page_file", ctypes.c_ulonglong),
                    ("total_virtual", ctypes.c_ulonglong), ("avail_virtual", ctypes.c_ulonglong),
                    ("avail_extended_virtual", ctypes.c_ulonglong),
                ]

            status = MemoryStatus()
            status.length = ctypes.sizeof(status)
            threshold = 512 * 1024**2 if quick_test else 1536 * 1024**2
            if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)) and status.avail_phys < threshold:
                print(f"BLOCKED: Only {status.avail_phys / 1024**3:.2f} GiB RAM is available; this run requires {threshold / 1024**3:.2f} GiB free.")
                return 4
        except Exception:
            print("RAM preflight unavailable; proceeding only because the user requested the local POC.")
    OUTPUT.mkdir(parents=True, exist_ok=True)
    cmd = [blender, "--background", "--python", str(POC_SCRIPT), "--", "--output-dir", str(OUTPUT)]
    if quick_test:
        cmd.append("--quick-test")
    if refined_test:
        cmd.append("--refined-test")
    if quality_test:
        cmd.append("--quality-test")
    print("Running one background Blender process:", subprocess.list2cmdline(cmd))
    result = subprocess.run(cmd, cwd=ROOT, check=False)
    print(f"Blender exit code: {result.returncode}")
    suffix = "quality_test_v1" if quality_test else ("quick_test_v2" if refined_test else ("quick_test" if quick_test else "poc"))
    expected = [OUTPUT / f"apple_room_{suffix}.blend"]
    preview_frames = (1, 30, 60) if quality_test else ((1, 20, 40) if quick_test or refined_test else (1, 75, 150))
    expected.extend(OUTPUT / f"preview_{suffix}_{frame:03d}.png" for frame in preview_frames)
    missing = [str(path) for path in expected if not path.is_file() or path.stat().st_size == 0]
    if result.returncode != 0 or missing:
        if missing:
            print("FAILED: expected output missing or empty:")
            for path in missing:
                print(f"  {path}")
        return result.returncode or 5
    frame_pattern = f"frame_{suffix}_*.jpg"
    frames = sorted(OUTPUT.glob(frame_pattern))
    required_frames = 60 if quality_test else (40 if quick_test or refined_test else 150)
    if len(frames) != required_frames:
        print(f"FAILED: found {len(frames)} JPEG frames; expected {required_frames}.")
        return 6
    fps = 12 if quality_test else (8 if quick_test or refined_test else 15)
    avi_path = OUTPUT / f"apple_room_{suffix}.avi"
    packer = subprocess.run([sys.executable, str(AVI_PACKER), "--input-dir", str(OUTPUT),
                             "--pattern", frame_pattern, "--output", str(avi_path),
                             "--width", "1280" if quality_test else ("320" if quick_test or refined_test else "640"),
                             "--height", "720" if quality_test else ("180" if quick_test or refined_test else "360"),
                             "--fps", str(fps)],
                            cwd=ROOT, check=False)
    if packer.returncode != 0 or not avi_path.is_file() or avi_path.stat().st_size == 0:
        print("FAILED: MJPEG AVI assembly did not produce a valid non-empty output.")
        return packer.returncode or 7
    print(f"Verified scene, previews, {avi_path.name}, and frame count: {OUTPUT}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("doctor", help="show local tool availability")
    sub.add_parser("status", help="show key project asset status")
    sub.add_parser("resources", help="show available RAM and disk where supported")
    exp = sub.add_parser("experiment", help="run a named local experiment")
    exp.add_argument("name", choices=["blender-poc"])
    exp.add_argument("--quick-test", action="store_true", help="render a 5-second 320x180 low-sample test")
    exp.add_argument("--refined-test", action="store_true", help="make a separate higher-sample 5-second motion pass")
    exp.add_argument("--quality-test", action="store_true", help="render a separate 5-second 1280x720 quality pass")
    args = parser.parse_args()
    if args.command == "doctor":
        return doctor()
    if args.command == "resources":
        return resources()
    if args.command == "experiment":
        return run_blender_poc(quick_test=args.quick_test, refined_test=args.refined_test,
                               quality_test=args.quality_test)
    print("Project: Funtastic_English")
    print("Adhiraiyan v5 identity: locked reference present" if (ROOT / "01_CHARACTER_BIBLE" / "Character_References" / "Adhiraiyan_Reference_v5_Character_Sheet.png").exists() else "Adhiraiyan v5 identity: check reference path")
    print("Technical POC: prepared, not run" if not list(OUTPUT.glob("*")) else f"Technical POC outputs present: {OUTPUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
