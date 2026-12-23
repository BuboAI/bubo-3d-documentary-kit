# Labels over a rendered shot: small dark box, white words, thin orange underline, thin pointer to the part (tracked per frame).
# usage: python label.py in.mp4 anchors.json out.mp4 "part=Label text@t_in-t_out@dx,dy" ...
#   dx,dy = box offset from the part in px (e.g. -260,-140). Fade/slide-in 0.25 s, out 0.2 s.
import os, sys, json, subprocess
from PIL import Image, ImageDraw, ImageFont
src, anch_p, out = sys.argv[1:4]; specs = sys.argv[4:]
for p in (src, anch_p):
    if not os.path.exists(p): sys.exit("FAIL: "+p+" does not exist.")
if os.path.exists(out): sys.exit("FAIL: "+out+" already exists. Give the new file a new name.")
A = json.load(open(anch_p)); W, H, FPS = 1920, 1080, 60
FONT = "DejaVuSans-Bold.ttf"
if not os.path.exists(FONT):
    for c in ("/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/System/Library/Fonts/Helvetica.ttc", os.path.join(os.environ.get("WINDIR",""), "Fonts", "arialbd.ttf")):
        if os.path.exists(c): FONT = c; break
font = ImageFont.truetype(FONT, 34)
L = []
for sp in specs:
    pt, rest = sp.split("=", 1); txt, tt, off = rest.split("@"); t0, t1 = map(float, tt.split("-")); dx, dy = map(float, off.split(","))
    L.append((pt, txt, t0, t1, dx, dy))
ORANGE = (229, 96, 58); BOX = (16, 22, 30)
def ss(x): x = min(max(x, 0.0), 1.0); return x*x*x*(x*(x*6-15)+10)
rd = subprocess.Popen(["ffmpeg","-v","error","-i",src,"-f","rawvideo","-pix_fmt","rgb24","-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
  "-vf","scale=out_color_matrix=bt709,format=yuv420p","-c:v","libx264","-crf","16","-preset","slow",
  "-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",out], stdin=subprocess.PIPE)
n = W*H*3; f = 0
while True:
    buf = rd.stdout.read(n)
    if len(buf) < n: break
    t = f / FPS; im = Image.frombuffer("RGB", (W, H), buf, "raw", "RGB", 0, 1).copy()
    ov = Image.new("RGBA", (W*2, H*2), (0,0,0,0)); d = ImageDraw.Draw(ov)   # 2x supersampled overlay
    for pt, txt, t0, t1, dx, dy in L:
        if not (t0 <= t < t1) or pt not in A: continue
        a = min(ss((t - t0) / 0.25), ss((t1 - t) / 0.2)); 
        if a <= 0: continue
        px, py = A[pt][min(f, len(A[pt]) - 1)]
        bx, by = px + dx, py + dy + (1 - a) * 12
        tw = d.textlength(txt, font=font) / 1; th = 34
        x0, y0 = bx - 18, by - th/2 - 14; x1, y1 = bx + tw + 18, by + th/2 + 12
        al = int(255 * a)
        # pointer from box edge to part, with a small dot on the part
        ex = x1 if dx < 0 else x0; ey = (y0 + y1) / 2
        d.line([(ex*2, ey*2), (px*2, py*2)], fill=(255,255,255,int(200*a)), width=4)
        d.ellipse([px*2-9, py*2-9, px*2+9, py*2+9], fill=(255,255,255,al))
        d.rounded_rectangle([x0*2, y0*2, x1*2, y1*2], radius=10, fill=(*BOX, int(225*a)))
        d.text((bx*2, (by - th/2 - 4)*2), txt, font=font.font_variant(size=68), fill=(255,255,255,al))
        d.rectangle([(bx)*2, (y1-8)*2, (bx + tw*a)*2, (y1-5)*2], fill=(*ORANGE, al))
    ov = ov.resize((W, H), Image.LANCZOS); im.paste(ov, (0, 0), ov)
    enc.stdin.write(im.tobytes()); f += 1
enc.stdin.close(); enc.wait(); print("label frames", f)
