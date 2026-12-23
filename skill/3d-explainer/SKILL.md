---
name: 3d-explainer
description: Make "how X actually works" 3D explainer shots with Claude and free Blender. Measure the timing of a reference video, build the object in code, write the script and one shot per line, add cut-open reveals, labels and number cards, and render smooth 1080p60 shots. Use when someone asks for a 3D explainer, a cutaway or an exploded-view animation.
---

# 3D explainer workflow

You (Claude) build every shot in Python with Blender's `bpy` module. The user works in the Code tab of the Claude app and never clicks in Blender.

If the folder has `rules.md` and `used.md`, read both first. Their three stops come before anything written here: the script, the three stills, the finished cut. Nothing on the list in `used.md` may come back.

## 1. Set up (once)
- Say what you want to install and why, and wait for the user's OK.
- Easiest: Blender's Python module in the project folder, with Python 3.11: `python3.11 -m venv .venv` and then `.venv/bin/pip install "bpy==4.5.*" numpy pillow`.
- On Windows: `py -3.11 -m venv .venv`, and `.venv/Scripts/python` and `.venv/Scripts/pip` everywhere below. Set variables with `$env:SIZE=50`, and run the .sh file in Git Bash.
- No Python 3.11? Use the Blender 4.5 LTS app from blender.org and call it by its full path (Mac: `/Applications/Blender.app/Contents/MacOS/Blender`): `BLENDER -b --python FILE -- OUT MODE`. Only `microwave.py` has modes; add `anim` at the end for all 240 frames, and join the frames with ffmpeg yourself, because `render_shot.sh` needs the Python module. The small tools still need Python with numpy and pillow.
- Every command below runs from the project folder. Put the path of this skill's folder in front of `scripts/` and `examples/`.
- `ffmpeg` is needed for the video files.
- Prove that it works: one picture of a grey cube. Look at it before you say it's done.
- Tell the user honestly: this needs a computer, a phone can't run Blender. A shot of 4 seconds takes about 3 to 5 minutes on a fast computer, and longer on an older laptop.

## 2. Measure (never guess)
- Ask for a reference video the user is allowed to use, only to study it. Run `.venv/bin/python scripts/measure.py ref.mp4 study` for shot lengths, cuts per minute and one sheet with a picture of every shot.
- Take the timing and how the camera moves. Everything a viewer would recognise with the logo covered (colours, card style, first words, story shape, ending) goes in `used.md`, and you design your own.

## 3. Build the object in code
- Learn the pattern from `examples/microwave/microwave.py`: simple bevelled boxes and cylinders, a hollow shell made with a boolean, and a cutter box whose material colours the cut faces (`material_mode='TRANSFER'`). Use the pattern, not the microwave.
- One script, several modes: `closed`, `cutaway`, `xray` (see-through shell), `context` (on a kitchen counter). The first three share one camera, so the reveals line up.
- The other examples (`door_mesh.py`, `food_slice.py`, `molecules.py`, `telescope.py`) show one idea each: a see-through mesh, a cut slice, twisting particles, an outdoor scene.
- `HILITE=part1,part2` gives the named parts the colour of the part we're talking about.
- Real sizes. Look them up. Every part gets its own name.
- Grey blocks first, only shapes and camera. Then materials and light.
- Fix one thing at a time with exact words, never "make it better". Make a still after every change and look at it. `SIZE=50 SAMPLES=16` in front of `microwave.py` makes a quick one.

## 4. Write the script
- One new idea at a time, in the words people use when they talk. Every fact gets a source, and a second Claude that hasn't seen the work checks every number.
- Before you write, list the five versions everybody else would make. Then make none of those.

## 5. A shot for every line
- For every line: what are we talking about, and do we have a shot of exactly that? Never the same picture twice in a row.
- Test the shot list without the words. If nobody can tell the story from it, fix the shots.
- About 4 seconds a shot and a slow push forward is a good start. Write down why when a shot needs something else.
- 60 pictures a second. Every move starts and stops softly. The whole object stays in the picture until the last frame.
- Show what you can't see: waves travel, standing waves pulse in place, particles twist.
- Show the user three stills (start, middle, end) before you render the shot.

## 6. Voice and render
- Find the second of every word in the voice file (a free speech-to-text tool does that; ask before you install it) and cut the shots to the words. Don't stretch the voice.
- Render: `BLENDER_PY=.venv/bin/python bash scripts/render_shot.sh examples/microwave/microwave.py out/shot01 cutaway`. It checks that all 240 frames are there (Blender can crash after the last one), makes the video and deletes those frames.
- Run long renders in the background, as a separate process, so they keep going when the window closes. Ask the user to keep the computer awake.
- Light-line reveal: render `closed` and `cutaway`, then `.venv/bin/python scripts/reveal_wipe.py closed.mp4 cutaway.mp4 out.mp4 0.8 2.6`.
- See-through reveal: render `closed` and `xray`, then `.venv/bin/python scripts/reveal_seethrough.py closed.mp4 xray.mp4 out.mp4 1.4 1.9`.
- Labels follow their part. The render writes `<out>_anchors.json`; then `.venv/bin/python scripts/label.py in.mp4 out/shot01_anchors.json out.mp4 "magnetron=Magnetron@0.6-3.8@260,-160"`.
- Number cards: `.venv/bin/python scripts/number_card.py in.mp4 out.mp4 "2,450,000,000" "times a second" 0.3 3.6 bl`.
- These four tools expect 1920x1080 at 60 pictures a second, and the result has no sound. Add the voice at the end.
- Labels, light lines and number cards are tools, not a style. Check `used.md` before you use one.

## 7. Before you call a shot done
- Look at the start, the middle and the end.
- Every mistake you fix becomes a written rule, so it isn't made twice.

## 8. Rules from mistakes we already made
- Hollow objects (mugs, bowls, cabinets) are shells with a real inside. A solid cylinder with a coloured top reads as a candle.
- Frame every shot with the whole object in the picture and some room around it. Check the last frame too, because a push forward crops the corners.
- Boolean cuts on doors leave stray wedges. Cut with a slightly larger cutter, apply it, then look at the cut face from the camera.
- Glass needs real transparency. If a window looks like a wall, the material fell back to opaque.
- Doors and other parts on a hinge: call `bpy.context.view_layer.update()` before you set `matrix_parent_inverse`, or the door jumps off its hinge.
- Rings, beams and glows fade in and out. They never pop on or off in one frame.
- Small parts touch what holds them. Look for floating parts in a close still.
