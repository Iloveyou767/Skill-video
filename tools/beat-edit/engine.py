import subprocess, glob, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
U='/root/.claude/uploads/b492ba1c-334f-575d-a934-4bb5bd6c0277'
W,H,FPS=1080,1920,30
DUR=17.2
BEATS=[0.07,0.46,0.88,1.30,1.74,2.18,2.62,3.07,3.48,3.90,4.32,4.74,5.15,5.60,6.01,6.43,6.87,7.29,7.73,8.15,8.59,
 9.01,9.43,9.87,10.29,10.73,11.17,11.59,12.03,12.45,12.86,13.31,13.72,14.14,14.58,15.02,15.44,15.86,16.25,16.63]
BARS=[0.07,1.74,3.48,5.15,6.87,8.59,10.29,12.03,13.72,15.44]   # downbeats (3.48 = drop)
HALF=sorted(BEATS+[(a+b)/2 for a,b in zip(BEATS,BEATS[1:])])
FONT='/usr/share/fonts/opentype/inter/Inter-Black.otf'
FONTI='/usr/share/fonts/opentype/inter/Inter-BlackItalic.otf'
def src(n): return glob.glob(f'{U}/*IMG_{n}.mov')[0]
def since(t, marks):
    p=[m for m in marks if m<=t+1e-6]; return t-p[-1] if p else 99
def pulse(t, marks, decay=0.12): return math.exp(-since(t,marks)/decay)

def read(clip, t0, n, speed=1.0, crop=None, zoom=1.0, cx=.5, cy=.45):
    """Return n frames (H,W,3 uint8) from clip starting at t0. zoom>1 -> punch-in centred on (cx,cy)."""
    vf=[]
    if speed!=1.0: vf.append(f'setpts={1/speed}*PTS')
    vf.append('fps=30')
    if zoom>1:
        w=round(W/zoom/2)*2; h=round(H/zoom/2)*2
        x=min(max(cx*W-w/2,0),W-w); y=min(max(cy*H-0.38*h,0),H-h)
        vf.append(f'crop={w}:{h}:{x:.0f}:{y:.0f},scale={W}:{H}:flags=bicubic')
    vf.append('format=rgb24')
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-i',src(clip),'-an','-vf',','.join(vf),
        '-frames:v',str(n),'-f','rawvideo','-'],capture_output=True,check=True)
    a=np.frombuffer(p.stdout,np.uint8).reshape(-1,H,W,3)
    if len(a)<n: a=np.concatenate([a,np.repeat(a[-1:],n-len(a),0)])
    return a

# ---------- effects ----------
def zoom(a, s, cx=.5, cy=.45):
    if s<=1.001: return a
    w=int(W/s); h=int(H/s); x=int(min(max(cx*W-w/2,0),W-w)); y=int(min(max(cy*H-h/2,0),H-h))
    return np.asarray(Image.fromarray(a[y:y+h,x:x+w]).resize((W,H),Image.BILINEAR))
def shift(a, dx, dy):
    return np.roll(np.roll(a,int(dy),0),int(dx),1)
def flash(a, k, col=(255,255,255)):
    if k<0.01: return a
    return (a*(1-k)+np.array(col)*k).astype(np.uint8)
def rgb_split(a, d):
    d=int(d)
    if d<1: return a
    o=a.copy(); o[...,0]=np.roll(a[...,0],d,1); o[...,2]=np.roll(a[...,2],-d,1); return o
def hblur(a, k):
    k=int(k)
    if k<2: return a
    c=np.cumsum(np.pad(a.astype(np.int32),((0,0),(k,k),(0,0)),mode='edge'),1)
    return ((c[:,2*k:2*k+W]-c[:,0:W])//(2*k)).astype(np.uint8)
def gray(a, k=1.0):
    g=(a@np.array([.299,.587,.114]))[...,None]; return (a*(1-k)+g*k).clip(0,255).astype(np.uint8)
def grade(a):  # bright, warm, soft contrast
    f=a.astype(np.float32); f=(f-128)*0.95+128+8; f[...,0]*=1.03; f[...,2]*=0.97
    return f.clip(0,255).astype(np.uint8)
def vignette_mask():
    y,x=np.ogrid[:H,:W]; d=np.sqrt(((x-W/2)/(W/2))**2+((y-H/2)/(H/2))**2)
    return (1-0.35*np.clip(d-0.5,0,1))[...,None].astype(np.float32)
VIG=vignette_mask()
def vignette(a): return (a*VIG).astype(np.uint8)

# ---------- text / stickers (CLAUDE.md style) ----------
_fc={}
def font(sz, italic=False):
    k=(sz,italic)
    if k not in _fc: _fc[k]=ImageFont.truetype(FONTI if italic else FONT, sz)
    return _fc[k]
def text_layer(txt, sz, fill, stroke, sw, glow=None, italic=False, shadow=True):
    f=font(sz,italic); b=f.getbbox(txt,stroke_width=sw); w,h=b[2]-b[0]+60,b[3]-b[1]+60
    L=Image.new('RGBA',(w,h)); d=ImageDraw.Draw(L); o=(30-b[0],30-b[1])
    if glow:
        G=Image.new('RGBA',(w,h)); ImageDraw.Draw(G).text(o,txt,font=f,fill=glow,stroke_width=sw+10,stroke_fill=glow)
        L=Image.alpha_composite(L,G.filter(ImageFilter.GaussianBlur(14))); d=ImageDraw.Draw(L)
    if shadow: d.text((o[0]+8,o[1]+10),txt,font=f,fill=(0,0,0,170),stroke_width=sw,stroke_fill=(0,0,0,170))
    d.text(o,txt,font=f,fill=fill,stroke_width=sw,stroke_fill=stroke)
    return L
YELLOW=dict(fill=(255,212,0),stroke=(0,0,0),sw=12)
GLOW=dict(fill=(255,255,255),stroke=(40,120,255),sw=5,glow=(80,200,255,255))
PINK=dict(fill=(255,70,140),stroke=(255,212,0),sw=10)
WHITE=dict(fill=(255,255,255),stroke=(0,0,0),sw=10)
def popscale(age, dur=0.18):
    if age<0: return 0
    if age>dur: return 1.0
    x=age/dur; return 1.25*math.sin(x*math.pi/2) if x<0.7 else 1.25-0.25*(x-0.7)/0.3
def paste(img, L, cx, cy, s=1.0, rot=0):
    if s<=0.02: return img
    if s!=1: L=L.resize((max(1,int(L.width*s)),max(1,int(L.height*s))),Image.BICUBIC)
    if rot: L=L.rotate(rot,Image.BICUBIC,expand=True)
    img.alpha_composite(L,(int(cx-L.width/2),int(cy-L.height/2))); return img
def sparkle(img, cx, cy, r, col=(255,236,150,255)):
    d=ImageDraw.Draw(img); k=r*0.22
    d.polygon([(cx,cy-r),(cx+k,cy-k),(cx+r,cy),(cx+k,cy+k),(cx,cy+r),(cx-k,cy+k),(cx-r,cy),(cx-k,cy-k)],fill=col)
    return img

# ---------- render ----------
class Writer:
    def __init__(s, path):
        s.path=path; s.tmp=path+'.v.mp4'
        s.p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-',
            '-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p',s.tmp],stdin=subprocess.PIPE)
        s.n=0
    def put(s, a): s.p.stdin.write(np.ascontiguousarray(a,dtype=np.uint8).tobytes()); s.n+=1
    def close(s, music):
        s.p.stdin.close(); s.p.wait()
        subprocess.run(['ffmpeg','-v','error','-y','-i',s.tmp,'-i',music,'-map','0:v','-map','1:a','-c:v','copy',
            '-af','afade=t=out:st=16.7:d=0.5','-c:a','aac','-b:a','192k','-t',str(DUR),'-movflags','+faststart',s.path],check=True)
fr=lambda t: round(t*FPS)
def render(segs, fx, out, music):
    """segs: list of dict(a,b,clip,t,zoom,cx,cy,speed). fx(frame_np, t, seg, i_in_seg) -> frame_np"""
    w=Writer(out)
    for sg in segs:
        n=fr(sg['b'])-fr(sg['a'])
        fs=read(sg['clip'],sg['t'],n,sg.get('speed',1.0),zoom=sg.get('zoom',1.0),cx=sg.get('cx',.5),cy=sg.get('cy',.45))
        for i in range(n):
            t=(fr(sg['a'])+i)/FPS
            w.put(fx(fs[i],t,sg,i))
    w.close(music)
