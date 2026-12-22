"""Align proposed visual accents to nearby audio attacks on a composition timeline."""
import argparse
import json
import math
from pathlib import Path
import subprocess

import numpy as np


def attacks(path, duration):
    # Mono, 5 ms hop. Pad left to retain the attack at zero.
    cmd = ["ffmpeg", "-v", "error", "-nostdin", "-i", str(path), "-t", str(duration),
           "-map", "0:a:0", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"]
    samples = np.frombuffer(subprocess.check_output(cmd), dtype="<f4")
    if not samples.size:
        raise ValueError("empty audio")
    windows = np.lib.stride_tricks.sliding_window_view(np.pad(samples, (320, 320)), 320)[::80]
    spectrum = np.abs(np.fft.rfft(windows * np.hanning(320)))
    flux = np.maximum(np.diff(spectrum, axis=0), 0).sum(axis=1)
    floor = max(0.05, 0.09 * flux.max(), 3 * np.median(flux))
    peaks = np.flatnonzero((flux[1:-1] > floor) & (flux[1:-1] >= flux[:-2])
                           & (flux[1:-1] > flux[2:])) + 1
    return [round(max(0, (int(i) - 1) / 200), 3) for i in peaks if (i-1)/200 < duration]


def plan(events, peaks, fps, duration, tolerance):
    end = math.ceil(duration * fps)
    frames = [round(e["at"] * fps) for e in events]
    holds = [max(1, math.ceil(e.get("hold", 0) * fps)) for e in events]
    if not events or len({e["id"] for e in events}) != len(events):
        raise ValueError("provide unique event ids and at least one event")
    limits = frames[1:] + [end]
    for e, f, h, limit in zip(events, frames, holds, limits):
        if e["at"] < 0 or e.get("hold", 0) < 0 or f + h > limit:
            raise ValueError("check event order, duration and holds")
    earliest = 0
    result = []
    for e, f, h, limit in zip(events, frames, holds, limits):
        valid = [t for t in peaks if abs(t - e["at"]) <= tolerance
                 and earliest <= round(t * fps) <= limit - h]
        hit = None if e.get("locked") or not valid else min(valid, key=lambda t: abs(t-e["at"]))
        frame = f if hit is None else round(hit * fps)
        result.append(dict(e, frame=frame, attack_s=hit, shift_frames=frame-f))
        earliest = frame + h
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("events", type=Path)
    p.add_argument("output", type=Path)
    p.add_argument("--audio", type=Path)
    p.add_argument("--fps", type=float, default=60)
    p.add_argument("--duration", type=float, required=True)
    p.add_argument("--window-ms", type=float, default=85)
    a = p.parse_args()
    if not (0 < a.fps <= 240 and 0 < a.duration <= 180 and 0 <= a.window_ms <= 500):
        p.error("expected fps (0,240], duration (0,180] seconds, window [0,500] ms")
    try:
        events = json.loads(a.events.read_text(encoding="utf-8-sig"))
        peaks = attacks(a.audio, a.duration) if a.audio else []
        cues = plan(events, peaks, a.fps, a.duration, a.window_ms / 1000)
        with a.output.open("x", encoding="utf-8") as out:
            json.dump(dict(fps=a.fps, duration=a.duration, cues=cues), out, indent=2, ensure_ascii=False)
    except (OSError, ValueError, TypeError, KeyError, OverflowError, subprocess.CalledProcessError) as exc:
        p.error(str(exc))


if __name__ == "__main__":
    main()
