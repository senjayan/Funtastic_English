"""Prepare a no-cost, 63-second local pipeline sample from the existing scratch read-through."""
from __future__ import annotations

import math
import struct
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parents[1] / "03_VIDEO_SCRIPTS" / "Full_Episode_001_A_First" / "Readthrough_Scratch_Hazel_UK_v1.wav"
DURATION = 63.2


def trim_voice() -> tuple[int, int]:
    with wave.open(str(SOURCE), "rb") as src:
        params = src.getparams()
        frames = round(DURATION * params.framerate)
        raw = bytearray(src.readframes(frames))
    # Short fade at the end avoids a digital click if the source frame does not end on silence.
    frame_bytes = params.sampwidth * params.nchannels
    fade_frames = min(round(0.08 * params.framerate), frames)
    max_sample = (1 << (8 * params.sampwidth - 1)) - 1
    min_sample = -max_sample - 1
    for n in range(fade_frames):
        factor = (fade_frames - n - 1) / max(fade_frames - 1, 1)
        offset = (frames - fade_frames + n) * frame_bytes
        for c in range(params.nchannels):
            pos = offset + c * params.sampwidth
            sample = int.from_bytes(raw[pos:pos + params.sampwidth], "little", signed=True)
            value = max(min(int(sample * factor), max_sample), min_sample)
            raw[pos:pos + params.sampwidth] = value.to_bytes(params.sampwidth, "little", signed=True)
    destination = ROOT / "voiceover_hazel_uk_temporary.wav"
    with wave.open(str(destination), "wb") as out:
        out.setparams(params._replace(nframes=frames))
        out.writeframes(raw)
    return params.framerate, frames


def create_music(rate: int, frames: int) -> None:
    """Create a quiet, original soft-pluck bed; no borrowed music or samples."""
    # D minor pentatonic, kept gentle under the scratch narration.
    notes = (293.66, 349.23, 440.00, 523.25, 587.33, 440.00, 349.23, 293.66)
    seconds_per_note = 1.25
    block_frames = 4096
    out_path = ROOT / "procedural_music_bed.wav"
    with wave.open(str(out_path), "wb") as out:
        out.setnchannels(2)
        out.setsampwidth(2)
        out.setframerate(rate)
        written = 0
        while written < frames:
            count = min(block_frames, frames - written)
            data = bytearray()
            for i in range(count):
                t = (written + i) / rate
                beat_index = int(t / seconds_per_note)
                freq = notes[beat_index % len(notes)]
                phase = (t % seconds_per_note) / seconds_per_note
                # Soft pluck with a light sustained harmonic; peak stays well below the voice.
                envelope = math.exp(-4.0 * phase)
                fundamental = math.sin(2 * math.pi * freq * t)
                overtone = 0.20 * math.sin(2 * math.pi * freq * 2.0 * t)
                pad = 0.12 * math.sin(2 * math.pi * (freq / 2.0) * t)
                amp = (fundamental + overtone + pad) * envelope * 0.08
                fade = min(1.0, t / 0.8, max(0.0, (DURATION - t) / 1.0))
                value = max(-32767, min(32767, int(amp * fade * 32767)))
                data.extend(struct.pack("<hh", value, value))
            out.writeframes(data)
            written += count


def main() -> None:
    rate, frames = trim_voice()
    create_music(rate, frames)
    print(f"Prepared {frames / rate:.3f}s scratch voice and matching procedural music at {rate} Hz")


if __name__ == "__main__":
    main()
