# 3D documentaries with Claude: the two files and every prompt

Hi, I'm Bubo. This page goes with my video "How I Make NON-GENERIC 3D Documentaries Using Claude (Full Tutorial)". Everything here is free.

Start with these two files. They are the ones from the video:

- **rules.md**: how we work, step by step, and the three places where Claude stops and asks you.
- **used.md**: the list of everything your next video may not repeat. It's empty, so you fill it with your own videos.

And these help you follow along:

- **PROMPTS.md**: every prompt from the video, word for word, in order.
- **STEPS.md**: the whole video as a list, so you can work through it.
- **skill/3d-explainer**: an extra that isn't in the video. It gives Claude working Blender code for a microwave that you can cut open, and small tools for moving light lines, labels and numbers.

## What you need

- A computer. This doesn't work on a phone.
- The Claude app. You need the tab that says Code, and that tab needs a paid plan. Pro was the cheapest one that had it when I made this.
- Blender. It's free, and Claude can set it up for you. It may also ask to install Python and ffmpeg. Both are free.

You don't need to know Blender, and you don't write any code yourself.

## How to get the files

You don't need a GitHub account for this.

1. On this page, click the green button that says **Code**.
2. Click **Download ZIP**.
3. Open the ZIP file you just downloaded. You get a folder with everything in it.

## How to start

1. Make an empty folder and call it `studio`.
2. Put `rules.md` and `used.md` in it.
3. Open the Claude app, click the tab that says **Code**, and open the `studio` folder in there.
4. Type this:

   ```
   Set up Blender in this folder, then make me a picture of a grey cube.
   ```

5. Claude asks before it runs something. Read what it wants, and allow it if it makes sense to you.

If you can see a grey cube, everything works. If you get an error, paste it back in and ask Claude to fix it. Then go on with STEPS.md.

## The extra: how to add the skill

A skill is a folder with instructions that Claude reads when it needs them.

1. Copy the folder `3d-explainer` (it's inside the folder `skill`) into your `studio` folder.
2. Type this in the Code tab:

   ```
   Install the skill in the folder 3d-explainer for this project.
   ```

3. Start a new chat in the same folder and try it:

   ```
   Use the 3d-explainer skill. Make one still picture of the microwave, cut open.
   ```

The microwave is there so you can learn how it's built. Please don't make the same microwave video again. That's the mistake I made, and the reason why used.md exists.

## What it can't do

- It takes time. My microwave video took 46 different shots and a lot of sending things back.
- Rendering is slow. One shot of 4 seconds takes about 3 to 5 minutes on a fast computer, and longer on an older laptop.
- Claude makes mistakes and doesn't always notice them. You have to look at every picture yourself. That's why it stops three times.
- The models in the skill are simple on purpose.
- I can't promise you what YouTube decides about your channel, and nobody else can either.

Only use other people's videos to study them. Don't put their pictures, music or words in yours.

## Can I use this?

Yes. Use the texts and prompts for your own videos and change them as much as you like. The skill has an MIT licence, and you'll find it in its folder.
