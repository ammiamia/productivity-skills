"""Local synthetic media smoke test; needs Pillow, FFmpeg and ffprobe. No network."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]

def run(args, success=True):
    result = subprocess.run([str(a) for a in args], capture_output=True, text=True, encoding='utf-8', errors='replace')
    if (result.returncode == 0) != success:
        raise AssertionError(result.stdout + result.stderr)
    return result

with tempfile.TemporaryDirectory(prefix='skills-smoke-') as temp:
    work = Path(temp)
    video = work / 'source.mp4'
    run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-f', 'lavfi', '-i', 'color=c=blue:s=360x640:r=30:d=3', '-f', 'lavfi', '-i', 'sine=frequency=440:duration=3', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-shortest', video])
    collage = ROOT/'skills/native-subtitle-quote-image/scripts/native_subtitle_stitch.py'
    manifest = work/'native.json'
    manifest.write_text(json.dumps({'images':[{'title':'Synthetic', 'times':[0.2,0.6,1,1.4,1.8]}]}), encoding='utf-8')
    native = [sys.executable,collage,'render',video,'--manifest',manifest,'--out-dir',work/'native','--width','360']
    run(native)
    run(native, success=False)
    script = work/'lines.json'
    script.write_text(json.dumps({'lines':[{'t':0.2,'text':'Synthetic first line'},{'t':1,'text':'Synthetic second line'}]}),encoding='utf-8')
    drawn = [sys.executable,collage,'render-script',video,'--script',script,'--out',work/'script.jpg','--width','360']
    run(drawn)
    assert Image.open(work/'script.jpg').size == (360,480)
    run(drawn, success=False)
    script.write_text(json.dumps({'lines':[{'t':1,'text':'One'},{'t':0.5,'text':'Two'}]}),encoding='utf-8')
    run([sys.executable,collage,'render-script',video,'--script',script,'--out',work/'invalid.jpg'],success=False)
    ass = work/'input.ass'
    ass.write_text('[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\nDialogue: 0,0:00:00.00,0:00:01.00,Cap,,0,0,0,,One\nDialogue: 0,0:00:00.50,0:00:01.50,Cap,,0,0,0,,Two\nDialogue: 0,0:00:00.00,0:00:02.00,Label,,0,0,0,,Keep\n',encoding='utf-8')
    normalize=ROOT/'skills/shorts-production/scripts/normalize_ass.py'
    run([sys.executable,normalize,ass,'--check'],success=False)
    corrected=work/'fixed.ass'
    run([sys.executable,normalize,ass,corrected])
    run([sys.executable,normalize,corrected,'--check'])
    assert '0:00:02.00,Label' in corrected.read_text()
    shot=work/'shots.json'
    shot.write_text(json.dumps({'output':'result.mp4','shots':[{'video':'source.mp4','audio':'source.mp4','duration':0.5},{'video':'source.mp4','duration':0.5}]}),encoding='utf-8')
    render=ROOT/'skills/shorts-production/scripts/render.py'
    run([sys.executable,render,shot,'--dry-run'])
    run([sys.executable,render,shot])
    data=json.loads(run(['ffprobe','-v','error','-show_streams','-of','json',work/'result.mp4']).stdout)
    v=next(s for s in data['streams'] if s['codec_type']=='video')
    assert (v['width'],v['height'])==(720,1280)
    assert any(s['codec_type']=='audio' for s in data['streams'])
    run([sys.executable,render,shot],success=False)
print('Passed synthetic collage modes, timestamp rejection, overwrite guards, ASS correction and Shorts render/decode. Editorial/visual/audio quality is not assessed.')
