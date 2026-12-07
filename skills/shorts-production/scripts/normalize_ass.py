"""Normalize exclusive Cap events; leave other ASS layers intact."""
import argparse, math
from pathlib import Path

def seconds(value):
    h,m,s=value.split(':'); return int(h)*3600+int(m)*60+float(s)

def stamp(value):
    cs=round(value*100)
    return f'{cs//360000}:{cs//6000%60:02}:{cs//100%60:02}.{cs%100:02}'

def process(source, target=None, check=False):
    lines=Path(source).read_text(encoding='utf-8-sig').splitlines()
    events=[]
    for i,line in enumerate(lines):
        if line.startswith('Dialogue:'):
            fields=line.split(',',9)
            if len(fields)!=10: raise ValueError('Invalid ASS event')
            if fields[3]=='Cap':
                a,b=map(seconds,fields[1:3])
                if b<=a: raise ValueError('Nonpositive Cap duration')
                events.append([a,b,i,fields])
    events.sort(key=lambda e:(e[0],e[2]))
    overlaps=sum(x[1]>y[0]+.0001 for x,y in zip(events,events[1:]))
    if check:
        if overlaps: raise ValueError(f'{overlaps} overlapping caption boundaries')
        return {'events':len(events),'overlaps':0}
    for n,(a,b,i,f) in enumerate(events):
        if n+1<len(events): b=min(b,events[n+1][0])
        f[2]=stamp(b)
        lines[i]=','.join(f) if b>a else ''
    Path(target).write_text('\n'.join(lines)+'\n',encoding='utf8')
    result=process(target,check=True)
    result['fixed']=overlaps
    return result

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('input');ap.add_argument('output',nargs='?');ap.add_argument('--check',action='store_true');args=ap.parse_args()
    if not args.check and not args.output:ap.error('output is required unless --check')
    if args.output and Path(args.input).resolve()==Path(args.output).resolve():ap.error('Use a separate output path')
    print(process(args.input,args.output,args.check))
