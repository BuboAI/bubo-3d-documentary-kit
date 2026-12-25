# 27 prompts: from an empty folder to a finished cartoon

Change only the parts in [CAPITALS AND BRACKETS], like [MY HERO]. Take the brackets away too. The rest you paste as it is. Look at the pictures after every step before you go on. If you don't like something, say it in your own words.

Claude asks before it runs something. If it wants to use Blender, Python or ffmpeg in your folder, say yes. Leave the questions on.

One prompt can take 10 minutes or more. As long as Claude shows that it is working, wait.

We tested this with Claude Code, Opus 5.6 and Blender 5.3.1. Yours will look different every time.

## Two sentences for when it looks wrong

When it looks cheap and you don't know why:

```text
Look at your own picture and tell me the three things that look cheapest, then fix them.
```

When you liked it better before:

```text
Go back to picture 0130 and only change the light on his face: half of it is purple. The dark side should be only a thin edge, in every shot.
```

This is what we really typed. Put in your own picture number and your own problem.

---

# Step 1: the topic

## 1. Topics that work

**Where:** a new chat

**You need:** channel.txt: the whole list of videos of a channel you like, with views and dates ("3 weeks ago"). CHANGE THIS in the prompt: your hero, in the last part.

```text
I want to start a cartoon channel with my own character. Before I think about the look, I want to know which topics people really click on. channel.txt is the list of videos of a channel I like, copied from its page.

Sort the videos by what the title promises me, for example "a weak person gets strong", not by single words. Then make a table: the topic, how many videos, the middle number of views, the best one and the worst one. Use the middle video, not the average, because one big hit would hide the rest.

Be careful with time. Did the whole channel start to grow at some moment? Then compare a topic only with the other videos from the same weeks. Do not judge videos that are only a few days old.

Tell me what this list really proves and what is only a guess. A topic with one or two videos proves nothing.

At the end give me five new titles for my own character: [MY HERO, in one sentence: who, and what they are afraid of or bad at]. Use the topics that work, but do not copy their titles. Save everything in TOPICS.md.
```

**You should now see:** A file TOPICS.md: a table with the topics, and what is proof and what is only a guess.

---

# Step 2: the story

## 2. The recipe

**Where:** the same chat

**You need:** A folder called transcripts, and in it story1.txt, story2.txt and story3.txt: the words of three videos.

```text
I want to learn how a YouTube channel tells its stories, so I can use the same way of telling for my own cartoon. I pasted the words of a few of their videos into the folder "transcripts", one text file per video: story1.txt, story2.txt, story3.txt.

Read every file to the end. Then write a story recipe in RECIPE.md, one page. For each part of the story, tell me what it does, at what second it usually happens, and in how many of the videos you really saw it. I want to know how the first ten seconds work, how they explain the rules, what keeps me waiting, how it gets worse, and how it ends.

Take only the way of telling. No names, sentences, heroes or places of theirs in the recipe. If you only saw something in one video, say so.

Finish with a short version for an episode of 60 seconds that I can use for any hero.
```

**You should now see:** RECIPE.md, one page.

## 3. Three ideas

**Where:** the same chat

**You need:** RECIPE.md. CHANGE THIS in the prompt: your hero and your world, two lines.

```text
Read RECIPE.md. That is the way of telling I want to use, but the story has to be my own.

My character: [MY HERO, in one sentence: who, and what they are afraid of or bad at]
My world: [MY WORLD, in one sentence]

Give me three ideas for a cartoon episode of 60 seconds. They must be really different from each other, not the same joke three times. For each idea tell me:
- the one strange rule of this world
- what goes wrong, and how much time my character has
- one small thing we see early and forget, that decides the ending
- the last line, and why it is funny

My character has to solve it with their own idea. No luck, and nobody comes to help at the end. Keep it cheap to build: at most three places and three characters.

Then tell me honestly which idea is the weakest, and which one you would make and why. Save it all in IDEAS.md.
```

**You should now see:** IDEAS.md with three different ideas.

## 4. The script

**Where:** the same chat

**You need:** CHANGE THIS: the number of the idea you like.

```text
I choose idea [NUMBER] from IDEAS.md. Write the script and save it as SCRIPT.md. Leave out whatever does not fit: 60 seconds is short.

One narrator tells the story, and I will record him with an AI voice. He speaks most of the time, 110 to 130 words in total. The characters do not speak out loud: their words appear in speech bubbles, five words at most.

- Start in the worst moment of the story. Then show how we got there.
- One rule, in one short sentence, before it matters.
- Tell us how much time is left, and remind us once.
- The small thing that decides the ending is seen early, and nobody talks about it.
- Every step happens because of the step before. My hero solves it with their own idea.
- We can see the rule and the idea in the pictures too, even with the sound off.
- The narrator tells us what we cannot see: why it matters, what my hero thinks, a dry joke. He does not describe the picture.
- The last line is short and funny, and it only works because of something we saw before.

People watch this once, on a phone, half asleep. If a step needs two sentences to explain, find a simpler step.

Write it as a table: seconds, narrator, bubble, what we see. Then read it like a bored stranger who knows nothing. Where would you scroll away, and what would you not understand? Repair that before you show me. At the end, count the narrator's words with python and tell me the number.
```

**You should now see:** SCRIPT.md: seconds, narrator, speech bubble, what we see.

## 5. A stranger reads it

**Where:** a NEW chat in the same folder, so Claude does not know the story

**You need:** SCRIPT.md.

```text
You see this story for the first time. Read only SCRIPT.md, no other file.

First be a stranger who watches it once, on a phone, half asleep. Tell me the story back in two sentences. Then make a list of everything I have to remember to understand the end. If there are more than three things, it is too much.

Now repair it and save it in the same file:
- Take out every thing, person and joke the end does not need. One rule, one danger, one plan that fails, one idea that works.
- The small thing that decides the ending gets its own quiet moment. Nothing else happens in that moment.
- When my hero gets the idea, we see what they see, and we have two seconds to understand it before they do it.
- Keep the best joke and the last line. If the last line needs something you took out, find a better last line.
- 60 seconds, 110 to 130 words for the narrator, bubbles with five words at most. Count with python.

Then tell me what you took out, and what a stranger could still miss.
```

**You should now see:** The same script, simpler.

Do not skip this one. It helped every time.

It can take out the loud first moment from the recipe. If you want it back, write: "Start in the worst moment, then go back."

---

# The rules, before you build

## 6. The rules

**Where:** a NEW chat in the same folder. This is the building chat, stay in it up to number 19

**You need:** Blender on your computer. CHANGE THIS in the prompt: your hero, your world and your bad guy, three lines. No bad guy in your story? Write: none.

```text
I want to make short cartoon action clips in 3D with Blender. I am a complete beginner. You do all the work: you write the scripts and run them yourself. I only look at the pictures and tell you what I think.

My hero: [MY HERO: age, clothes, one shape and two colours nobody else has]
My world: [MY WORLD, in one sentence]
The bad guy: [MY BAD GUY: who, how big, which colour]

First find the Blender on this computer and look which version it is. Write everything for exactly that version, not for an older one. Always run Blender in the background, without a window.

These rules count for our whole talk. Save them in a file called RULES.md, with the Blender version.
1. Work only in this folder. Everything is made by you from simple shapes. No downloads without asking me first.
2. After every step, make pictures and open them and look at them yourself before you answer me. If something looks wrong, fix it first and look again.
3. For anything that moves, make a small video with 30 pictures a second, and also one sheet with pictures from it side by side, in order, with a big, clear number on every picture. Look at that sheet yourself.
4. Tests are small: 640 by 360, and ready in about half a minute.
5. Keep the look, the hero and the world in their own files and use them again in every step, so nothing changes by accident. If you change one of them, check that the older things still look right.
6. Give every picture a new number. Never overwrite an old one, also not the ugly ones.
7. If something breaks, read the error yourself and fix it.
8. Answer in short, simple words: which file I should open, what I should see in it now, and what is not right yet. Be honest.

Do not build anything yet. Check that Blender works and tell me your plan in a few lines.
```

**You should now see:** RULES.md with your Blender version, a grey test cube and a short plan. Nothing pretty yet.

---

# Step 3: the look

## 7. The look

**Where:** the building chat

```text
Make the drawn look first. We will use it for everything.
- Flat colours in three steps with hard edges: the normal colour, a darker purple-ish shadow side, and one small light streak. No soft shading, no plastic shine.
- A dark line around every shape. Thick on things close to us, thin on things far away.
- A painted sky that fits my world.
- The colours come out as strong as I name them, not grey or washed out.
- Things still throw a clean shadow on the floor. The dark lines must not block the light.
Test it on a ball, a box and a pillar in the colours of my hero. Show me one picture.
```

**You should now see:** A ball, a box and a pillar with dark lines, hard shadows and a painted sky.

---

# Step 4: the hero

## 8. The hero

**Where:** the building chat

```text
Now build my hero in this look, from simple round shapes. A big head and a small body, so you know who it is even when they are tiny on screen. The arms and legs are long enough for a really big step and a real punch.
Arms bend at the shoulder and elbow, legs at the hip and knee. The head can turn. There are no gaps or loose pieces when something bends.
Show me one picture with four of them next to each other: from the front, from the side, from behind, and crouched like after a landing from a big jump.
```

**You should now see:** Your hero four times: front, side, back, crouched.

## 9. Face and hands

**Where:** the building chat

```text
Now the face and the hands.
Face: big simple eyes that can look around, eyebrows and a small mouth. Make five faces: calm, talking, angry, surprised, and happy with closed eyes. My hero can also blink.
Hands: a real thumb and fingers with thin lines between them. Make a fist, an open hand, and a hand that points.
The face stays easy to see: no shadow falls across the eyes and nothing covers them.
Show me one close-up picture with the five faces, and one with the three hands.
```

**You should now see:** Five faces and three hands.

---

# Step 5: the world

## 10. The world

**Where:** the building chat

```text
Now build my world as a place we can use for a whole film.
In front: two places to stand with a gap between them that is too wide to walk over, and a small platform on the other side where people can stand and watch. Behind that: a middle row and a far row, so it looks deep.
Give it details: things to look at on every wall and on the floor, a few warm lights, and small marks and stains so nothing looks empty or brand new. Far things are lighter and have thin lines or none.
The hero must stand out against it.
Show me two pictures with my hero in it: one wide from high up, and one from the height of his eyes.
```

**You should now see:** Your world with your hero in it, from high up and from eye height.

## 11. The people

**Where:** the building chat

```text
Put six people of this world on the small platform. They are watching my hero.
They are real little figures with arms and legs, in the same look. Every one has another body shape, other clothes and another pose. Their colours are clearly lighter or darker than the wall behind them, so I can see each one, but quieter than my hero.
Then let them cheer for two seconds: jumping, waving and clapping, each at their own moment, never all together.
Nobody floats and nobody stands inside another one.
Show me one picture and one small video with its sheet.
```

**You should now see:** Six people who cheer, each in their own way. A picture and a 2 second video.

---

# Step 6: movement

## 12. Standing and walking

**Where:** the building chat

```text
Now bring my hero to life. First two simple things.
1. Standing and waiting, three seconds: breathing you can really see, a blink, moving the weight to the other leg, a look to the side. Never completely still.
2. Walking past the camera, three seconds. The foot on the ground stays where it is and does not slide. Arms swing against the legs. The body goes up and down a little. Loose things like hair, clothes and bags follow a moment later.
Show me both as small videos with a sheet each. Check on the sheet that the feet do not slide.
```

**You should now see:** Two short videos. The feet must not slide.

## 13. Run and jump

**Where:** the building chat

```text
Now the big moment: my hero runs to the edge, crouches, and jumps over the gap.
- The run is fast and leans forward, with big steps. Feet do not slide.
- Before the jump: down low for a short moment, then shooting up and stretching.
- In the air: one big open pose that you would put on a poster. One leg far in front, one far behind, arms wide, chest and face turned a bit to us.
- The way through the air is a real throw: fast up, slow at the top, faster and faster down. Never stopping in the air.
- Clothes and hair fly behind.
- The camera shows the whole jump from the side, moves along, and is close enough that my hero is at least a third of the picture high.
Two to three seconds. Stop just before the feet touch the other side. Show me the small video and its sheet.
```

**You should now see:** A run, a crouch, one big pose in the air.

## 14. The landing

**Where:** the building chat

```text
Now the landing, and it has to feel heavy. Start with the last half second of the jump.
- My hero is fastest when the feet touch. On the next picture: squashed down low, and staying there for a few pictures.
- On that same picture, at full size: a crown of dust around the feet, cracks in the ground, and broken pieces of that same ground flying up.
- The dust is big flat drawn clouds with torn edges, in two or three colours that you can see well against the ground. No little balls, no grey smoke. It is gone in less than a second.
- The camera shakes for three pictures and then calms down.
- The face stays free, nothing covers it. The head is never cut off at the top. After that, slowly standing up.
Show me the small video, and a sheet with every single picture from just before the touch until half a second after.
```

**You should now see:** A landing with dust, cracks and flying pieces, all on the same picture.

---

# Step 7: the hit

## 15. The bad guy and the hit

**Where:** the building chat

**No bad guy?** Skip this one. The notes under 17 and 18 say what to change there.

```text
Now build the bad guy the same way as my hero, but bigger and with a very different shape. Then make one hit between them, three seconds.
- The bad guy swings and misses. My hero ducks, pulls the arm back, and hits.
- The arm goes back slowly and forward in about three pictures.
- Lines of speed two pictures before the hit.
- On the picture where the fist touches: a big flash and a star shape at full size, and both freeze for a short moment. The bad guy's body gives way where he is hit.
- Then a ring grows, the bad guy flies back, crashes on the ground and slides. We see him land.
- The fist really touches him. Nobody goes through the other one, and nobody is cut off by the edge of the picture.
Show me one picture of the two next to each other, then the small video, and a sheet with every picture around the hit.
```

**You should now see:** First the two next to each other, then a 3 second video of the hit.

---

# Step 8: words, camera and your first little film

## 16. The speech bubble

**Where:** the building chat

**You need:** CHANGE THIS in the prompt: the sentence your hero says.

```text
Now my hero talks in a speech bubble: "[MY SENTENCE]"
- The camera is close: head and shoulders fill the left or right half of the picture.
- The bubble is white with a dark line, and thick slanted capital letters. Make all letters and signs of the alphabet now, so I can use other sentences later.
- It pops open empty in two or three pictures, then the letters come one by one, about 14 a second. The newest letter is a bit bigger and then settles.
- The tail points at the mouth, and follows the head.
- The bubble never covers the face, and always fits in the picture.
- The mouth moves while the letters come, and there is one blink.
- The full sentence stays for one second, then the bubble shrinks away quickly.
Show me the small video and its sheet.
```

**You should now see:** The bubble opens empty, then the letters come one by one.

## 17. The camera

**Where:** the building chat

```text
Now the camera. Make three small videos in my world, two seconds each:
1. A slow push toward my hero's face. The face stays sharp, the world behind is a little blurry.
2. It starts on the other side of the gap, then swings to my hero in a quarter of a second, with strong blur only during the swing, and stops softly.
3. The moment of the hit from before, frozen, while the camera goes half a circle around the two of them. I can see my hero's face from the first picture to the last, and nothing stands in between.
The camera is never completely still, and never goes through a wall or a person. The top of the head is never cut off.
Show me the three videos with a sheet each.
```

**You should now see:** Three short videos: a slow push, a fast swing, a half circle around the frozen hit.

The half circle worked well in one of our two tests.

**No bad guy?** Change line 3 before you paste it. Write "The highest moment of the jump" instead of "The moment of the hit from before", and "around my hero" instead of "around the two of them". We did not test this version.

## 18. The first little film

**Where:** the building chat

```text
Now put it all together in one little film of about 12 seconds, with everything we already made:
1. Wide: my world, the people watching, my hero small on the edge.
2. Close: my hero looks over the gap and says the line in the bubble.
3. The run and the jump.
4. The hard landing.
5. The bad guy comes, one hit, he flies away and crashes.
6. The people cheer, my hero smiles with closed eyes.
Every shot is as short as it can be, with a clean cut between them. Something moves in every picture. My hero looks the same in every shot, and always goes in the same direction across the screen. Marks like cracks stay where they were.
Make a file TEST_SHOTS.md with the number, the length and the content of every shot, and save every shot as its own video too, so we can change one without the others.
Show me the small video of the whole film and a sheet with three pictures from every shot.
```

**You should now see:** A film of about 12 seconds.

**No bad guy?** Take line 5 out before you paste it. We did not test this version.

## 19. The strict stranger

**Where:** the building chat

**You need:** The little film.

```text
Now look at the film like a strict stranger who did not make it.
Go through it shot by shot, on sheets with enough pictures to see every movement. Do not change anything yet.
Look for: feet that slide or float, bodies that go through things, faces that are covered, heads that are cut off, moments where nothing moves, jumps from one picture to the next, light or colours that change between shots, words that go too fast to read, empty spots, and anything where I would not understand what is happening.
Give me a list of the ten worst things, worst first, with the time. Then fix them, make the film again, and show me before and after next to each other for the three worst ones.
```

**You should now see:** Ten mistakes with their times, then a better film.

---

# Step 9: the voice, the long film and the sound

## 20. The shot list

**Where:** a new chat in the same folder

**You need:** SCRIPT.md.

```text
Read SCRIPT.md. Make a shot list for this 60 second cartoon and save it as SHOTS.md. I will build every shot in Blender, so write only what I can really build. The film has 30 pictures a second.

One row per shot: number, from and to in seconds, camera, who does what, narrator words, bubble, sound.

- 18 to 24 shots, no more: I have to build and draw every one. Each is 1 to 4 seconds long, short when it is exciting, longer when we have to understand something.
- One thing happens per shot, and we understand it without sound.
- Change between wide, middle and close, so two shots next to each other never look the same. Say how the camera moves, and use it for a reason.
- The small thing that decides the ending gets a clear look early, at least one full second.
- Only one bubble at a time. It stays long enough to read, and never covers a face.
- Do not change the narrator's words. He says about 2.5 words per second. If his words do not fit into their shots, move the cuts.
- Only write a sound if something in the picture makes it.

Under the table, list every place, character and thing I have to build, each only once, and which shots use it. Then check with python that there is no gap between the shots, that they end at 60 seconds, and that the narrator fits. Repair what does not fit, and tell me what you changed.
```

**You should now see:** SHOTS.md: 18 to 24 shots, and what you have to build.

## 21. The text for the voice

**Where:** the same chat

**You need:** SCRIPT.md.

```text
Read SCRIPT.md. I will record the narrator on a website that turns text into a voice. Make VOICE.txt, which I can copy and paste there.

- Only what the narrator says. No seconds, no bubbles, no headings, no notes.
- Do not change his words. But write numbers, short forms and signs the way they are spoken.
- Not one line per shot. Put sentences that belong together into paragraphs, so the voice flows, with an empty line where he should take a breath.

Check with python that every narrator word of the script is in there, in the right order. Then tell me how many characters it is, because these sites count characters, about how long it will take to say, whether I should paste it in one piece or in parts, and which words a computer voice might say wrong.
```

**You should now see:** VOICE.txt. Paste it into the voice site, and save the recording as voice.mp3 in your folder.

## 22. The real word times

**Where:** the same chat

**You need:** voice.mp3, SCRIPT.md, SHOTS.md, VOICE.txt.

```text
voice.mp3 is my finished narrator. SCRIPT.md has his words, SHOTS.md is my shot list with guessed times. Now I need the real times, so the pictures and bubbles can follow the voice.

First find out exactly when he says every word. Use the free tool faster-whisper, which runs on my own computer: no account, no website, no key. If it is not installed yet, stop and tell me what it needs, how big it is and where it goes, and wait for my yes. Listen in short pieces, because these tools sometimes invent words at the end.

If Python is missing on this computer, or if I say no to the download, install nothing and take the second way. Use the Python that comes with Blender. Find the pauses in voice.mp3, match them in order to the sentences in VOICE.txt, and spread the words inside every sentence by their length. Tell me then that these times are a good estimate and not exact.

Then:
1. Compare what the tool heard with the script. Keep the spelling from the script, and show me every word that is really different.
2. Fit the shot list to the voice. A new shot starts just before the words that belong to it, and a bubble opens in the shot it belongs to. Keep the order of the shots. No gaps, and the last picture stays about one second after the last word.
3. Where a bubble or a silent moment needs time, you may add silence between two sentences, never inside one, and never change his speed. Save that voice as voice_fitted.wav.

Save the word times of voice_fitted.wav in WORDS.json and the new list in SHOTS_FITTED.md. Then check it with python: every shot, every bubble, every word. Tell me which shots became longer or shorter than one third, because those I may have to plan again.
```

**You should now see:** First a question: may Claude download a free speech tool, about 0.5 to 1 GB? Your answer is yes. If you say no, Claude takes the times from the pauses. That is a good estimate and not exact. Then voice_fitted.wav, WORDS.json and SHOTS_FITTED.md.

## 23. The longer film

**Where:** the building chat, or a new one in the same folder

**You need:** SHOTS_FITTED.md.

```text
Now we build a longer film. SHOTS_FITTED.md is my shot list, with the length of every shot. We build it one shot after the other. Take my hero, my world and the moves we already have.

1. First read the whole list and write BUILD.md: what we already have, what is missing, and the state of every shot. Build the missing things and show me them in one picture.
2. Then build the first three shots, small: 640 by 360, 30 pictures a second, exactly as long as in the list. Save them as small/shot_01.mp4, small/shot_02.mp4 and so on. Where the list has a bubble, it stands there as long as the list says.
3. Look at your own pictures and repair what is wrong. Then stop. Show me one sheet with the beginning, the middle and the end of each of the three shots, and wait for my answer.
4. When I say yes to a shot, write "yes" behind it in BUILD.md and never change it again, also not when you change my hero or my world for another shot. Then make the next three.
5. Keep BUILD.md up to date after every shot: what is done, what is next, which command makes which shot. If this chat ends, a new one must be able to go on with only that file.

When all shots have a yes, I will ask you for the big ones: shots/shot_01.mp4 and so on, 1920 by 1080.
```

**You should now see:** Your first three shots, small. Claude waits for your answer.

Your answer after every three shots:

```text
Yes to all three. Make the next three.
```

Or, when one is wrong:

```text
Yes to shots 1 and 3. Shot 2: [WHAT IS WRONG]. Repair only shot 2, show it to me, and then make the next three.
```

In a new chat, when the old one is full:

```text
Go on where you stopped. Read RULES.md and BUILD.md first.
```

## 24. The big pictures

**Where:** the chat of number 23

**You need:** A yes for every shot.

```text
All shots have a yes. Now make the big ones: 1920 by 1080, 30 pictures a second, one video for every shot, saved as shots/shot_01.mp4, shots/shot_02.mp4 and so on, in the order of the film.
First make one full-size picture from every shot and look at it: lines not too thin or too thick, nothing cut off, the face sharp. Fix what is wrong.
Tell me how long it will take before you start. Save every picture on its own while you draw, so you can go on where you stopped if it breaks off. When a shot is finished, look into the video itself: the right size, the right number of pictures, none missing and none twice. Then you may delete its single pictures.
At the end tell me how long it really took.
```

**You should now see:** First how long it will take, then the full-size videos in the folder shots.

If this chat made more than one film, say in front which one you mean.

## 25. The sound

**Where:** a new chat in the same folder

**You need:** voice_fitted.wav, a song called music.wav or music.mp3, and a folder "sounds" with effects. Give them clear names.

```text
Put the sound of my cartoon together. voice_fitted.wav is the narrator, music.wav or music.mp3 is the music, and the folder "sounds" has effects, their names say what they are. SHOTS_FITTED.md tells you what happens when, WORDS.json when he speaks.

Make episode_sound.wav: 48 kHz, stereo, exactly as long as the shot list.

- The voice comes first: -14 LUFS, his speed and pauses stay as they are.
- The music is 20 dB quieter than the voice, the same level from start to end. If it is too short, repeat it without a hole. It fades out in the last two seconds.
- An effect is for something we see happen, and it starts in the moment it happens, not simply at the cut. A short one, like a thud, has its loudest point about 8 dB below the loudest point of the voice. A long one, like water or an engine, stays 15 dB quieter than the voice, so every word is clear. If a file is nearly silent and needs more than 20 dB to get there, do not use it, tell me. Leave out sounds that fit nothing in the picture, and tell me which sounds are missing.
- The finished mix never goes above -1 dB true peak.

Then measure the voice, the music and every effect on their own, and the finished mix. Show me one table: what I asked for, what you measured. Repair everything that is more than 1 dB off.

You cannot listen to it, so tell me the three moments I have to listen to myself.

If ffmpeg or Python is missing on this computer, use the Python and the video writer that come with Blender.
```

**You should now see:** episode_sound.wav and a table with the levels. Claude cannot hear it, so listen yourself.

## 26. One finished file

**Where:** a new chat in the same folder

**You need:** The folder shots, SHOTS_FITTED.md, episode_sound.wav.

```text
Now make the finished episode. The folder "shots" has one video for every shot, shot_01.mp4 and so on. SHOTS_FITTED.md has the order and the times, episode_sound.wav is the finished sound.

Look at every shot file first: size, pictures per second, number of pictures. Each one must be 1920 by 1080 with 30 pictures a second and as long as in the list. Look for shots where every picture comes twice, or nearly the same twice: that is a shot drawn with too few pictures. If one is wrong, do not stretch it, slow it down or repeat pictures to make it fit. Stop and tell me which shots I have to draw again, and how long they must be.

If they are all right, join them with straight cuts and the sound into episode.mp4: 1920 by 1080, 30 pictures a second, H.264, good quality, ready for YouTube.

Then check the finished file itself, not your plan: size, pictures per second, number of pictures, length of picture and sound, loudness, black pictures, and pictures that are the same or nearly the same as the one before. If a shot stands still on purpose, say which one. Show me wanted and measured in one table, and make check.jpg with one small picture from the middle of every shot, in order, with its number.

If ffmpeg or Python is missing on this computer, use the Python and the video writer that come with Blender.
```

**You should now see:** episode.mp4, or a list of shots to draw again.

To see the small film first, before number 24, put this in front:

```text
I want to see the small film first. So take the folder "small" instead of "shots", keep the size of the small videos instead of 1920 by 1080, and call the film episode_small.mp4. Everything else as written here:
```

## 27. The last check

**Where:** a NEW chat in the same folder

**You need:** episode.mp4.

```text
episode.mp4 is my finished cartoon. Before I upload it, be the strictest viewer in the world. SCRIPT.md is the story, SHOTS_FITTED.md the plan, WORDS.json the times of the words. Do not change anything, only look.

Take pictures out of the video, at least three from every shot, put them in a new folder called check, and really look at them. Also measure the whole file. Check:
- does every picture show what the plan says, in the right order?
- can I read every bubble, is it spelled right, and does it stay long enough?
- black pictures, frozen pictures, flashes, jumps, things cut off at the edge
- does the picture change when the words change?
- sound: does he say each word when WORDS.json says it? Is the music equally quiet in all his pauses? No holes, and no end that is cut off

Make a list with the second, what is wrong, how bad it is (must repair, better repair, small), and which file I have to change. Only write down what you really saw or measured. At the end tell me what you could not check, so I do it myself.
```

**You should now see:** A list of mistakes with their seconds. Repair only the worst ones.

To repair a mistake, go back to the building chat and say it in your own words. One mistake, one message. When the small shot is right, say this:

```text
Yes. Now draw only shot [NUMBER] big again, and put it in the folder shots instead of the old one.
```

Then paste number 26 again, and you have the new film. If the old episode.mp4 is still there, the new one may be called episode_new.mp4.

The last check can be wrong too. If you are not sure, say this:

```text
The last check says: [WHAT IT SAYS]. Look if that is really true. Repair it only if it is.
```
