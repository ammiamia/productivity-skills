"""Assemble cleared clips, timed Chinese captions and an optional audio mix."""
from pathlib import Path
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

def main(plan,out):
    plan,out=Path(plan).resolve(),Path(out).resolve()
    if out.exists():
        raise FileExistsError(out)
    data=json.loads(plan.read_text(encoding="utf-8-sig"))
    with tempfile.TemporaryDirectory(dir=out.parent) as folder:
        tmp=Path(folder)
        total=0
        files=[]
        for i,s in enumerate(data["shots"]):
            path=plan.parent/s["file"]
            start,d=s["start"],s["duration"]
            if not (0<=start and d>=1/30 and start+d<=duration(path)+.001):
                raise ValueError("clip bounds")
            frames=round((total+d)*30)-round(total*30)
            total+=d
            run("-ss",str(start),"-i",path,"-vf","fps=30,scale=1080:1920:force_original_aspect_ratio=decrease:force_divisible_by=2,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1","-frames:v",str(frames),"-an","-c:v","libx264","-preset","veryfast","-pix_fmt","yuv420p",tmp/f"{i}.mp4")
            files.append(f"file '{i}.mp4'")
        (tmp/"list.txt").write_text("\n".join(files))
        (tmp/"text.ass").write_text(subtitles(data["captions"],total),encoding="utf-8")
        sound=["-an"]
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
