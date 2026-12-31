"""Export visible copy and a private drafting worksheet from the final edit."""
import json
import sys
from pathlib import Path

from render import card_events, subtitles


def timestamp(seconds):
    ms = round(seconds * 1000)
    return f"{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}"


def export(data, folder):
    total = sum(s["duration"] for s in data["shots"])
    cards = data.get("cards", [])
    captions = data.get("captions", [])
    if not cards and not captions:
        raise ValueError("empty timeline")
    card_events(cards, total)
    subtitles(captions, total)
    blocks = []
    notes = ["# 内部写稿底稿", "", "以下为文字出现时间。请对照画面另核切镜时间。", "",
             "封面主商品与动作：____　封面问句：____", "",
             "首选标题：____　另两个角度：____", ""]
    for track, rows in (("card", cards), ("caption", captions)):
        if not rows:
            continue
        lines = []
        for i, row in enumerate(rows, 1):
            a, b = timestamp(row["start"]), timestamp(row["end"])
            public = [*row.get("metrics", []), row["text"]]
            if row.get("tag"):
                public.append(row["tag"])
            lines.append(f"{i}\n{a} --> {b}\n" + "\n".join(public) + "\n\n")
            notes.append(f"- {a} → {b}　" + " / ".join(public).replace("\n", " / "))
        blocks.append((track + "s.srt", "".join(lines)))
        notes.append("")
    notes.extend(["## 看成片后填写", "",
                  "每品记录起止时间、切换前后画面、动作或声音落点、观看理由、可复用拍法。",
                  "核对封面数字归属、正文时间、结尾问题和素材授权。"])
    folder.mkdir()
    for name, content in blocks:
        (folder / name).write_text(content, encoding="utf-8-sig")
    (folder / "draft.md").write_text("\n".join(notes) + "\n", encoding="utf-8")


if __name__ == "__main__":
    src, destination = map(Path, sys.argv[1:])
    export(json.loads(src.read_text(encoding="utf-8-sig")), destination)
