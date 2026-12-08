"""Sample a local video for contact sheets and near-static intervals; not aesthetic approval.
Requires Python 3.10+, Pillow and ffmpeg/ffprobe executables. Never overwrites input.
"""
import argparse
import json
import subprocess
from pathlib import Path
from PIL import Image, ImageChops, ImageStat, ImageDraw

def audit(video, out, ffmpeg='ffmpeg', ffprobe='ffprobe', hz=5.0, threshold=.001, hold=2.0):
    video, out = Path(video).resolve(), Path(out).resolve()
    if not video.is_file():
        raise ValueError('Input video must exist')
    if hz <= 0 or hz > 30 or threshold < 0 or hold <= 0:
        raise ValueError('Require 0 < hz <= 30, threshold >= 0 and hold > 0')
    if out.exists() and any(out.iterdir()):
        raise ValueError('Choose a new or empty output directory; existing reviews are preserved')
    probe = subprocess.run([ffprobe,'-v','error','-show_streams','-show_format','-of','json',str(video)],capture_output=True,text=True,check=True)
    info = json.loads(probe.stdout)
    streams = info.get('streams',[])
    visual = next((s for s in streams if s['codec_type']=='video'),None)
    if not visual:
        raise ValueError('No video stream')
    subprocess.run([ffmpeg,'-v','error','-xerror','-i',str(video),'-f','null','-'],check=True)
    out.mkdir(parents=True,exist_ok=True)
    subprocess.run([ffmpeg,'-v','error','-i',str(video),'-vf',f'fps={hz},scale=480:-1','-q:v','3',str(out/'sample-%05d.jpg')],check=True)
    files = sorted(out.glob('sample-*.jpg'))
    runs=[]; start=None; previous=None; static_count=0
    for i,path in enumerate(files):
        with Image.open(path) as source:
            current=source.convert('L').resize((240,135))
        if previous is not None:
            delta=ImageStat.Stat(ImageChops.difference(current,previous)).mean[0]/255
            if delta <= threshold:
                static_count+=1
                if start is None: start=(i-1)/hz
            elif start is not None:
                if (i-1)/hz-start >= hold: runs.append([round(start,2),round((i-1)/hz,2)])
                start=None
        previous=current
    if start is not None and (len(files)-1)/hz-start >= hold:
        runs.append([round(start,2),round((len(files)-1)/hz,2)])
    # Sheets include all sampled frames, capped to 24 frames per page.
    for page in range((len(files)+23)//24):
        batch=files[page*24:(page+1)*24]
        sheet=Image.new('RGB',(1440,((len(batch)+2)//3)*300),'#e4e4e4');draw=ImageDraw.Draw(sheet)
        for k,path in enumerate(batch):
            with Image.open(path) as source:
                im=source.copy(); im.thumbnail((480,270))
            x,y=k%3*480,k//3*300;sheet.paste(im,(x,y));draw.text((x+8,y+276),f'{(page*24+k)/hz:.2f}s',fill='black')
        sheet.save(out/f'sheet-{page:02d}.jpg',quality=90)
    report={'duration_seconds':float(info['format']['duration']),'resolution':[visual['width'],visual['height']], 'frame_rate':visual['r_frame_rate'],'has_audio':any(s['codec_type']=='audio' for s in streams),'full_decode':True,'sample_hz':hz,'difference_threshold':threshold,'near_static_fraction':round(static_count/max(1,len(files)-1),3),'near_static_intervals':runs,'normal_speed_review':False,'listening_review':False,'interpretation':'Near-static sampling is a diagnostic only. Compression, cursor motion, fades and camera drift affect scores. Check each hold against its information purpose; never add motion just to lower the score.'}
    (out/'audit.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    return report

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('video');parser.add_argument('--out',required=True)
    parser.add_argument('--ffmpeg',default='ffmpeg');parser.add_argument('--ffprobe',default='ffprobe')
    parser.add_argument('--hz',type=float,default=5);parser.add_argument('--threshold',type=float,default=.001);parser.add_argument('--hold',type=float,default=2)
    args=parser.parse_args()
    print(json.dumps(audit(args.video,args.out,args.ffmpeg,args.ffprobe,args.hz,args.threshold,args.hold),indent=2))
