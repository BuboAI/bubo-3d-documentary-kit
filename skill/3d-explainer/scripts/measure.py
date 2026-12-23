# Measure what a reference video does on screen: shot lengths, cuts per minute, and one frame per shot in a contact sheet.
# Needs only ffmpeg + Pillow. Use a video file you are allowed to use, and only to study it.
# usage: python measure.py ref.mp4 outdir [scene_threshold=0.3]
import sys, os, re, subprocess, statistics
from PIL import Image
src, out = sys.argv[1], sys.argv[2]; thr = float(sys.argv[3]) if len(sys.argv) > 3 else 0.3
if os.path.isdir(out) and os.listdir(out): sys.exit("FAIL: "+out+" is not empty. Give the study a new folder.")
os.makedirs(out, exist_ok=True)
dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",src]).decode().strip())
log = subprocess.run(["ffmpeg","-hide_banner","-i",src,"-vf",f"select='gt(scene,{thr})',showinfo","-f","null","-"], capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
cuts = [float(x) for x in re.findall(r"pts_time:([0-9.]+)", log)]
edges = [0.0] + cuts + [dur]; shots = [b - a for a, b in zip(edges, edges[1:]) if b - a > 0.2]
mids = [(a + b) / 2 for a, b in zip(edges, edges[1:]) if b - a > 0.2]
for i, t in enumerate(mids):
    subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{t:.2f}","-i",src,"-frames:v","1","-vf","scale=480:-1",f"{out}/shot_{i:03d}.jpg"])
fr = sorted(f for f in os.listdir(out) if f.startswith("shot_"))
if fr:
    cols = 6; w, h = Image.open(f"{out}/{fr[0]}").size; rows = (len(fr) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * w, rows * h))
    for i, f in enumerate(fr): sheet.paste(Image.open(f"{out}/{f}"), ((i % cols) * w, (i // cols) * h))
    sheet.save(f"{out}/contact_sheet.jpg", quality=85)
qs = sorted(shots)
rep = [f"duration_s: {dur:.1f}", f"shots: {len(shots)}", f"shots_per_min: {len(shots)/dur*60:.1f}",
       f"shot_median_s: {statistics.median(shots):.2f}", f"shot_p10_s: {qs[len(qs)//10]:.2f}", f"shot_p90_s: {qs[len(qs)*9//10]:.2f}"]
open(f"{out}/MEASURE.md","w").write("\n".join(rep) + "\n"); print("\n".join(rep))
