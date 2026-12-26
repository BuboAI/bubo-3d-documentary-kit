# The eleven messages

These are the messages from the video "How I Make Viral Documentaries Using Only Claude Opus 5.6 (Full Workflow)", word for word, in order. The example asks who comes after Xi Jinping. Change the parts that are about him to your own question.

**You need:** the Claude app on a Mac or a Windows computer with a paid plan, one empty folder, and an AI voice. In the app, click Code, pick Local, open your folder, choose Opus 5.6 and set the mode to Auto.

## 1. Get your computer ready

First chat. Put your own title where it says Who Comes After Xi Jinping.

```text
Check if this computer can turn a web page into a video. You'll need Node, ffmpeg, Blender and a browser you can control. Install what's missing and explain each step. If you need my password or a click from me, stop and tell me exactly what to do. Then make a three second title card that says Who Comes After Xi Jinping, and save it as test.mp4.
```

When it is done, click test.mp4. If your title moves, you are ready.

## 2. Get the facts

Same chat. Change the title and the half sentence "from his childhood to how he got to the top, the people he removed, and what happens next" to fit your question. On the $20 plan, ask for a one minute documentary first.

```text
I'm making a four minute documentary called Who Comes After Xi Jinping. Search the web and collect the facts I need, from his childhood to how he got to the top, the people he removed, and what happens next. Put them in facts.md as a table with the fact, the date and two links. The two links must not repeat the same news report. If you only find one good source, mark it. If people disagree about it, mark that too.
```

## 3. Write the script

Same chat. For one minute, ask for about 150 words.

```text
Read facts.md and write the narration in script.md, about six hundred words. Open on one dated scene, ask one question, go back to his childhood, and end on the question. Write it the way a person tells it out loud, and mix short and long sentences. Only use facts from the table. If a fact rests on one source, say who says so. Put only the words he says in script.md, no headings.
```

## 4. Check the script

NEW chat, same folder.

```text
You didn't write script.md. Check every line against facts.md, then open web pages for every age, date and order of events. Give me the old line, the new line and the link. If the table is wrong too, tell me. Put it in review.md and don't change the script yet.
```

Read review.md yourself.

## 4b. Make the changes

Same chat as message 4. Then tell it what else you would change, in your own words.

```text
Make all the changes in review.md in script.md, and fix facts.md too.
```

Now make the voice: copy everything in script.md, paste it into Text to Speech in ElevenLabs, pick a calm voice, download it, put it in your folder and call it voice.

## 5. Time the voice

NEW chat, same folder. Stay in this chat until message 10.

```text
voice.mp3 is the narration of script.md. Find the second each sentence starts and ends, with two decimals, and save it in times.json with the text of each sentence.
```

## 6. Find the photos

Same chat. For one minute, four or five photos are enough.

```text
Find real photos we're allowed to use for this script, about fifteen. Only free licences. Save them in a folder called pictures, and write the licence, the credit, the place and the year of each one in credits.md. Download them slowly, one at a time. If you're not sure who owns one, leave it out and tell me. Never make up a picture of a real person.
```

## 7. Write down the look

Same chat. Change the look to your own.

```text
Write look.md, one page. Near black background, white text, red only for danger. One grey wall of framed portraits that comes back and grows. One dark map for every place. A date card to open each chapter. Every photo shows its place and year. Never more than one short text on screen.
```

## 8. Build one scene

Same chat. Put your strongest line where the brackets are.

```text
Read look.md, script.md and times.json. Build only the scene for this line: [the strongest line of script.md]. Make it a real 3D scene and save it as scene1.mp4 with the voice under it. Something has to change on the exact word that matters. Then look at twelve frames in a row, fix what looks worst, and look again.
```

Click scene1.mp4 and play it. Say what you see that you do not like, in normal words, until you love it.

## 9. Build the film

Same chat. Check that the mode says Auto and that the computer stays awake.

```text
scene1.mp4 is the scene I like. Read look.md, times.json and credits.md, and build the rest of the documentary the same way, one scene at a time, in the order of the script. Use only photos from the pictures folder. If there's no photo of someone, use a frame with their name. Then join everything into draft.mp4, 1920 by 1080, with voice.mp3 under it. Keep a log.md of what's finished, so you can carry on if we have to stop.
```

If you hit your limit, wait until it resets, open the same chat and type: carry on from log.md

## 10. Check the film

NEW chat, same folder.

```text
You didn't make draft.mp4. Take a still for every sentence in script.md and look at each one large, next to the sentence. Where something moves, look at a row of frames. Check names, dates and numbers against facts.md. Write notes.md, worst first, twenty at most, with the second, what you see, and what it should be. Then fix the five worst and join it again as draft2.mp4.
```

The other notes stay in notes.md. Ask for the ones that bother you, and tell it to save over draft2.mp4. Then get a dark, slow track that is longer than your film. The YouTube Audio Library is free, you find it in YouTube Studio on the left. Put it in your folder and call it music.

## 11. Add the music

Same chat as message 10.

```text
Put music.mp3 under draft2.mp4, very quiet, about 20 decibels below the voice. Fade it out at the end and save it as final.mp4.
```

Watch final.mp4 once on your phone. Then copy the photo credits from credits.md into your description, and say that you cropped the photos and made them black and white, if you did.

## Stuck?

Write the time in the video where it happened in the comments.
