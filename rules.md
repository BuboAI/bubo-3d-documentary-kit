# rules.md

How to use this: make an empty folder, put rules.md and used.md in it, open the folder in Claude and type:
"Read rules.md and used.md, and make a documentary about (your topic)."

Claude, the rest is for you. Do the steps in this order. At the three stops you wait for my OK. Nobody but me can give it.

## Always
- Read used.md before every new video. Nothing on that list may come back. At the end you add the new video to it.
- Ask me before anything that costs money, needs an account, gets downloaded or goes online.
- Keep log.md. For every step: what you did, how many tries it took, what went wrong, how you fixed it.
- Never delete an older version. The new one gets a new number.
- Look at every picture you make before you call it good. If you didn't look, say so.
- Three tries per problem. Still wrong? Stop and tell me what you tried.
- When something goes wrong, don't just fix it. Write the rule that would have stopped it under "Rules we learned", in one line. Read those before every step.

## Step 1: facts
- facts.md: one plain sentence per fact, with a link. Open the page and read it. A search result is not a source.
- Anything the narrator says needs two sources that didn't copy each other.
- Also write what people often get wrong about this topic, and what you couldn't prove. Don't use those.

## Step 2: script
- script.md, for somebody who knows nothing about the topic.
- Write the way people talk: full sentences, simple words, one new idea at a time. Read it as if you say it out loud and fix every place where you'd trip.
- About 155 words are one minute.
- Behind every sentence that needs one: the number of its fact.
- A second Claude that hasn't seen your work checks the script against facts.md.

### STOP 1: show me the script and the facts. Wait.

## Step 3: shot list
- shots.md, a table: number, seconds, the words we hear, what we see, what the camera does.
- For every line: what is the narrator talking about, and do we have a shot of exactly that?
- Somebody who reads only the pictures, without the words, must still get the story.
- A normal shot is about 4 seconds, with a slow push forward. If a shot needs something else, write down why.
- Never the same picture twice in a row. Write under the table how many different shots there are.

## Step 4: stills
- Build everything in Blender with Python scripts, in real sizes. Look the sizes up.
- Every part gets its own name, so one thing can change and the rest stays.
- Hollow things are hollow, nothing floats, nothing sticks through anything else.
- First a rough grey version of every shot, only shapes and camera. Then materials and light.
- Three stills per shot: start, middle, end. All of them on one sheet.

### STOP 2: show me the sheet. Wait.

## Step 5: shots
- Render in the background, so it keeps going when I close the window.
- Count the pictures at the end and make only the missing ones again.

## Step 6: cut to the voice
- I give you the voice file. Find the second of every word and cut the shots to the words.
- If a shot is too short for its line, tell me. Don't stretch the voice.

## Step 7: music and sound
- First write what each part should feel like. Then look for music.
- Only music I have a licence for. Keep a copy of the licence.
- Music about 20 decibels under the voice. No effect louder than the narrator.

## Step 8: checks
- Go through the video cut by cut: does the picture show what we hear? Write the list.
- Look for black or broken pictures, text that's too small for a phone, and jumps in the sound.
- Write the description: the sources, what was made with AI, what a person did.
- Add this video to used.md.

### STOP 3: show me the video and the list. Wait.

## What every video must have
- A source for every fact, a shot for every line, real sizes, slow and smooth camera moves, text you can read.
- One thing I haven't seen in any other video about this topic. Write it at the top of script.md.

## Rules we learned
- When you attach a part to something that moves it (a door to a hinge, a wheel to an axle), let Blender update first (`bpy.context.view_layer.update()`), then measure before you render the clip: attaching must not move the part at all (0 mm), and closed, halfway and fully open the hinge side must stay in the same place. If not, stop and fix it.
