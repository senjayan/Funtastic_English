#!/usr/bin/env python3
"""Pack sequential JPEG images into a silent Motion-JPEG AVI using stdlib only."""
from __future__ import annotations

import argparse
import re
import struct
from pathlib import Path


def chunk(tag: bytes, data: bytes) -> bytes:
    body = tag + struct.pack("<I", len(data)) + data
    return body + (b"\0" if len(data) & 1 else b"")


def list_chunk(kind: bytes, children: bytes) -> bytes:
    return chunk(b"LIST", kind + children)


def assemble(files: list[Path], destination: Path, width: int, height: int, fps: int) -> None:
    if not files:
        raise ValueError("No JPEG frames found")
    jpeg_frames = [path.read_bytes() for path in files]
    max_frame = max(map(len, jpeg_frames))
    frame_count = len(jpeg_frames)
    usec_per_frame = round(1_000_000 / fps)

    avih = struct.pack("<14I", usec_per_frame, max_frame * fps, 0, 0x10,
                       frame_count, 0, 1, max_frame, width, height, 0, 0, 0, 0)
    strh = struct.pack("<4s4sIHHIIIIIIIIhhhh", b"vids", b"MJPG", 0, 0, 0,
                       0, 1, fps, 0, frame_count, max_frame, 0xFFFFFFFF, 0,
                       0, 0, width, height)
    strf = struct.pack("<IiiHH4sIiiII", 40, width, height, 1, 24, b"MJPG",
                       width * height * 3, 0, 0, 0, 0)
    header = list_chunk(b"hdrl", chunk(b"avih", avih) +
                        list_chunk(b"strl", chunk(b"strh", strh) + chunk(b"strf", strf)))

    movi_data = bytearray()
    index_entries = []
    offset = 4  # relative to the 'movi' list type field
    for frame in jpeg_frames:
        frame_chunk = chunk(b"00dc", frame)
        index_entries.append(struct.pack("<4sIII", b"00dc", 0x10, offset, len(frame)))
        movi_data.extend(frame_chunk)
        offset += len(frame_chunk)
    movi = list_chunk(b"movi", bytes(movi_data))
    idx1 = chunk(b"idx1", b"".join(index_entries))
    avi_body = b"AVI " + header + movi + idx1
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(b"RIFF" + struct.pack("<I", len(avi_body)) + avi_body)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", required=True, type=Path)
    parser.add_argument("--pattern", required=True)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--width", required=True, type=int)
    parser.add_argument("--height", required=True, type=int)
    parser.add_argument("--fps", required=True, type=int)
    args = parser.parse_args()
    files = sorted(args.input_dir.glob(args.pattern), key=lambda p: int(re.search(r"(\d+)\.jpg$", p.name, re.I).group(1)))
    assemble(files, args.output, args.width, args.height, args.fps)
    print(f"Wrote silent MJPEG AVI: {args.output} ({len(files)} frames, {args.width}x{args.height}, {args.fps} fps)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
