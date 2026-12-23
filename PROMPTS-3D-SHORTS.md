# All the prompts from the Shorts video, word for word

## Before you start

1. Claude. You need the Claude app on your computer and a paid plan. Pro is the cheapest one that comes with Claude Code, and that is what sits behind the Code tab. The free plan does not have it.
2. Blender. Free, from blender.org. Install it and leave it closed. I never clicked anything in it.
3. A folder. Make a new, empty folder. In the Code tab, click the folder button under the message box, choose "Open a folder" and pick yours.
4. Permission. In the Manual setting Claude asks before it changes a file or runs a command, and drawing a picture is a command. So expect a question now and then. "Accept edits" asks less about files.
5. The voice, in ElevenLabs. Open Text to Speech, paste your script into the big box, pick a voice under "Voice" and click "Generate speech". The little arrow button downloads it. Call it voice.mp3 and put it in your folder. Starter is the first plan with a commercial licence.

## Three things the video doesn't explain

**How does Claude find Blender?** You don't connect anything and you don't open it. Claude writes a small program and runs Blender with it, without a window. I told my Claude where Blender was before the first message (I used Blender's code version, called bpy). With the normal app on a Mac it is here: /Applications/Blender.app/Contents/MacOS/Blender. If Claude can't find it, send it that line.

**Where do I get a song?** In YouTube Studio, click "Audio library" in the left menu, or go to youtube.com/audiolibrary. It's free music you can use in your videos, and you can filter it by mood and length. Mine came from Epidemic Sound, which is paid. Call the file music.wav and put it in your folder.

**How do I get the second of every word?** Put voice.mp3 in your folder and ask Claude for it. Mine used a speech recognition program for that, and saved the times in voice_words.json and voice_sentences.json. My messages 5 and 6 need those two files.

## The prompts

They went into the Code tab of the Claude app, in an empty folder with nothing else in it. Swap in your own place, your own two colours and your own character.

## The script (a normal chat)

```
I want to make a one minute 3D Short about the houses in the Netherlands that float when the river floods. Don't give me a list of facts. Give me a chain. The viewer builds the house, every fix causes the next problem, and all of it happens in one place. Write one line for the problem and one for the fix, and tell me what we see on screen for each. Mark every fact you're not sure about, so I can check it.
```

**What Claude told me to check before I record** (its own words, under the script)

1. The Maasbommel houses really use a hollow concrete box, and it rests on a base on dry land in normal times.
2. The number of poles per house. I recall neighbouring houses being joined in pairs and sharing poles. If so, your single house is a simplification.
3. How the house is attached to the poles. I'm confident it slides, but "rings" is my word for it.
4. Which lines are flexible: water, electricity, sewage, perhaps gas.
5. What the box lands on, and whether the poles alone line it up.
6. Extra details, only if you want them in the script: finished around 2005, about 32 of these houses plus some that always float, able to rise about 5.5 metres, and first properly tested by high water in 2011. I'm least sure of the 2011 one.

(The list of problems and fixes is not the text you read out. The finished text, sentence by sentence, stands inside message 4 of Short 1 below. That is what goes into ElevenLabs.)

## The rules that go in with the first message

```
Stay inside this folder.
Build everything yourself, with no downloads.
Look at every picture before you show it to me.
Write down every mistake.
```

## My style card (a text file in the folder)

```
My style card
- My two colours: dark blue and warm orange. The most important thing in the scene wears them.
- My character: the little builder in the yellow raincoat, brown hair, green boots, no helmet. He is a bit too big on purpose, so you find him on a phone. His script is in builder.py.
- The look: a small handmade model that you want to touch. Real materials, soft daylight.
- One place, one camera from high up at an angle, 1080 by 1920, standing up.
```

## Short 1: the floating house

### 1. Grey blocks

```
I want to make a YouTube Short in 3D with Blender, standing up, 1080 by 1920. It's about a house in the Netherlands that floats when the river floods.

Start with simple grey blocks only, no colours yet. One place: a river, the land next to it, a street, and a house standing on a hollow concrete box in the ground, with two thick steel poles beside it. We look down on it from high up, at an angle.

The house has to be able to go up and down later when the water rises, so build it in separate parts with clear names. Show me one picture.
```

(What we learned from this one: the size stood in the message and Claude still planted the grass for a picture lying on its side. So add: Check that everything you make fits a picture that stands up, 1080 by 1920.)

### 2. Materials and light

```
Good, the place is right. Now give everything real materials and soft daylight. It should look like a small handmade model that you want to touch.

The house is painted wood, dark blue with a warm orange door and lit windows. The box is rough concrete, the poles are steel, the street is brick, the land is grass. The river must look like real water that moves, and you can see a little way into it.

Add a small builder who lives there: simple and friendly, with a yellow raincoat and no helmet. He must be easy to see on a phone.

Keep the camera and all the names. Show me one picture, then the same place with the water up and the house floating.
```

### 3. Movement, and faster pictures

```
I love it. Now make it move.

One picture takes about a minute, and a Short needs around two thousand of them. Find a way to make each picture in two or three seconds, and keep the look as close as you can. Put the slow one and the fast one side by side so I can judge.

Then show me the river coming up and the house lifting off the ground, as a small five second video. The water has to rise like a real flood, and the house has to feel heavy.
```

### 4. One picture for every sentence

```
Yes, that feels heavy. Real full size for the final one, small size for tests.

One change first. A real flood isn't clear water, it's brown and full of mud. Make it cloudy enough that I can't see the street under it. I think that also hides the shimmer.

Now the whole Short. Here's the script:

"This house is about to float away, and that's the plan. You live right next to a river that floods, so instead of a cellar, you pour a hollow concrete box and put your house on top. It works like a boat. But bricks are too heavy, so you build the house out of wood. Now the river comes up, and the whole house lifts off the ground. Great, until the current grabs it and your kitchen leaves without you. So you slide the house onto two thick steel poles. Now it can only go up and down. But your pipes are still stuck in the ground, and as the house climbs, they snap. You swap them for bendy ones that come up with you. Next problem, the water's gone, but your box is stuck in the mud. So you leave a gap all the way around it, and it settles back into the same spot. One thing left. You're eighteen feet up, and the street is a river. So you tie a little boat to the front door. There are thirty-two of these houses in the Netherlands. In 2011 the river really came, and they really floated. And when it went home, so did they."

It's one shot from start to end, no cuts. The camera only moves closer or further away, slowly, when there's something small to see. Every sentence has to change something in the scene, right when I say it: the box gets poured, the bricks swap to wood, the house floats off without the poles, the pipes snap, the bendy ones come in, the box gets stuck in the mud, the gap appears, the little boat gets tied to the door.

Don't make the video yet. First make one small picture for every sentence and put them next to each other on one sheet, with the sentence under each picture. I want to understand the story with the sound off.
```

(The voice is an AI voice from ElevenLabs. This message names two files, voice_sentences.json and voice_words.json: the second of every sentence and every word in the voice. How to get them is at the top, under "How do I get the second of every word?".)

### 5. Changes, and the voice

```
I get the whole story without sound, so this works. The muddy water looks so much better. And yes, I like that the house flies in like a hand moves the model.

Three things to change:

1. In 3 and 4 that round brown pool looks like a chocolate cake. Make it a glass tank with clear water, so I can see the concrete box floating under the house. With the bricks it sinks deep, with wood it comes up.
2. In the flood pictures there's a lot of empty brown water at the top and the house is small. Come closer, so the house fills more of the picture. On a phone it has to be big.
3. In 13 nothing really happens. Let the builder look up at the sign, like he's thinking oh no.

I recorded the voice. It's voice.mp3 in your folder, 64.9 seconds, and voice_sentences.json and voice_words.json tell you the second of every sentence and every word. Use the real seconds now. Every change has to land on its word, like the pipes on "snap".

Then make me a small test video of the whole Short with the voice on it. It doesn't have to be smooth yet, eight pictures a second is enough. Watch it yourself first, picture after picture, and fix what jumps.
```

(music.wav is your own song: put it in the folder first. voice.mp3 is the file you downloaded from ElevenLabs.)

### 6. The real video

```
Yes, that's my story, and the glass tank finally makes sense. Two small things first. From second five to seven I only see an empty hole, so let the truck drive in right away. And let the water go down a bit slower every time, it shouldn't look like someone pulled the plug.

Then make the real one:

1. Full size, 1080 by 1920, 30 pictures a second.
2. Captions: one or two words at a time, big and white, in the lower part of the picture, each one exactly when I say it. Take the seconds from voice_words.json. The important word of the sentence gets my warm orange. Nothing important in the scene may be hidden behind them, and keep them away from the very bottom, because YouTube puts its own buttons there.
3. Sounds: a splash when it splashes and a snap when the pipes snap. Make both sounds yourself, no downloads, and save them as splash.wav and snap.wav too.
4. The music is music.wav in your folder. Keep it quiet under my voice, and let it fade out at the end.

Then put the pictures, the voice, the captions and the sounds into one video, standing up, ready to upload. Call it final.mp4. Watch the finished video yourself, picture after picture, and fix what you find before you show it to me.
```

## Short 2: the arrow in the desert

### 1. Grey blocks

```
Read style_card.md first. It's my style, and builder.py is my character.

I want to make a YouTube Short in 3D with Blender, standing up, 1080 by 1920. Check that everything you build uses that size. It's about the giant concrete arrows in the American desert that showed airmail pilots the way in the 1920s.

Start with simple grey blocks only, no colours yet. One place: flat desert with low hills far away, a seventy foot concrete arrow on the ground, a steel tower standing on the arrow, a small shed at its tail, and a mail plane in the air. We look down on it from high up, at an angle.

The tower, the shed, the light and the plane have to come and go later, so build them in separate parts with clear names. Show me one picture.
```

### 2. Materials and light

```
Good, the place is right. Now give everything real materials and warm daylight. It should look like a small handmade model that you want to touch, the same look as my style card.

The arrow is rough concrete with yellow paint that's a bit worn. The tower is steel, the shed is dark blue painted wood with a warm orange door and a number on the roof, the plane is dark blue with orange wings. The land is real desert: sand, small stones, dry bushes, a few cracks.

Add my little builder from builder.py. In this one he's the man who looks after the light. He must be easy to see on a phone.

Keep the camera and all the names. Show me one picture by day, then the same place at night with the big light on and its beam in the air.
```

### 3. Movement, and faster pictures

```
I love it. Now make it move.

First the time. A Short needs around two thousand pictures, so find a way to make each picture in two or three seconds, and keep the look as close as you can. Put the slow one and the fast one side by side so I can judge.

Then show me the plane flying over the arrow while the sun goes down, and the big light coming on and starting to turn, as a small five second video. The plane has to fly like an old one, a little shaky, not like a toy on a string.
```

### 4. One picture for every sentence

```
Yes, the fast one is good enough, I can't tell them apart. Real full size for the final one, small size for tests.

One change first. At night the plane is too dark, I lose it. Give it a small warm light so I can follow it on a phone. And let it fly over the arrow, not behind the tower.

Now the whole Short. Here's the script:

"There's a seventy foot arrow in the desert, and it's pointing at nothing. It's the 1920s, and you fly the mail across America. You've got no radio to guide you, so you look out of the window and hope. So somebody pours a giant concrete arrow on the ground and paints it yellow. You follow it, and a few miles later there's the next one. Works great, until the sun goes down. So they put a steel tower on the arrow, fifty-one feet tall, with a spinning light on top. But there's no power out here. So they build a little shed next to it, with a generator inside. Now you can see the light, but you can't tell which one it is. So every tower blinks its own letter in Morse code. Soon there's a line of lights from New York to San Francisco, and the mail flies all night. Then planes get radio, and nobody looks down anymore. War comes, and the towers are melted down for metal. But nobody wants to carry away a seventy foot piece of concrete. So the arrows are still out there, pointing at a light that's gone."

It's one shot from start to end, no cuts. The camera only moves closer or further away, slowly, when there's something small to see. Every sentence has to change something in the scene, right when I say it: the arrow gets poured, then painted yellow, the next arrow shows up far away, the sun goes down, the tower comes in, the shed comes in, the lamp blinks its letter, the line of lights goes on all the way to the hills, the towers go away, and at the end only the arrow is left.

Don't make the video yet. First make one small picture for every sentence and put them next to each other on one sheet, with the sentence under each picture. I want to understand the story with the sound off.
```

(The voice is an AI voice from ElevenLabs. This message names two files, voice_sentences.json and voice_words.json: the second of every sentence and every word in the voice. How to get them is at the top, under "How do I get the second of every word?".)

### 5. Changes, and the voice

```
I get the whole story without sound, and I love that the letters blink over the towers.

Two things to change:

1. In 2 and 3 I want to feel that he's lost. Bring the plane closer, so it's big on a phone.
2. In 14 the tower should really melt or fall apart, not just get shorter and orange.

I recorded the voice. It's voice.mp3 in your folder, and voice_sentences.json and voice_words.json tell you the second of every sentence and every word. Use the real seconds now. Every change has to land on its word, like the sunset on "down".

Then make me a small test video of the whole Short with the voice on it. It doesn't have to be smooth yet, eight pictures a second is enough. Watch it yourself first, picture after picture, and fix what jumps.
```

(music.wav is your own song: put it in the folder first. voice.mp3 is the file you downloaded from ElevenLabs.)

### 6. The real video

```
Yes, that's the story. Now make the real one.

1. Full size, 1080 by 1920, 30 pictures a second.
2. Captions: one or two words at a time, big and white, in the lower part of the picture, each one exactly when I say it. Take the seconds from voice_words.json. The important word of the sentence gets my warm orange. Nothing important in the scene may be hidden behind them, and keep them away from the very bottom, because YouTube puts its own buttons there.
3. Sounds: the engine of the plane when it flies past, and a click when the light goes on. Make both sounds yourself, no downloads, and save them as plane.wav and click.wav too.
4. The music is music.wav in your folder. Keep it quiet under my voice, and let it fade out at the end.

Then put the pictures, the voice, the captions and the sounds into one video, standing up, ready to upload. Call it final.mp4. Watch the finished video yourself, picture after picture, and fix what you find before you show it to me.
```
