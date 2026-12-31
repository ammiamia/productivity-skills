"""Build a frame-aligned product roundup from reviewed contiguous excerpts."""
from pathlib import Path
import json
import sys

from render import duration, main as render, card_events


def build(data, root):
    items = data["items"]
    if not 2 <= len(items) <= 3:
        raise ValueError("expected two or three products")
    shots, cards = [], []
    base = 0

    def add(start, end, text, **extra):
        cards.append(dict(start=(base+start)/30, end=(base+end)/30, text=text, **extra))

    for i, item in enumerate(items):
        n = item["frames"]
        path = (root/item["file"]).resolve()
        if type(n) != int or item["start"] < 0 or item["start"]+n/30 > duration(path)+.001:
            raise ValueError("invalid excerpt")
        shots.append(dict(file=str(path), start=item["start"], duration=n/30))
        delay = 0
        if not i:
            add(0, 40, data["intro"])
            delay = 43
        default = 72 if item.get("metrics") else [53, 37, 29][i]
        hold = item.get("title_frames", default)
        if type(hold) is not int or hold < 23 or delay + hold > n:
            raise ValueError("invalid title_frames")
        end = delay + hold
        extra = {k:item[k] for k in ("metrics","verified","source","evidence","observed") if k in item}
        add(delay, end, f"{i+1}. {item['name']}", **extra)
        notes = item["notes"]
        if not 2 <= len(notes) <= 4:
            raise ValueError("expected hook plus one to three observations")
        for j, note in enumerate(notes):
            start = note.get("at", end+7 if not j else
                             first+round(j*(n-first-53-6)/(len(notes)-1)))
            if not j:
                first = start
            end = start + note.get("hold", 53)
            if type(start) != int or type(end) != int or end > n:
                raise ValueError("card outside product")
            add(start, end, note["text"])
        base += n
    if data.get("cta"):
        shots.append(dict(slate=True, duration=49/30))
        add(0, 49, data["cta"])
        base += 49
    card_events(cards, base/30)
    return dict(shots=shots, captions=[], cards=cards,
                original_audio=data.get("original_audio") is True)


if __name__ == "__main__":
    src, plan, *video = map(Path, sys.argv[1:])
    data = build(json.loads(src.read_text(encoding="utf-8-sig")), src.resolve().parent)
    with plan.open("x", encoding="utf8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    if video:
        render(plan, *video)
