# Number card: big white number + small orange caption near a frame edge, smootherstep slide/fade.
# usage: python number_card.py in.mp4 out.mp4 "2,450,000,000" "times a second" t_in t_out [corner=bl|br|tl|tr]
import os, sys, subprocess
from PIL import Image, ImageDraw, ImageFont
src, out, big, small = sys.argv[1:5]; t0, t1 = float(sys.argv[5]), float(sys.argv[6]); corner = sys.argv[7] if len(sys.argv) > 7 else "bl"
for p in (src,):
    if not os.path.exists(p): sys.exit("FAIL: "+p+" does not exist.")
if os.path.exists(out): sys.exit("FAIL: "+out+" already exists. Give the new file a new name.")
W, H, FPS = 1920, 1080, 60
def fnt(sz, bold):
    for c in ("/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/System/Library/Fonts/Helvetica.ttc", os.path.join(os.environ.get("WINDIR",""), "Fonts", "arialbd.ttf")):
        if os.path.exists(c): return ImageFont.truetype(c, sz)
    return ImageFont.truetype("DejaVuSans-Bold.ttf", sz)
FB, FS = fnt(184, True), fnt(64, False)   # 2x supersampled sizes (92 px / 32 px on screen)
def ss(x): x = min(max(x, 0.0), 1.0); return x*x*x*(x*(x*6-15)+10)
rd = subprocess.Popen(["ffmpeg","-v","error","-i",src,"-f","rawvideo","-pix_fmt","rgb24","-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
  "-vf","scale=out_color_matrix=bt709,format=yuv420p","-c:v","libx264","-crf","16","-preset","slow",
  "-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",out], stdin=subprocess.PIPE)
n = W*H*3; f = 0; M = 110
while True:
    buf = rd.stdout.read(n)
    if len(buf) < n: break
    t = f / FPS; im = Image.frombuffer("RGB", (W, H), buf, "raw", "RGB", 0, 1).copy()
    a = min(ss((t - t0) / 0.35), ss((t1 - t) / 0.25)) if t0 <= t < t1 else 0
    if a > 0:
        ov = Image.new("RGBA", (W*2, H*2), (0,0,0,0)); d = ImageDraw.Draw(ov)
        bw = d.textlength(big, font=FB); sw = d.textlength(small, font=FS)
        x = M*2 if corner[1] == "l" else W*2 - M*2 - max(bw, sw)
        y = (H*2 - M*2 - 184 - 90) if corner[0] == "b" else M*2
        y += (1 - a) * 30
        d.text((x+4, y+6), big, font=FB, fill=(0,0,0,int(90*a)))            # soft drop shadow
        d.text((x, y), big, font=FB, fill=(255,255,255,int(255*a)))
        d.text((x+6, y+200), small, font=FS, fill=(229,96,58,int(255*a)))
        ov = ov.resize((W, H), Image.LANCZOS); im.paste(ov, (0,0), ov)
    enc.stdin.write(im.tobytes()); f += 1
enc.stdin.close(); enc.wait(); print("card frames", f)
