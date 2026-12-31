"""Make a silent review cut and sidecars from one local screen recording."""
import argparse
import json
import math
import subprocess
from pathlib import Path

FPS = 30


def stamp(frame):
    seconds, ms = divmod(round(frame * 1000 / FPS), 1000)
    minutes, seconds = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours:02}:{minutes:02}:{seconds:02},{ms:03}"


def render(source, plan, out):
    source = source.resolve(strict=True)
    cuts = json.loads(plan.read_text(encoding="utf-8-sig"))
    if not source.is_file() or not isinstance(cuts, list) or not cuts:
        raise ValueError("Expected local recording and nonempty array of cuts")
    filters, labels, timeline, subtitles = [], [], [], []
    cursor = 0
    for i, cut in enumerate(cuts):
        start, end = cut["in"], cut["out"]
        if not all(type(v) in (int, float) and math.isfinite(v) and v >= 0
                   for v in (start, end)):
            raise ValueError(f"Invalid seconds in cut {i+1}")
        a, b = round(start * FPS), round(end * FPS)
        proof = cut["proof"].strip()
        caption = " ".join(cut.get("caption", "").split())
        if b <= a or not proof:
            raise ValueError(f"Need visible evidence and positive frames in cut {i+1}")
        stop = cursor + b - a
        timeline.append(dict(source_seconds=[start, end], source_frames_30fps=[a, b],
                             output_frames=[cursor, stop], proof=proof, caption=caption))
        if caption:
            subtitles.append(f"{len(subtitles)+1}\n{stamp(cursor)} --> {stamp(stop)}\n{caption}\n")
        filters.append(f"[v{i}]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[c{i}]")
        labels.append(f"[c{i}]")
        cursor = stop
    pins = "".join(f"[v{i}]" for i in range(len(cuts)))
    filters.insert(0, f"[0:v:0]setpts=PTS-STARTPTS,fps={FPS},pad=ceil(iw/2)*2:ceil(ih/2)*2,split={len(cuts)}{pins}")
    filters.append("".join(labels) + f"concat=n={len(cuts)}:v=1:a=0,setpts=N/({FPS}*TB)[out]")
    out.mkdir(parents=True, exist_ok=False)
    video = out / "rough.mp4"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-n", "-i", str(source),
                    "-filter_complex", ";".join(filters), "-map", "[out]", "-an",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17", str(video)], check=True)
    actual = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0",
                                      "-count_frames", "-show_entries", "stream=nb_read_frames",
                                      "-of", "csv=p=0", str(video)]).strip()
    if actual != str(cursor).encode():
        raise ValueError(f"Expected {cursor} frames, got {actual!r}. Check source bounds. Discard this cut.")
    (out / "captions.srt").write_text("\n".join(subtitles), encoding="utf-8")
    manifest = dict(source=source.name, fps=FPS, frames=cursor, cuts=timeline)
    (out / "timeline.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("source", "plan", "out"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    render(args.source, args.plan, args.out.resolve())
