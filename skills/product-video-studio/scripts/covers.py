"""Render editable-by-JSON vertical cover layouts. Requires Pillow 10+."""
import argparse
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageColor

# name, paper, ink, accent, title lines, card rectangles
LAYOUTS = [
    ("HOW TO", "#152C26", "#FFFFFF", "#B7F479", ["Find the", "exact line"], [(84, 890, 996, 1510)]),
    ("ROUNDUP", "#FCEACB", "#302328", "#FF8053", ["3 tools for", "interviews"], [(80, 880, 520, 1250), (556, 880, 996, 1250), (80, 1280, 996, 1570)]),
    ("COMPARE", "#201D42", "#FFFFFF", "#B6A2FF", ["Which one", "fits you?"], [(72, 872, 526, 1540), (554, 872, 1008, 1540)]),
    ("BEFORE / AFTER", "#EAF3FF", "#142D53", "#73B9FF", ["From noise", "to notes"], [(80, 840, 1000, 1150), (80, 1220, 1000, 1530)]),
    ("CREATOR", "#421D35", "#FFF6E8", "#FFACC9", ["My editing", "shortcut"], [(98, 344, 982, 1070)]),
    ("NEW FEATURE", "#F2F3CF", "#222E26", "#A6D667", ["Tap to", "replay"], [(90, 815, 990, 1540)]),
]


def render(number, font, data, base):
    name, bg, ink, accent, lines, boxes = LAYOUTS[number-1]
    bg, ink, accent = [data.get(k, v) for k, v in zip(("paper","ink","accent"), (bg,ink,accent))]
    lines = data.get("lines", lines)
    images = data.get("images", [])
    if not isinstance(lines, list) or len(lines) != 2 or not all(isinstance(t, str) and t.strip() for t in lines):
        raise ValueError("Supply two short title lines")
    if len(images) != len(boxes) and "images" in data:
        raise ValueError(f"Expected {len(boxes)} images")
    im = Image.new("RGB", (1080,1920), bg)
    d = ImageDraw.Draw(im)

    def label(x, y, text, size, maxw, color):
        while size >= 32:
            f = ImageFont.truetype(str(font), size)
            if d.textlength(text, font=f) <= maxw:
                d.text((x,y),text,font=f,fill=color,anchor="lt")
                return
            size -= 2
        raise ValueError("Shorten cover text")

    for i in range(4):
        d.ellipse((760+i*78, -490+i*12, 1480+i*78, 230+i*12), outline=accent, width=12)
    d.rounded_rectangle((84,235,142,293),radius=16,fill=accent)
    label(169,243,data.get("badge",name),46,735,ink)
    y = 1130 if number == 5 else 382
    label(80,y,lines[0],164,920,ink)
    d.rounded_rectangle((78,y+179,998,y+368),radius=38,fill=accent)
    label(104,y+197,lines[1],154,862,"#141922" if sum(ImageColor.getrgb(accent)[:3])>390 else "white")
    for i,(x,t,r,b) in enumerate(boxes):
        w,h = r-x,b-t
        card = Image.new("RGB",(w,h),"white")
        c = ImageDraw.Draw(card)
        if images:
            with Image.open(base/images[i]) as src:
                src = ImageOps.exif_transpose(src).convert("RGBA")
                if data.get("fit") == "fill":
                    src = ImageOps.fit(src,(w,h),method=Image.Resampling.LANCZOS)
                else:
                    src = ImageOps.contain(src,(w,h),method=Image.Resampling.LANCZOS)
                card.paste(src,((w-src.width)//2,(h-src.height)//2),src)
        else:
            # Abstract placeholders only. No product claims or screenshots.
            c.rounded_rectangle((28,26,w-28,h-26),radius=30,fill="#F1F2F5")
            if number==5:
                c.ellipse((w//2-134,94,w//2+134,362),fill=accent)
                c.rounded_rectangle((w//2-270,397,w//2+270,h+290),radius=250,fill=accent)
            elif number in (2,3):
                side=min(w,h)//2
                x0,y0=(w-side)//2,(h-side)//2
                if i==0:
                    c.ellipse((x0,y0,x0+side,y0+side),fill=accent)
                    c.ellipse((x0+side//3,y0+side//3,x0+side*2//3,y0+side*2//3),fill="white")
                elif i==1:
                    c.polygon([(w//2,y0),(x0+side,y0+side),(x0,y0+side)],fill="#3F55C7")
                else:
                    c.rounded_rectangle((x0,y0,x0+side,y0+side),radius=25,fill="#188365")
            elif number==6 or (number==4 and i==0):
                for j in range(31):
                    a = (j*67%97+16)*h//340
                    cx=84+j*(w-168)//30
                    c.rounded_rectangle((cx-7,h//2-a,cx+7,h//2+a),radius=7,fill="#254A3A" if j<16 else "#91AEC4")
                c.rectangle((w//2-4,42,w//2+4,h-42),fill=accent,width=8)
            else:
                for j in range(4):
                    top=(j+1)*h//5
                    c.rounded_rectangle((72,top-14,w-90-(j%2)*160,top+14),radius=14,fill=accent if j==1 else "#ABB5C3")
        mask=Image.new("L",(w,h))
        ImageDraw.Draw(mask).rounded_rectangle((0,0,w-1,h-1),radius=44,fill=255)
        im.paste(card,(x,t),mask)
    if number==3:
        d.ellipse((467,1133,613,1279),fill=accent)
        label(490,1177,"VS",64,110,"#141922")
    label(86,1644,data.get("series","LAYOUT STUDY   /   %02d" % number),38,885,ink)
    return im


if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("output",type=Path)
    p.add_argument("--font",required=True)
    p.add_argument("--config",type=Path)
    a=p.parse_args()
    if a.config:
        config=json.loads(a.config.read_text(encoding="utf-8-sig"))
        if config["layout"] not in range(1,7) or not all(config.get(k) for k in ("lines","images","series","badge")):
            p.error("Use layout 1-6, lines, images, badge and series")
        result=render(config["layout"],a.font,config,a.config.parent)
    else:
        result=Image.new("RGB",(1140,1338),"#DDDFE4")
        for j in range(6):
            tile=render(j+1,a.font,{},Path(".")).resize((360,640),Image.Resampling.LANCZOS)
            result.paste(tile,(15+375*(j%3),19+660*(j//3)))
    with a.output.open("xb") as out:
        result.save(out,format="PNG")
