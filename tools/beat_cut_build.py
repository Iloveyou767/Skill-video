"""Beat-cut showcase builder. Usage: python3 -I build.py OUT.mp4 [music_file] [music_offset_s]"""
import sys, os, glob, subprocess, json
import cv2
from PIL import ImageFont

UP = "/root/.claude/uploads/792fb631-6f76-546d-8573-6a53104f1e2f"
WD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "output", "work")
os.makedirs(WD, exist_ok=True)
SRC = {n: glob.glob(f"{UP}/*IMG_{n}.mov")[0] for n in ["2101", "2102", "2103", "2104", "2106"]}
W, H, FPS = 1080, 1920, 30
FONT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
out = sys.argv[1]
music = sys.argv[2] if len(sys.argv) > 2 else None
moff = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0

# ---------- beat grid ----------
if music:
    import librosa
    y, sr = librosa.load(music, sr=22050, offset=moff, duration=40)
    tempo, bf = librosa.beat.beat_track(y=y, sr=sr)
    beats = list(librosa.frames_to_time(bf, sr=sr))
    B = float(sum(beats[i+1]-beats[i] for i in range(len(beats)-1)) / (len(beats)-1))
    t0 = beats[0]
    print("tempo", tempo, "beat", B, "first beat", t0)
else:
    B, t0 = 0.5, 0.0
def bt(n):  # time of beat n (half beats allowed)
    return t0 + n * B

# ---------- shot plan (in beats) ----------
# (src, src_start, beats, zoom_from, zoom_to, kind)
W1 = [("2106", 0.8, 4, 1.05, 1.15, "wide"),
      ("2101", 0.5, 4, 1.10, 1.18, "wide"),
      ("2102", 0.3, 4, 1.05, 1.12, "wide")]
BURST1 = [("2102", t, 0.5, 1.6, 1.6, "close") for t in [1.5, 3.2, 5.0, 7.0, 9.0, 11.0, 13.0, 15.5]]
W2 = [("2103", 3.0, 4, 1.05, 1.10, "wide"),
      ("2104", 0.3, 3, 1.10, 1.18, "wide")]
BURST2 = [("2103", 0.5, .5, 1.6, 1.6, "close"), ("2104", 1.5, .5, 1.6, 1.6, "close"),
          ("2101", 2.0, .5, 1.6, 1.6, "close"), ("2103", 9.5, .5, 1.6, 1.6, "close"),
          ("2104", 3.5, .5, 1.6, 1.6, "close"), ("2102", 17.0, .5, 1.6, 1.6, "close"),
          ("2101", 4.5, .5, 1.6, 1.6, "close"), ("2104", 5.0, .5, 1.6, 1.6, "close")]
END = [("2104", 4.4, 10, 1.05, 1.20, "wide")]
GROUPS = [W1 + BURST1, W2 + BURST2, END]
WHIP = 0.25  # seconds of hblur whip between groups

# ---------- face centre for close-up crops ----------
casc = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
prof = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_profileface.xml")
def face_center(src, t):
    cap = cv2.VideoCapture(SRC[src]); cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
    ok, f = cap.read(); cap.release()
    if not ok: return 0.45, 0.33
    if f.shape[1] > f.shape[0]:  # opencv may not auto-rotate; sources are rotation=-90
        f = cv2.rotate(f, cv2.ROTATE_90_CLOCKWISE)
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
    best = None
    for c in (casc, prof):
        for flip in (False, True):
            gg = cv2.flip(g, 1) if flip else g
            for (x, y, w, h) in c.detectMultiScale(gg, 1.1, 5, minSize=(150, 150)):
                if flip: x = g.shape[1] - x - w
                if best is None or w * h > best[2] * best[3]: best = (x, y, w, h)
    if best is None: return 0.45, 0.33
    x, y, w, h = best
    return (x + w / 2) / g.shape[1], (y + h * 0.35) / g.shape[0]  # a bit up: include hair

# ---------- render segments ----------
def render(i, shot, dur, extra=0.0):
    src, ss, _, z0, z1, kind = shot
    d = dur + extra
    p = f"{WD}/s{i:02d}.mp4"
    if kind == "close":
        cx, cy = face_center(src, ss)
        cw, ch = W / z0, H / z0
        x = min(max(cx * W - cw / 2, 0), W - cw); y = min(max(cy * H - ch / 2, 0), H - ch)
        vf = f"scale={W}:{H},crop={cw:.0f}:{ch:.0f}:{x:.0f}:{y:.0f},scale={W}:{H}"
    else:  # slow push-in centred slightly high
        vf = (f"scale={W}:{H},fps={FPS},"
              f"scale=w='{W}*({z0}+({z1}-{z0})*t/{d:.3f})':h='{H}*({z0}+({z1}-{z0})*t/{d:.3f})':eval=frame,"
              f"crop={W}:{H}:(iw-{W})/2:(ih-{H})*0.4")
    vf += f",fps={FPS},setsar=1,eq=contrast=1.06:saturation=1.08"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss}", "-i", SRC[src], "-frames:v", str(round(d * FPS)),
                    "-vf", vf, "-an", "-c:v", "libx264", "-crf", "16", "-preset", "fast",
                    "-pix_fmt", "yuv420p", p], check=True)
    return p

beat_pos = 0.0
gfiles = []
seg = 0
for gi, grp in enumerate(GROUPS):
    files = []
    for k, shot in enumerate(grp):
        a = 0.0 if (gi == 0 and k == 0) else bt(beat_pos)  # first shot covers lead-in
        dur = (round(bt(beat_pos + shot[2]) * FPS) - round(a * FPS)) / FPS  # frame-exact, no drift
        extra = round(WHIP * FPS) / FPS if (k == len(grp) - 1 and gi < len(GROUPS) - 1) else 0.0
        files.append(render(seg, shot, dur, extra)); seg += 1
        beat_pos += shot[2]
    lst = f"{WD}/g{gi}.txt"
    open(lst, "w").write("".join(f"file '{f}'\n" for f in files))
    gp = f"{WD}/g{gi}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", gp], check=True)
    gfiles.append(gp)

def dur_of(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))

# ---------- whip transitions (horizontal blur) + CTA text ----------
inputs, fc, last, acc = [], [], "[0:v]", dur_of(gfiles[0])
for f in gfiles: inputs += ["-i", f]
for i in range(1, len(gfiles)):
    off = acc - WHIP
    fc.append(f"{last}[{i}:v]xfade=transition=hblur:duration={WHIP}:offset={off:.4f}[x{i}]")
    last = f"[x{i}]"; acc = off + dur_of(gfiles[i])
total = acc

# CTA: words pop in one per half-beat, two centred lines, yellow + thick black outline
lines = ["HÃY CÙNG FOLLOW MÌNH", "ĐỂ XEM NHỮNG CLIP TIẾP THEO"]
fs = 56
font = ImageFont.truetype(FONT, fs)
end_start_beat = sum(s[2] for g in GROUPS[:-1] for s in g)
t_cta = bt(end_start_beat + 2)
draws, wi = [], 0
for li, line in enumerate(lines):
    words = line.split()
    full_w = font.getlength(line)
    x0 = (W - full_w) / 2
    y = 300 + li * 82
    for k in range(len(words)):
        part = " ".join(words[:k + 1])
        t_on = t_cta + wi * B / 2
        nxt_line_done = (k == len(words) - 1)
        t_off = 9999 if nxt_line_done else t_cta + (wi + 1) * B / 2
        draws.append(f"drawtext=fontfile={FONT}:text='{part}':fontsize={fs}:fontcolor=0xFFE600:"
                     f"borderw=7:bordercolor=black:shadowx=4:shadowy=5:shadowcolor=black@0.6:"
                     f"x={x0:.0f}:y={y}:enable='between(t,{t_on:.3f},{t_off:.3f})'")
        wi += 1
fc.append(f"{last}{','.join(draws)},format=yuv420p[v]")
cmd = ["ffmpeg", "-v", "error", "-y"] + inputs
if music: cmd += ["-ss", f"{moff}", "-i", music]
cmd += ["-filter_complex", ";".join(fc), "-map", "[v]"]
if music:
    cmd += ["-map", f"{len(gfiles)}:a", "-af", f"afade=t=out:st={total-1.2:.3f}:d=1.2", "-c:a", "aac", "-b:a", "192k"]
cmd += ["-t", f"{total:.3f}", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-r", str(FPS),
        "-movflags", "+faststart", out]
subprocess.run(cmd, check=True)
print("done", out, f"{total:.2f}s")
