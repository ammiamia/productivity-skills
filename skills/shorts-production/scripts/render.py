"""Render an explicit shot manifest. Requires ffmpeg/ffprobe on PATH."""
import argparse,json,subprocess,tempfile,math
from pathlib import Path
from normalize_ass import process

def run(args,cwd=None):
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y',*args],check=True,cwd=cwd)

def probe(path,kind):
    data=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(path)]))
    if not any(s['codec_type']==kind for s in data['streams']):raise ValueError(f'No {kind} stream: {path}')
    return float(data['format']['duration'])

def render(manifest,dry=False):
    base=manifest.resolve().parent;cfg=json.loads(manifest.read_text(encoding='utf-8-sig'))
    output=(base/cfg['output']).resolve()
    if output.exists():raise FileExistsError(f'Choose a new output: {output}')
    shots=cfg['shots']
    if not shots:raise ValueError('No shots')
    timeline=[];offset=0
    for s in shots:
        speed=float(s.get('speed',1));duration=round(float(s['duration'])*30)/30
        if not .5<=speed<=2 or duration<=0:raise ValueError('speed must be .5..2; duration positive')
        v=(base/s['video']).resolve();vs=float(s.get('video_start',0));vd=probe(v,'video')
        if vs<0 or vs+duration*speed>vd+.08:raise ValueError(f'Video too short: {v}')
        a=(base/s['audio']).resolve() if s.get('audio') else None;ast=float(s.get('audio_start',0))
        if a and (ast<0 or ast+duration*speed>probe(a,'audio')+.08):raise ValueError(f'Audio too short: {a}')
        timeline.append({'video':str(v),'audio':str(a) if a else None,'video_start':vs,'audio_start':ast,'duration':duration,'speed':speed,'timeline_start':offset})
        offset+=duration
    captions=(base/cfg['captions']).resolve() if cfg.get('captions') else None
    if captions:process(captions,check=True)
    print(json.dumps({'duration':offset,'shots':len(shots),'output':str(output)},indent=2),flush=True)
    if dry:return
    output.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='shorts-render-',dir=output.parent) as tmp:
        tmp=Path(tmp)
        for i,s in enumerate(timeline):
            cmd=['-ss',str(s['video_start']),'-i',s['video']]
            if s['audio']:cmd+=['-ss',str(s['audio_start']),'-i',s['audio']]
            else:cmd+=['-f','lavfi','-i','anullsrc=r=48000:cl=stereo']
            vf=f"setpts=(PTS-STARTPTS)/{s['speed']},scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,setsar=1,fps=30"
            cmd+=['-t',str(s['duration']),'-map','0:v:0','-map','1:a:0','-vf',vf,'-af',f"atempo={s['speed']},asetpts=PTS-STARTPTS,apad",'-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-ac','2','-b:a','192k',str(tmp/f'part{i}.mp4')]
            run(cmd)
        (tmp/'concat.txt').write_text('\n'.join(f"file 'part{i}.mp4'" for i in range(len(shots))),encoding='utf8')
        cmd=['-f','concat','-safe','0','-i','concat.txt']
        if captions:
            (tmp/'captions.ass').write_text(captions.read_text(encoding='utf-8-sig'),encoding='utf8')
            cmd+=['-vf','ass=captions.ass']
        cmd+=['-af','loudnorm=I=-16:TP=-1.5:LRA=9','-c:v','libx264','-preset','fast','-crf','18','-c:a','aac','-b:a','192k','-movflags','+faststart',str(output)]
        run(cmd,cwd=tmp)
    output.with_suffix('.timeline.json').write_text(json.dumps(timeline,indent=2),encoding='utf8')
    run(['-i',str(output),'-f','null','-'])

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('manifest',type=Path);p.add_argument('--dry-run',action='store_true');a=p.parse_args();render(a.manifest,a.dry_run)
