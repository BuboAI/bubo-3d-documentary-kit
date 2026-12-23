# Reveal: the shell goes see-through. Same-timeline smootherstep crossfade A -> B between t0 and t1 (default 1.4-1.9 s).
# usage: python reveal_seethrough.py closed.mp4 xray.mp4 out.mp4 [t0] [t1]
import os, sys, subprocess, numpy as np
a, b, out = sys.argv[1:4]; t0 = float(sys.argv[4]) if len(sys.argv) > 4 else 1.4; t1 = float(sys.argv[5]) if len(sys.argv) > 5 else 1.9
for p in (a, b):
    if not os.path.exists(p): sys.exit("FAIL: "+p+" does not exist.")
if os.path.exists(out): sys.exit("FAIL: "+out+" already exists. Give the new file a new name.")
W, H, FPS = 1920, 1080, 60
def rd(p): return subprocess.Popen(["ffmpeg","-v","error","-i",p,"-f","rawvideo","-pix_fmt","rgb24","-"], stdout=subprocess.PIPE)
A, B = rd(a), rd(b)
enc = subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
  "-vf","scale=out_color_matrix=bt709,format=yuv420p","-c:v","libx264","-crf","16","-preset","slow",
  "-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",out], stdin=subprocess.PIPE)
def ss(x): x = min(max(x, 0.0), 1.0); return x*x*x*(x*(x*6-15)+10)
f = 0; n = W*H*3
while True:
    fa, fb = A.stdout.read(n), B.stdout.read(n)
    if len(fa) < n or len(fb) < n: break
    u = ss((f/FPS - t0) / (t1 - t0))
    if u <= 0: o = fa
    elif u >= 1: o = fb
    else:
        ia = np.frombuffer(fa, np.uint8).astype(np.uint16); ib = np.frombuffer(fb, np.uint8).astype(np.uint16)
        k = int(u * 256); o = ((ia * (256 - k) + ib * k) >> 8).astype(np.uint8).tobytes()
    enc.stdin.write(o); f += 1
enc.stdin.close(); enc.wait(); print("xfade frames", f)
