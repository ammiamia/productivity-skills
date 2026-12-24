"""Offline checks for a physical-product roundup. No network or publishing."""
import argparse
import datetime as dt
import json
import math
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import urlsplit


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def write(path, data):
    with Path(path).open("x", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2, allow_nan=False)


def link(s):
    u = urlsplit(s)
    return u.scheme in ("https", "http") and bool(u.hostname) and not u.username


def select(data, today):
    a, b, c, d = [dt.date.fromisoformat(data[k]) for k in
                  ("previous_start", "previous_end", "start", "end")]
    if data.get("comparison") == "week_to_date":
        require(a.weekday() == 0 and c-a == dt.timedelta(days=7) and
                0 <= (b-a).days < 7 and b-a == d-c,
                "Need matching Monday-based periods one week apart")
    else:
        require(a <= b and b + dt.timedelta(days=1) == c and b-a == d-c,
                "Need equal consecutive periods")
    require(1 <= (today-d).days <= 7, "Stale or unfinished period")
    require(data["market"].strip() and data["metric"] in
            ("active_ads", "new_ads", "unique_creatives"), "Check market/metric")
    n = data["count"]
    require(type(n) is int and n > 0, "Invalid count")
    valid, rejected, picks = [], [], []
    for i, row in enumerate(data["items"]):
        try:
            require(row["verified"] is True and all(row[k].strip() for k in
                    ("product", "store", "use", "action")), "unverified")
            require(all(link(row[k]) for k in ("source", "sku", "demo")), "missing source")
            x, y = row["now"], row["before"]
            require(type(x) is type(y) is int and x > y >= 0, "no verified increase")
            valid.append(dict(row, delta=x-y))
        except (ValueError, KeyError, AttributeError, TypeError) as e:
            rejected.append([i, str(e)])
    seen = set()
    for row in sorted(valid, key=lambda x: (-x["delta"], -x["now"])):
        keys = {(k, row[k].strip().casefold()) for k in ("product", "store", "use")}
        duplicates = sorted(k for k, v in keys & seen)
        if duplicates or len(picks) == n:
            rejected.append([row["product"], duplicates or "reserve"])
        else:
            seen.update(keys)
            picks.append(row)
    require(len(picks) == n, f"Only {len(picks)}/{n} eligible. Excluded {rejected}")
    return {**{k: v for k, v in data.items() if k != "items"},
            "checked": today.isoformat(), "picks": picks, "excluded": rejected}


def plan(lock, rhythm):
    rows, beats = lock["picks"], rhythm["beats"]
    require(len(rows) == len(beats) == lock["count"] > 0, "Product count mismatch")
    require(rhythm["reference"].strip(), "Missing reference")
    shots = []
    end = 0
    for label, seconds in [("hook", rhythm["hook"]), *zip(rows, beats),
                           ("tail", rhythm["tail"])]:
        require(type(seconds) in (int, float) and math.isfinite(seconds) and
                seconds >= 0 and (seconds >= .001 or
                (seconds == 0 and isinstance(label, str))), "Invalid duration")
        if seconds:
            start = end
            end += round(seconds * 1000)
            shots.append(dict(start_ms=start, end_ms=end, subject=label))
    return dict(reference=rhythm["reference"], duration_ms=end, shots=shots)


def stamp(t):
    h, m, s, ms = map(int, re.split("[:,]", t))
    require(0 <= m < 60 and 0 <= s < 60 and 0 <= ms < 1000, "Invalid timestamp")
    return ((h*60+m)*60+s)*1000+ms


def qa(video, captions):
    path = str(Path(video).resolve(strict=True))
    streams = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_streams", "-of", "json", path]))["streams"]
    v = next((s for s in streams if s["codec_type"] == "video"), None)
    require(v and v["width"]*16 == v["height"]*9, "Expected 9:16 video")
    require(any(s["codec_type"] == "audio" for s in streams), "Missing audio")
    limit = float(v["duration"])*1000
    blocks = re.split(r"\n\s*\n", Path(captions).read_text(encoding="utf-8-sig").strip())
    last = 0
    for block in blocks:
        lines = block.splitlines()
        require(len(lines) >= 3 and lines[0].isdigit(), "Malformed SRT")
        start, end = map(stamp, lines[1].split(" --> "))
        require(last <= start < end <= limit+50, f"Bad cue {lines[0]}")
        last = end
    result = subprocess.run(["ffmpeg", "-nostdin", "-xerror", "-i", path, "-map",
                             "0:v:0", "-map", "0:a:0", "-af", "volumedetect",
                             "-f", "null", "-"], stderr=subprocess.PIPE, check=True)
    peak = re.search(rb"max_volume:\s*([-\d.]+) dB", result.stderr)
    require(peak and float(peak[1]) > -80, "Silent or unmeasurable audio")
    print(f"Decoded {limit/1000:.3f}s, {len(blocks)} cues, peak {peak[1].decode()} dB")


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    sub = cli.add_subparsers(required=True, dest="cmd")
    for command, args in (("select", "data output"), ("plan", "lock rhythm output"),
                          ("qa", "video captions")):
        parser = sub.add_parser(command)
        for arg in args.split():
            parser.add_argument(arg)
    opt = cli.parse_args()
    try:
        if opt.cmd == "select":
            write(opt.output, select(read(opt.data), dt.date.today()))
        elif opt.cmd == "plan":
            write(opt.output, plan(read(opt.lock), read(opt.rhythm)))
        else:
            qa(opt.video, opt.captions)
    except (OSError, ValueError, KeyError, TypeError, AttributeError,
            subprocess.CalledProcessError) as exc:
        sys.exit(f"BLOCKED {exc}")
