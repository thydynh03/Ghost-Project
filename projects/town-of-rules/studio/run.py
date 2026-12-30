"""Render a shot list locally. Folders with different settings never share frames."""
import argparse,os,hashlib,subprocess as sp,shutil,random,wave,math,struct
from plan import *

def stamp(n):
    m,ms=divmod(round(n*1000),60000)
    return f'{m//60:02}:{m%60:02}:{ms//1000:02},{ms%1000:03}'

def effects(path,items,fps):
    rng=random.Random(17)
    with wave.open(str(path),'wb') as w:
        w.setparams((1,2,48000,0,'NONE','not compressed'))
        for start,count,row in items:
            kind=row['fx']
            n=round((start+count-1)*48000/fps)-round((start-1)*48000/fps)
            buf=bytearray(n*2)
            for i in range(min(n,48000)):
                t=i/48000
                y=0.
                if kind=='pop':
                    y=math.sin(6.283*(560*t-650*t*t))*math.exp(-21*t)
                if kind=='paper':
                    y=rng.uniform(-1,1)*max(0,1-t*1.5)*abs(math.sin(20*t))**6
                if kind=='scan':
                    y=math.sin(6.283*(390*t-140*t*t))*math.sin(math.pi*t)**2
                struct.pack_into('<h',buf,2*i,int(5500*y))
            w.writeframes(buf)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('plan',type=Path,nargs='?',default=HERE/'demo.json')
    ap.add_argument('--out',type=Path,default=HERE.parent/'.work')
    ap.add_argument('--final',action='store_true')
    ap.add_argument('--vertical',action='store_true')
    ap.add_argument('--check',action='store_true')
    ap.add_argument('--audio',type=Path,help='premixed master, replaces generated effects')
    ap.add_argument('--list',action='store_true')
    a=ap.parse_args()
    if a.list:
        print(json.dumps(choices,ensure_ascii=False,indent=2))
        for x in faces:print(x['id'],x['title'],x['trigger'])
        return
    fps=60 if a.final else 12
    rows=read(a.plan)
    items=list(timeline(rows,fps))
    frames=sum(n for _,n,_ in items)
    width,height=(1920,1080) if a.final else (640,360)
    if a.vertical:width,height=height,width
    settings=dict(rows=rows,fps=fps,width=width,height=height)
    body=json.dumps(settings,ensure_ascii=False,indent=2)
    source=[Path(__file__),HERE/'scene.py',Path(__import__('plan').__file__)]
    source.extend(Path(sys.modules[k].__file__) for k in ('actions','motion_v2','camera_presets'))
    tag=hashlib.sha256(body.encode()+b''.join(p.read_bytes() for p in source)).hexdigest()[:12]
    out=a.out.resolve()/tag
    print(out,frames,'frames',frames/fps,'s',flush=True)
    if a.check:return
    if a.audio and not a.audio.is_file():ap.error('Không tìm thấy master')
    blender=os.environ.get('BLENDER') or shutil.which('blender')
    if not blender or not all(shutil.which(k) for k in ['ffmpeg','ffprobe']):
        ap.error('Cần Blender (PATH hoặc BLENDER), ffmpeg và ffprobe trong PATH')
    out.mkdir(exist_ok=True,parents=True)
    (out/'plan.json').write_text(body,encoding='utf8')
    def intact(i):
        p=out/f'{i:06d}.png'
        if not p.exists() or p.stat().st_size<40:return False
        with p.open('rb') as fp:
            fp.seek(-8,2)
            return fp.read()==b'IEND\xaeB\x60\x82'
    first=next((i for i in range(1,frames+1) if not intact(i)),None)
    if first:
        sp.run([blender,'-b','--factory-startup','--python-exit-code','1','-P',HERE/'scene.py','--',out,str(first)],check=True)
    if not all(intact(i) for i in range(1,frames+1)):raise RuntimeError('Thiếu PNG')
    subs=[(stamp((s-1)/fps),stamp((s+n-1)/fps),r['line']) for s,n,r in items if r['line']]
    (out/'film.vi.srt').write_text(''.join(f'{i}\n{x} --> {y}\n{v}\n\n' for i,(x,y,v) in enumerate(subs,1)),encoding='utf-8-sig')
    effects(out/'fx.wav',items,fps)
    audio=a.audio or out/'fx.wav'
    dur=frames/fps
    if a.audio:
        length=float(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',audio]))
        if abs(length-dur)>.05:ap.error(f'Master dài {length}s, cần {dur}s')
    temp=out/'render.mp4'
    sp.run(['ffmpeg','-y','-v','error','-framerate',str(fps),'-start_number','1','-i',out/'%06d.png','-i',audio,'-map','0:v','-map','1:a','-t',str(dur),'-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-movflags','+faststart',temp],check=True)
    sp.run([sys.executable,SKILLS/'dtm-release/scripts/check_release.py',temp,'--width',str(width),'--height',str(height),'--fps',str(fps),'--seconds',str(dur),'--decode'],check=True)
    temp.replace(out/'film.mp4')
    print(out/'film.mp4')
if __name__=='__main__':main()
