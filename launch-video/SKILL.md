---
name: launch-video
description: Make a short product launch video (under 60 seconds, no voice) with the real product on screen, sound effects on every move and a licensed song. Use when someone asks for a launch video, launch film, product teaser, promo or hype video for an app, website or startup, or wants to fix the music, beat, pace or sound of one.
---

# Launch video

You make the film and the person directs it. They judge with their eyes and ears, so get something in front of them early, change only what they ask for, and never lose a version they liked.

## Rules that matter most

1. **The real product is the hero.** Show its real screens, words and colours, on a clean background. Do not hide it behind a 3D world, a paper craft look or a metaphor.
2. **Tell the story of the annoyance that made them build it.** Ask for it. It is better than any slogan you can invent.
3. **Plain words.** Each line must make sense the first time, with the sound off. If a line is clever and needs a second read, cut it.
4. **Do not compose the music.** Synthesised beds sound cheap. Finish the film with effects only, then offer real songs.
5. **Lock what is approved.** After "I love this part", that part must stay the same, frame for frame and sound for sound.
6. **Say what you cannot check.** Unless you can really hear audio, say that you measured it, and name the seconds they should listen to.

## 1. Brief

Ask only what you cannot find in their product, website or code. Four answers are enough:

- What annoyed you so much that you built this?
- What is the one thing people should remember?
- Which one to three launch videos do you love? Get links.
- Where will it be posted? This sets the shape: 16:9 for a website, YouTube and X, 9:16 for Reels, TikTok and Shorts.

Study the references before you design. Note the length, how often the picture changes, how much of the frame is empty, the size of the type, when the music enters, and when there is silence. Take their standard, never their scenes.

## 2. Story

Write the film as a table of time, picture, words and sound. Get a yes before you build. This order works:

| Part | Share of the film | Job |
| --- | --- | --- |
| Hook | 10% | Something real happens in the first second. No logo first. |
| The annoyance | 20% | Show the pain, do not describe it. |
| The turn | 5–10% | One short line that says what the product does. The music goes quiet for it. |
| The product | 45–50% | Three to five real actions, each a step deeper than the last. One short caption each. |
| The return | 5–10% | Go back to where the film started, now solved. |
| The logo | 10% | Name, one line, silence around its own sound. |

Aim for 30 to 45 seconds. Pick one small object (a dot, a cursor, a card) that carries the eye from scene to scene and becomes part of the logo. It makes separate scenes feel like one film.

## 3. Style frames

Make three to five still frames of the most important moments and show them before you animate. A wrong look costs minutes here and hours after a full render. If they are unsure, show two clearly different looks, not two shades of the same one.

## 4. Build the picture

Use the video tool the person already has. If there is none, use [HyperFrames](https://hyperframes.heygen.com), which turns HTML into video, and load its own skills for the technical rules.

- Rebuild the product's screens from its real components, text and colours. Any data shown is a demo, so keep it true and harmless.
- **Put every time in one file** (for example `cues.json`) that both the picture and the sound read. Then a change in pace moves both together.
- Put the times on a beat grid. 120 beats a minute gives a clean half second.
- Things arrive fast and settle slowly. Only one thing asks for attention at a time.
- Keep a caption still long enough to read: about half a second plus 0.3 seconds a word.
- Use 1080p and 60 frames a second for fast motion, with motion blur on fast moves.
- Look at frames from every scene yourself before you show the film.

## 5. Sound

Read [references/sound.md](references/sound.md) before you make any sound. In short: effects first, then 6 to 12 real songs on the same finished picture, and the person picks.

## 6. Check, then show

Run this on every version before you show it:

```sh
uv run scripts/check_film.py film.mp4 --sheet frames.png
```

Open `frames.png` and look at it. Then deliver the video itself, not a description of it, with:

- what changed, and at which second,
- what stayed the same,
- what you could not check,
- one question that moves the film forward.

## 7. Feedback

People describe what they feel, not the cause. Find the cause first, then change one thing.

| They say | Look for |
| --- | --- |
| "The beat jumped" or "it starts late" | Silence before the beat, or a song that starts in the middle of its first drum hit |
| "It stopped abruptly" | A fade under 2 seconds |
| "It sounds pasted on" | Music too loud, or its changes do not match the picture |
| "Sounds like a nursery rhyme" | Bells, mallets, or a tune you made yourself |
| "Too fast" or "too slow" | Top speed, not only duration. If one version is too fast and the next too slow, go halfway |
| "Confusing" | A clever line, or two things moving at once |
| "Too much" | Effects that hide the product. Take things away |
| "I don't like any of them" | Your options were too similar. Ask for a reference again |

- When they like something, write it down with the exact version.
- Give each version a new file name. Never overwrite the last one, because they may want it back.
- After a change, compare the approved parts with the older version to prove that they did not move.
- When you slow one scene, everything after it moves later. Move the sound with it.
- When they ask which one you prefer, choose one and say why.

## 8. Finish

- Keep the final film, a version with effects only, the project, the song and the exact commands that rebuild it.
- Write the music credit line, ready to paste.
- Make a small copy for the website (about 5 to 8 MB) and a still image to show while it loads.
- Offer to tidy up. List what will go and what stays, and move files to the Trash instead of deleting them.
- Do not promise views. Many people first see it with the sound off, so the first two seconds and the captions matter more than the song.
