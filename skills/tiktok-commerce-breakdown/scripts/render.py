"""Assemble cleared clips, timed Chinese captions and an optional audio mix."""
from pathlib import Path
import unicodedata
import subprocess as sp
import json, sys, tempfile, math

def run(*args, cwd=None):
    sp.run(["ffmpeg","-nostdin","-v","error","-xerror","-n",*args],cwd=cwd,check=True)

def duration(path):
    return float(sp.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",path]))

def stamp(t):
    n=round(t*100)
    return f"{n//360000}:{n//6000%60:02}:{n//100%60:02}.{n%100:02}"

def subtitles(rows,total):
    ass="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Main,Microsoft YaHei,62,&H0000D7FF,&H0,&H00000000,&H0,-1,0,0,0,100,100,0,0,1,4,0,2,72,72,500,1
Style: Credit,Microsoft YaHei,36,&H00FFFFFF,&H0,&H00000000,&H0,0,0,0,0,100,100,0,0,1,2,0,2,72,72,440,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    prev=credits=0
    for row in rows:
        a,b=row["start"],row["end"]
        if not prev<=a<b<=total+.001 or stamp(a)==stamp(b):
            raise ValueError("caption timing")
        prev=b
        for style,value in [("Main",row["text"]),("Credit",row.get("tag",""))]:
            if not value:
                continue
            if style=="Credit":
                credits+=1
                if credits>1 or row.get("verified") is not True or not row.get("evidence") or not row.get("source") or value!="(data via "+row["source"]+")":
                    raise ValueError("unverified data credit")
            if any(x in value for x in "{}\\\r") or len(value.splitlines())>2 or (style=="Main" and "data via" in value.lower()):
                raise ValueError("caption text")
            value=value.replace("\n",r"\N")
            ass+=f"Dialogue: 0,{stamp(a)},{stamp(b)},{style},,0,0,0,,{value}\n"
    return ass

def card_events(cards, total):
    events = []
    prev = 0
    for c in cards:
        a, b = c["start"], c["end"]
        if not prev <= a < b <= total+.001 or b-a < .75:
            raise ValueError("card timing")
        prev = b

        def box(lines, y, size, dark=False):
            if not lines or len(lines) > 3:
                raise ValueError("card lines")
            widths = []
            for line in lines:
                if not line.strip() or any(ch in line for ch in "{}\\\n\r"):
                    raise ValueError("unsafe or empty card")
                widths.append(sum(1 if unicodedata.east_asian_width(ch) in "WF" else .65
                                  for ch in line)*size)
            w = int(max(widths))+80
            if w > 1000:
                raise ValueError("shorten card")
            h = (size+12)*len(lines)+26
            x = 540-w//2
            bg, fg = ("000000","FFFFFF") if dark else ("FFFFFF","000000")
            shape = (f"m 18 0 l {w-18} 0 b {w} 0 {w} 0 {w} 18 l {w} {h-18} "
                     f"b {w} {h} {w} {h} {w-18} {h} l 18 {h} b 0 {h} 0 {h} 0 {h-18} "
                     "l 0 18 b 0 0 0 0 18 0")
            def add(layer, px, py, style, value):
                events.append(f"Dialogue: {layer},{stamp(a)},{stamp(b)},Main,,0,0,0,,"
                              rf"{{\an7\pos({px},{py})\bord0\shad0\q2{style}}}" + value + "\n")
            add(0, x, y-h, rf"\1c&H{bg}&\p1", shape)
            for j, line in enumerate(lines):
                add(1, x+(w-int(widths[j]))//2, y-h+16+j*(size+12), rf"\1c&H{fg}&\fs{size}", line)
            return y-h
        top = box(c["text"].split("\n"), 1650, 48)
        if c.get("metrics"):
            if c.get("verified") is not True or not all(c.get(k) for k in ("source","evidence","observed")):
                raise ValueError("unverified metrics")
            if not isinstance(c["metrics"], list):
                raise ValueError("metrics must be an array")
            box(c["metrics"], top-18, 40, True)
    return "".join(events)


def main(plan,out):
    plan,out=Path(plan).resolve(),Path(out).resolve()
    if out.exists():
        raise FileExistsError(out)
    data=json.loads(plan.read_text(encoding="utf-8-sig"))
    with tempfile.TemporaryDirectory(dir=out.parent) as folder:
        tmp=Path(folder)
        total=0
        files=[]
        original=data.get("original_audio") is True
        if original and data.get("audio"):
            raise ValueError("choose one audio mode")
        for i,s in enumerate(data["shots"]):
            if s.get("slate"):
                inputs=["-f","lavfi","-i","color=black:s=1080x1920:r=30"]
                if original:
                    inputs+=["-f","lavfi","-i","anullsrc=r=48000:cl=stereo"]
                d=s["duration"]
            else:
                path=plan.parent/s["file"]
                inputs=["-ss",str(s["start"]),"-i",path]
                start,d=s["start"],s["duration"]
                if not (0<=start and d>=1/30 and start+d<=duration(path)+.001):
                    raise ValueError("clip bounds")
            frames=round((total+d)*30)-round(total*30)
            total+=d
            streams=["-map","0:v:0"]
            if original:
                streams+=["-map","1:a:0" if s.get("slate") else "0:a:0","-af","apad","-ar","48000","-ac","2","-c:a","pcm_s16le"]
            else:
                streams+=["-an"]
            run(*inputs,*streams,"-t",str(frames/30),"-vf","fps=30,scale=1080:1920:force_original_aspect_ratio=decrease:force_divisible_by=2,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1","-c:v","libx264","-preset","veryfast","-pix_fmt","yuv420p",tmp/f"{i}.mkv")
            files.append(f"file '{i}.mkv'")
        (tmp/"list.txt").write_text("\n".join(files))
        ass=subtitles(data["captions"],total)
        if data.get("cards"):
            ass+=card_events(data["cards"],total)
        (tmp/"text.ass").write_text(ass,encoding="utf-8")
        sound=["-c:a","aac"] if original else ["-an"]
        if data.get("audio"):
            mix=plan.parent/data["audio"]
            if duration(mix)>total+.02:
                raise ValueError("audio exceeds timeline")
            sound=["-i",mix,"-map","0:v","-map","1:a:0","-c:a","aac"]
        run("-f","concat","-i","list.txt",*sound,"-vf","ass=text.ass","-c:v","libx264","-preset","veryfast","-movflags","+faststart","test.mp4",cwd=tmp)
        video=tmp/"test.mp4"
        run("-i",video,"-f","null","-")
        if not math.isclose(duration(video),total,abs_tol=.06):
            raise ValueError("duration mismatch")
        video.rename(out)

if __name__=="__main__":
    main(*sys.argv[1:])
