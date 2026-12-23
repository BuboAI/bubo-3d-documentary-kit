#!/usr/bin/env bash
# Render one Blender shot (240 frames, 1080p60), check every frame exists, encode, delete these 240 frames (nothing else).
# Blender sometimes crashes AFTER the last frame; we trust the frame count, not the exit code.
# usage: bash scripts/render_shot.sh examples/microwave/microwave.py out/shot01 cutaway
set -u
PY="${BLENDER_PY:-python}"; SCRIPT="$1"; OUT="$2"; shift 2
command -v ffmpeg >/dev/null || { echo "FAIL: ffmpeg is not installed"; exit 1; }
if [ -e "${OUT}.mp4" ]; then echo "FAIL: ${OUT}.mp4 already exists. Give the new shot a new name."; exit 1; fi
if ls "${OUT}"_0[0-9][0-9][0-9].png >/dev/null 2>&1; then echo "FAIL: old frames of ${OUT} are still there. Give the new shot a new name."; exit 1; fi
"$PY" "$SCRIPT" "$OUT" "$@" anim || echo "blender exited with $? (checking frames anyway)"
N=$(ls "${OUT}"_0[0-9][0-9][0-9].png 2>/dev/null | wc -l | tr -d ' ')
if [ "$N" != "240" ]; then echo "FAIL: $N of 240 frames"; exit 1; fi
ffmpeg -v error -n -framerate 60 -i "${OUT}_%04d.png" -vf scale=out_color_matrix=bt709,format=yuv420p \
  -c:v libx264 -crf 16 -preset slow -colorspace bt709 -color_primaries bt709 -color_trc bt709 "${OUT}.mp4" \
  || { echo "FAIL: ffmpeg could not make ${OUT}.mp4. The frames are still there."; exit 1; }
rm -f "${OUT}"_0[0-9][0-9][0-9].png
echo "OK ${OUT}.mp4"
