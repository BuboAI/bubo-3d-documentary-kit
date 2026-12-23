# Reveal: a glowing light line sweeps across; behind it the closed shell becomes the cutaway.
# usage: python reveal_wipe.py closed.mp4 cutaway.mp4 out.mp4 [t0=0.8] [t1=2.6]   (both inputs same size/fps/length, same camera)
import os, sys, subprocess, numpy as np
a, b, out = sys.argv[1:4]; t0 = float(sys.argv[4]) if len(sys.argv) > 4 else 0.8; t1 = float(sys.argv[5]) if len(sys.argv) > 5 else 2.6
for p in (a, b):
    if not os.path.exists(p): sys.exit("FAIL: "+p+" does not exist.")
if os.path.exists(out): sys.exit("FAIL: "+out+" already exists. Give the new file a new name.")
W, H, FPS = 1920, 1080, 60
def rd(p): return subprocess.Popen(["ffmpeg","-v","error","-i",p,"-f","rawvideo","-pix_fmt","rgb24","-"], stdout=subprocess.PIPE)
A, B = rd(a), rd(b)
enc = subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
  "-vf","scale=out_color_matrix=bt709,format=yuv420p","-c:v","libx264","-crf","16","-preset","slow",
  "-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",out], stdin=subprocess.PIPE)
ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
d0 = xs + (ys - H/2) * 0.18           # slightly slanted line
lo = hi = None   # sweep span = where the two renders differ (the object), set on frame 0
glow_col = np.array([200, 255, 248], np.float32)
def ss(x): x = min(max(x, 0.0), 1.0); return x*x*x*(x*(x*6-15)+10)
f = 0; n = W*H*3
while True:
    fa, fb = A.stdout.read(n), B.stdout.read(n)
    if len(fa) < n or len(fb) < n: break
    ia = np.frombuffer(fa, np.uint8).reshape(H, W, 3); ib = np.frombuffer(fb, np.uint8).reshape(H, W, 3)
    if lo is None:
        dm = np.abs(ia.astype(np.int16) - ib.astype(np.int16)).max(-1) > 24
        dd = d0[dm] if dm.any() else d0.ravel()
        lo, hi = float(dd.min()) - 70, float(dd.max()) + 70
    u = ss((f/FPS - t0) / (t1 - t0)); pos = lo + (hi - lo) * u
    if u <= 0: o = ia
    elif u >= 1: o = ib
    else:
        dist = d0 - pos
        m = np.clip(0.5 - dist / 3.0, 0, 1)[..., None]            # cutaway left of the line, 3 px soft edge
        o = ia * (1 - m) + ib * m
        g = (np.exp(-(dist/2.5)**2) + 0.35*np.exp(-(dist/28)**2))[..., None]   # hot core + soft halo
        fade = min(1.0, 14*u, 14*(1-u))
        o = np.clip(o + g * fade * glow_col, 0, 255).astype(np.uint8)
    enc.stdin.write(np.ascontiguousarray(o).tobytes()); f += 1
enc.stdin.close(); enc.wait(); print("wipe frames", f)
