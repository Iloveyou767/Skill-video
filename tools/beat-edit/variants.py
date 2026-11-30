import sys, math, random
sys.path.insert(0, sys.argv[1]+'/scripts')
from engine import *
S=sys.argv[1]; MUSIC=S+'/trend.wav'; OUT=S+'/out'
import os; os.makedirs(OUT,exist_ok=True)
CX={2171:.45,2173:.55,2174:.5,2175:.5,2176:.5,2177:.45}
CU={(2175,1):(.55,.45),(2177,3):(.52,.50),(2173,6):(.48,.45),(2176,2):(.52,.54),(2171,2):(.45,.45),
 (2177,8.5):(.41,.50),(2175,10):(.45,.42),(2176,5):(.48,.50),(2171,7):(.40,.42),(2174,7):(.45,.50),
 (2177,6):(.41,.50),(2173,0.5):(.62,.50)}
def W_(a,b,c,t,**k): return dict(a=a,b=b,clip=c,t=t,cx=CX[c],cy=.45,**k)
def burst(a,b,shots):
    st=(b-a)/len(shots); out=[]
    for i,(c,t) in enumerate(shots):
        cx,cy=CU[(c,t)]; out.append(dict(a=a+i*st,b=a+(i+1)*st,clip=c,t=t,zoom=1.6,cx=cx,cy=cy,burst=True))
    return out
B1=[(2175,1),(2177,3),(2173,6),(2176,2),(2171,2),(2177,8.5),(2175,10),(2176,5)]
B2=[(2171,7),(2174,7),(2177,6),(2173,0.5)]
DROP=3.48
in_burst=lambda t:(3.48<=t<5.15) or (10.29<=t<11.17)
def whip(a,t,marks=(5.15,8.59),win=0.11):
    for m in marks:
        d=abs(t-m)
        if d<win:
            k=1-d/win; a=hblur(a,8+70*k); a=shift(a,(1 if t<m else -1)*160*k,0)
    return a

# ================= V1: BEAT PUNCH =================
def v1():
    segs=[W_(0,1.74,2171,6.0),W_(1.74,2.62,2173,0.3),W_(2.62,3.48,2174,3.5)]+burst(3.48,5.15,B1)+\
         [W_(5.15,6.87,2174,6.0),W_(6.87,8.59,2175,3.0,speed=0.6),W_(8.59,10.29,2176,0.5)]+burst(10.29,11.17,B2)+\
         [W_(11.17,12.86,2175,8.5),W_(12.86,14.58,2176,4.0),W_(14.58,17.2,2177,6.9)]
    rnd=random.Random(1)
    def fx(a,t,sg,i):
        drop=t>=DROP
        base=1+0.03*(t-sg['a'])          # slow push
        zp=pulse(t,BEATS,0.10)*(0.08 if drop else 0.035)
        if sg.get('burst'): zp+=0.10*pulse(t,HALF,0.07)
        a=zoom(a,base+zp,sg['cx'],sg['cy'] if not sg.get('burst') else .45)
        if drop:
            kb=pulse(t,BARS,0.09)
            if kb>0.05: a=shift(a,rnd.uniform(-1,1)*30*kb,rnd.uniform(-1,1)*30*kb)
            a=rgb_split(a,22*kb+(10*pulse(t,HALF,0.06) if sg.get('burst') else 0))
            a=flash(a,0.65*kb + (0.25*pulse(t,HALF,0.05) if sg.get('burst') else 0))
        a=whip(a,t)
        a=vignette(grade(a))
        if t>16.9: a=(a*max(0,(17.2-t)/0.3)).astype(np.uint8)
        return a
    render(segs,fx,OUT+'/1_beat_punch.mp4',MUSIC)

# ================= V2: BEFORE/AFTER + TEXT (CLAUDE.md meme-text style) =================
def v2():
    segs=[W_(0,2.18,2171,0.5),W_(2.18,3.48,2171,5.3)]+burst(3.48,5.15,B1)+\
         [W_(5.15,6.87,2173,0.3),W_(6.87,8.59,2174,5.0),W_(8.59,10.29,2177,0.3)]+burst(10.29,11.17,B2)+\
         [W_(11.17,13.72,2175,8.5),W_(13.72,17.2,2177,6.9)]
    T=[ # (start, end, text, style, x, y, size, rot)
      (0.07,1.74,'VÀO TIỆM',WHITE,540,330,130,0),(0.46,1.74,'NHỜ THỢ',WHITE,540,480,130,0),
      (0.88,1.74,'LÊN FORM',YELLOW,540,650,150,-4),
      (2.18,2.62,'3',YELLOW,540,820,420,0),(2.62,3.07,'2',YELLOW,540,820,420,0),(3.07,3.48,'1',YELLOW,540,820,420,0),
      (3.48,5.15,'SAU',YELLOW,540,300,230,-6),
      (5.15,6.87,'[ form bồng xù ]',GLOW,540,330,92,0),
      (6.87,8.59,'[ gáy fade gọn ]',GLOW,540,330,92,0),
      (8.59,10.29,'đẹp trai bất ngờ',PINK,540,300,96,-3),(9.01,10.29,'chưa ???',PINK,540,430,110,-3),
      (11.17,13.72,'Nói chung là...',YELLOW,540,330,110,0),
      (13.72,17.2,'ƯNG CÁI BỤNG!',YELLOW,540,340,100,-4),
    ]
    layers=[(s,e,text_layer(tx,sz,**st),x,y,r) for s,e,tx,st,x,y,sz,r in T]
    rnd=random.Random(2)
    stars=[(rnd.randint(80,1000),rnd.randint(150,1750),rnd.randint(25,55),rnd.random()*6) for _ in range(10)]
    def fx(a,t,sg,i):
        drop=t>=DROP
        if not drop:
            ramp=max(0,(t-2.18)/1.3)
            a=zoom(a,1+0.04*(t-sg['a'])+0.25*ramp**2,sg['cx'],sg['cy'])
            a=gray(a,0.75); a=flash(a,0.3*pulse(t,BEATS,0.08))
        else:
            zp=0.07*pulse(t,BEATS,0.1)+(0.08*pulse(t,HALF,0.07) if sg.get('burst') else 0)
            a=zoom(a,1+0.03*(t-sg['a'])+zp,sg['cx'],sg['cy'] if not sg.get('burst') else .45)
            kb=pulse(t,BARS,0.1); a=flash(a,(0.9 if abs(t-DROP)<0.2 else 0.5)*kb); a=rgb_split(a,14*kb)
        a=whip(a,t); a=grade(a)
        img=Image.fromarray(a).convert('RGBA')
        for s,e,L,x,y,r in layers:
            if s<=t<e:
                sc=popscale(t-s)*(1+0.06*pulse(t,BEATS,0.1))
                paste(img,L,x,y,sc,r)
        if drop:  # twinkling sparkles
            for k,(x,y,r,ph) in enumerate(stars):
                s=0.5+0.5*math.sin(t*9+ph)
                if s>0.25: sparkle(img,x,y,r*s)
        a=np.asarray(img.convert('RGB'))
        if t>16.9: a=(a*max(0,(17.2-t)/0.3)).astype(np.uint8)
        return a
    render(segs,fx,OUT+'/2_before_after_text.mp4',MUSIC)

# ================= V3: PHOTO FLASH / POLAROID =================
def polaroid(a, w=760):
    h=int(w*H/W*0.82); im=Image.fromarray(a)
    # crop to polaroid aspect around face
    ch=int(W*h/w); y0=max(0,min(int(0.42*H-ch/2),H-ch))
    ph=im.crop((0,y0,W,y0+ch)).resize((w,h),Image.BICUBIC)
    P=Image.new('RGBA',(w+50,h+170),(250,250,246,255)); P.paste(ph,(25,25))
    sh=Image.new('RGBA',(P.width+60,P.height+60),(0,0,0,0)); ImageDraw.Draw(sh).rectangle((30,40,P.width+30,P.height+40),fill=(0,0,0,120))
    sh=sh.filter(ImageFilter.GaussianBlur(14)); sh.alpha_composite(P,(30,30)); return sh
def v3():
    intro_beats=[0.07,0.46,0.88,1.30,1.74,2.18,2.62,3.07]
    shots=[(2171,6.6),(2173,1.0),(2177,8.0),(2174,6.5),(2175,9.5),(2176,1.5),(2177,3.0),(2171,7.3)]
    rnd=random.Random(3)
    photos=[]
    for (c,tt),bt in zip(shots,intro_beats):
        fr0=read(c,tt,1)[0]; fr0=np.asarray(Image.fromarray(grade(fr0)))
        photos.append((bt,polaroid(fr0),rnd.uniform(-10,10),540+rnd.uniform(-90,90),900+rnd.uniform(-120,120)))
    segs=[W_(0,3.48,2173,0.0)]+burst(3.48,5.15,B1)+\
         [W_(5.15,6.87,2174,6.0),W_(6.87,8.59,2177,0.3),W_(8.59,10.29,2176,0.5)]+burst(10.29,11.17,B2)+\
         [W_(11.17,13.72,2175,8.5),W_(13.72,17.2,2177,6.9)]
    cap=text_layer('NEW HAIR',100,fill=(30,30,30),stroke=(250,250,246),sw=0,shadow=False)
    freeze={'f':None,'until':-1}
    endP={'p':None}
    def fx(a,t,sg,i):
        a=grade(a)
        if t<DROP:
            bg=Image.fromarray(a).filter(ImageFilter.GaussianBlur(25))
            bg=Image.fromarray((np.asarray(bg)*0.55).astype(np.uint8)).convert('RGBA')
            for bt,P,r,x,y in photos:
                if t>=bt:
                    age=t-bt; s=1.35-0.35*min(1,age/0.12)
                    paste(bg,P,x,y,s*0.95,r)
            a=np.asarray(bg.convert('RGB')); a=flash(a,0.8*pulse(t,intro_beats,0.06))
            return a
        # after drop: snap-freeze on each bar downbeat
        a=zoom(a,1+0.03*(t-sg['a'])+0.06*pulse(t,BEATS,0.1)+(0.08*pulse(t,HALF,0.06) if sg.get('burst') else 0),
               sg['cx'],sg['cy'] if not sg.get('burst') else .45)
        if sg.get('burst') and int((t-sg['a'])*1000)>=0 and (round(sg['a']*100)//1)%2: a=gray(a)
        bar=[b for b in BARS if b<=t+1e-6][-1]
        if t-bar<0.2 and bar<15.4:
            if freeze['until']!=bar: freeze['f']=a.copy(); freeze['until']=bar
            a=zoom(freeze['f'],1.04)
        clean=a
        a=flash(a,0.85*pulse(t,BARS,0.07)+(0.3*pulse(t,HALF,0.04) if sg.get('burst') else 0))
        a=whip(a,t)
        if t>=15.44:   # final polaroid
            a=clean
            if endP['p'] is None: endP['p']=polaroid(a,820); endP['p'].alpha_composite(cap,(int(endP['p'].width/2-cap.width/2),endP['p'].height-180))
            bg=Image.fromarray(a).filter(ImageFilter.GaussianBlur(25)); bg=Image.fromarray((np.asarray(bg)*0.5).astype(np.uint8)).convert('RGBA')
            age=t-15.44; s=1.4-0.4*min(1,age/0.15)
            paste(bg,endP['p'],540,900,s*(1+0.03*pulse(t,BEATS,0.1)),-4)
            a=np.asarray(bg.convert('RGB')); a=flash(a,0.9*pulse(t,[15.44],0.08))
        if t>16.9: a=(a*max(0,(17.2-t)/0.3)).astype(np.uint8)
        return vignette(a)
    render(segs,fx,OUT+'/3_photo_flash.mp4',MUSIC)

# ================= V4: SPLIT SCREEN / GRID =================
def panel(a, pw, ph, cx, cy, z=1.0):
    asp=pw/ph
    if W/H>asp: h=H/z; w=h*asp
    else: w=W/z; h=w/asp
    x=min(max(cx*W-w/2,0),W-w); y=min(max(cy*H-h/2,0),H-h)
    return np.asarray(Image.fromarray(a[int(y):int(y+h),int(x):int(x+w)]).resize((pw,ph),Image.BILINEAR))
def v4():
    from engine import read as rd
    cache={}
    def frame(c,t0,i,speed=1.0):
        return cache[(c,t0)][min(i,len(cache[(c,t0)])-1)]
    # layouts: list of (start,end, kind, sources)
    L=[(0,1.74,'full',[(2171,6.0)]),
       (1.74,2.62,'h2',[(2173,0.3),(2177,1.0)]),
       (2.62,3.07,'h3',[(2174,3.5),(2175,1.0),(2176,1.0)]),
       (3.07,3.48,'g4',[(2171,7.0),(2173,5.5),(2177,8.0),(2176,4.5)])]
    for i,(c,t0) in enumerate(B1):
        a=3.48+i*(5.15-3.48)/8; L.append((a,a+(5.15-3.48)/8,'mirror' if i%2 else 'cu',[(c,t0)]))
    L+=[(5.15,6.87,'h2',[(2174,6.0),(2177,4.0)]),(6.87,8.59,'full',[(2175,3.0)]),
        (8.59,10.29,'v3',[(2176,0.5),(2173,4.0),(2177,6.0)])]
    for i in range(4):
        a=10.29+i*0.22; L.append((a,a+0.22,'g4',[B2[(i+j)%4] for j in range(4)]))
    L+=[(11.17,13.72,'full',[(2175,8.5)]),(13.72,15.44,'h2',[(2173,6.0),(2176,4.0)]),(15.44,17.2,'full',[(2177,6.9)])]
    w=Writer(OUT+'/4_split_grid.mp4'); G=12
    for (a,b,kind,srcs) in L:
        n=fr(b)-fr(a); cache.clear()
        for c,t0 in srcs: cache[(c,t0)]=rd(c,t0,n)
        for i in range(n):
            t=(fr(a)+i)/FPS; age=t-a
            zp=1+0.07*pulse(t,BEATS,0.1)*(1 if t>=DROP else 0.5)+0.03*age
            def P(k,pw,ph,z=1.0):
                c,t0=srcs[k]; f=frame(c,t0,i); cx,cy=CU.get((c,t0),(CX[c],.45))
                return panel(f,pw,ph,cx,cy,z*zp)
            out=np.zeros((H,W,3),np.uint8)+20
            if kind=='full': out=zoom(frame(*srcs[0],i),zp,CX[srcs[0][0]],.45)
            elif kind=='cu':
                c,t0=srcs[0]; cx,cy=CU[(c,t0)]; out=panel(frame(c,t0,i),W,H,cx,cy,1.6*zp)
            elif kind=='mirror':
                c,t0=srcs[0]; cx,cy=CU[(c,t0)]; out=gray(panel(frame(c,t0,i),W,H,cx,cy,1.6*zp))
            elif kind=='h2':
                ph=(H-G)//2; sl=min(1,age/0.12)
                top=P(0,W,ph); bot=P(1,W,ph)
                out[:ph]=np.roll(top,int((1-sl)*-W),1); out[ph+G:ph+G+ph]=np.roll(bot,int((1-sl)*W),1)
            elif kind=='h3':
                ph=(H-2*G)//3
                for k in range(3):
                    if age>=k*0.1 or True: out[k*(ph+G):k*(ph+G)+ph]=P(k,W,ph)
            elif kind=='v3':
                pw=(W-2*G)//3; order=int(since(t,[8.59])/0.43)%3
                for k in range(3): out[:,k*(pw+G):k*(pw+G)+pw]=P((k+order)%3,pw,H)
            elif kind=='g4':
                pw=(W-G)//2; ph=(H-G)//2
                for k in range(4):
                    x=(k%2)*(pw+G); y=(k//2)*(ph+G); out[y:y+ph,x:x+pw]=P(k,pw,ph)
            out=grade(out)
            if t>=DROP:
                kb=pulse(t,BARS,0.09); out=flash(out,0.7*kb); out=rgb_split(out,16*kb)
            else: out=flash(out,0.35*pulse(t,[1.74,2.62,3.07],0.08))
            out=whip(out,t,marks=(5.15,8.59,11.17))
            if t>16.9: out=(out*max(0,(17.2-t)/0.3)).astype(np.uint8)
            w.put(vignette(out))
    w.close(MUSIC)

{'1':v1,'2':v2,'3':v3,'4':v4}[sys.argv[2]]()
print('done',sys.argv[2])
