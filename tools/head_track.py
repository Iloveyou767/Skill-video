"""Track the head through each source clip from a manual seed box. Writes track_<n>.json (per-frame cx,cy,w,h normalised)."""
import glob, subprocess, json, sys, os, numpy as np, cv2
UP="/root/.claude/uploads/792fb631-6f76-546d-8573-6a53104f1e2f"
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","output","work"); os.makedirs(OUT,exist_ok=True)
W,H=540,960
SEED={"2101":(0.38,0.31,0.38,0.26),"2102":(0.26,0.30,0.46,0.29),"2103":(0.22,0.31,0.44,0.29),
      "2104":(0.36,0.34,0.40,0.29),"2106":(0.30,0.40,0.20,0.13)}
def frames(n):
    p=glob.glob(f"{UP}/*IMG_{n}.mov")[0]
    raw=subprocess.run(["ffmpeg","-v","error","-i",p,"-vf",f"fps=30,scale={W}:{H}","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(-1,H,W,3)
for n,(x,y,w,h) in SEED.items():
    fs=frames(n); tr=cv2.TrackerCSRT_create()
    tr.init(fs[0],(int(x*W),int(y*H),int(w*W),int(h*H)))
    res=[]; last=(x+w/2,y+h/2,w,h)
    for f in fs:
        ok,b=tr.update(f)
        if ok: last=((b[0]+b[2]/2)/W,(b[1]+b[3]/2)/H,b[2]/W,b[3]/H)
        res.append(last)
    a=np.array(res)
    k=9; pad=np.pad(a,((k//2,k//2),(0,0)),mode="edge")  # moving-average smoothing
    a=np.array([pad[i:i+k].mean(0) for i in range(len(a))])
    json.dump(a.tolist(),open(f"{OUT}/track_{n}.json","w"))
    # verification sheet at 1 fps
    sheet=[]
    for i in range(0,len(fs),30):
        im=fs[i].copy(); cx,cy,bw,bh=a[i]
        cv2.rectangle(im,(int((cx-bw/2)*W),int((cy-bh/2)*H)),(int((cx+bw/2)*W),int((cy+bh/2)*H)),(0,0,255),4)
        sheet.append(cv2.resize(im,(180,320)))
    while len(sheet)%10: sheet.append(np.zeros_like(sheet[0]))
    rows=[np.hstack(sheet[i:i+10]) for i in range(0,len(sheet),10)]
    cv2.imwrite(f"{OUT}/check_{n}.jpg",np.vstack(rows)); print(n,len(fs))
