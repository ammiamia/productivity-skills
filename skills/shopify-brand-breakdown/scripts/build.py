"""Build a private review cut from locally prepared narration and evidence."""
import argparse
import json
import subprocess
import sys
from pathlib import Path


def run(*args):
    subprocess.run(args, check=True)


def clock(frame, ass=False):
    unit = 100 if ass else 1000
    seconds, fraction = divmod(round(frame * unit / 30), unit)
    h, rem = divmod(seconds, 3600)
    m, s = divmod(rem, 60)
    if ass:
        return f"{h}:{m:02}:{s:02}.{fraction:02}"
    return f"{h:02}:{m:02}:{s:02},{fraction:03}"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("episode", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--skills", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    src = args.episode.resolve()
    out = args.output.resolve()
    cfg = json.loads(src.read_text(encoding="utf-8-sig"))
    renderer = args.skills / "shorts-production/scripts/render.py"
    qa = args.skills / "viral-product-shorts/scripts/pipeline.py"
    for tool in (renderer, qa):
        if not tool.is_file():
            raise ValueError("Missing skill dependency " + str(tool))
    sections = ("hook", "case", "proof", "angle", "page", "test")
    shots, cues, events, stages = [], [], [], []
    frame = 0
    for i, row in enumerate(cfg["shots"], 1):
        stage = row["stage"]
        if not stages or stages[-1] != stage:
            stages.append(stage)
        text = row["line"].strip()
        if not text or any(c in text for c in "{}\\\r\n"):
            raise ValueError(f"Invalid caption {i}")
        if not row["source"].startswith(("https://", "http://")) or not row["note"].strip():
            raise ValueError(f"Missing evidence {i}")
        shot = {}
        for key in ("audio", "video"):
            path = (src.parent / row[key]).resolve()
            if not path.is_file():
                raise ValueError(f"Missing {path}")
            shot[key] = str(path)
            shot[key+"_start"] = float(row.get(key+"_start", 0))
        count = round(float(row["duration"]) * 30)
        if count < 1:
            raise ValueError("Invalid duration")
        end = frame + count
        shot["duration"] = count / 30
        shots.append(shot)
        cues.append(f"{i}\n{clock(frame)} --> {clock(end)}\n{text}\n")
        events.append(f"Dialogue: 0,{clock(frame,True)},{clock(end,True)},Cap,,0,0,0,,{text}")
        frame = end
    if stages != list(sections):
        raise ValueError(f"Expected stages in order {sections}")
    cover = float(cfg["cover"])
    if not 0 <= cover <= (frame-1)/30:
        raise ValueError("Invalid cover time")
    publish = "\n\n".join(cfg[k].strip() or "" for k in ("title","description","hashtags","tags"))
    if any(not cfg[k].strip() for k in ("title","description","hashtags","tags")):
        raise ValueError("Missing publishing copy")
    out.mkdir(parents=True, exist_ok=False)
    def save(name, value):
        (out/name).write_text(value, encoding="utf-8")
    save("Evidence.json", json.dumps(cfg, indent=2, ensure_ascii=False))
    save("Publish.txt", publish)
    save("English.srt", "\n".join(cues))
    save("English.ass", """[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Arial,43,&H00FFFFFF,&H00FFFFFF,&H00111111,&H00000000,-1,0,0,0,100,100,0,0,1,3,1,2,62,92,262,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(events)+"\n")
    save("manifest.json", json.dumps(dict(output="Review.mp4", captions="English.ass", shots=shots), indent=2))
    cmd = [sys.executable, renderer, out/"manifest.json"]
    run(*cmd, "--dry-run")
    if args.check:
        return
    run(*cmd)
    video = out/"Review.mp4"
    run(sys.executable, qa, "qa", video, out/"English.srt")
    ff = ["ffmpeg","-v","error","-n"]
    run(*ff,"-ss",str(cover),"-i",video,"-frames:v","1","-q:v","2",out/"Cover.jpg")
    run(*ff,"-i",video,"-vf","scale=360:640","-c:v","libx264","-c:a","copy",out/"Preview.mp4")


if __name__ == "__main__":
    main()
