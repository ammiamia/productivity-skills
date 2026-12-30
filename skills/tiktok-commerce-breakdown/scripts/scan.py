"""Sample vertical edits on a 30 Hz grid. Heuristic candidates, not semantics."""
from pathlib import Path
import subprocess as sp
import json
import sys

from PIL import Image, ImageDraw, ImageChops, ImageStat


def scan(video, folder):
    folder.mkdir()
    args = ["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", video,
            "-an", "-vf", "fps=30,scale=270:480,format=gray", "-f", "rawvideo", "-"]
    previous = begin = None
    cards, cuts = [], []
    n = 0
    with sp.Popen(args, stdout=sp.PIPE) as proc:
        while raw := proc.stdout.read(270*480):
            frame = Image.frombytes("L", (270, 480), raw)
            body = frame.crop((0, 40, 270, 315))
            if previous is not None:
                change = ImageStat.Stat(ImageChops.difference(body, previous)).mean[0]
                if change >= 32:
                    cuts.append(round(n/30, 3))
            previous = body
            band = frame.crop((0, 360, 270, 425))
            white = sum(band.histogram()[249:]) / (270*65)
            if white >= .05 and begin is None:
                begin = n
            if white < .05 and begin is not None:
                if n-begin >= 9:
                    cards.append([begin, n])
                begin = None
            if n % 20 == 0:
                slot = (n//20) % 24
                if slot == 0:
                    page = Image.new("L", (6*135, 4*260))
                    draw = ImageDraw.Draw(page)
                x, y = slot%6*135, slot//6*260
                page.paste(frame.resize((135, 240)), (x, y))
                draw.text((x+4, y+241), f"{n/30:.2f}s", fill=255)
                if slot == 23:
                    page.save(folder/f"{n//480:03}.jpg", quality=92)
            n += 1
        if proc.wait() or not n:
            raise ValueError("decode failed")
    if begin is not None and n-begin >= 9:
        cards.append([begin, n])
    if n % 480:
        page.save(folder/f"{(n-1)//480:03}.jpg", quality=92)
    result = dict(frames30=n, candidate_cuts_s=cuts,
                  white_cards_s=[[round(a/30,3), round(b/30,3), b-a] for a,b in cards])
    (folder/"scan.json").write_text(json.dumps(result), encoding="utf8")
    print(json.dumps(result))


if __name__ == "__main__":
    scan(*map(Path, sys.argv[1:]))
