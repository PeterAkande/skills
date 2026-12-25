---
name: launch-video
description: Make a short product launch video (under 60 seconds, no voice) with the real product on screen, sound effects on every move and a licensed song. Use when someone asks for a launch video, launch film, product teaser, promo or hype video for an app, website or startup, wants to fix the music, beat, pace or sound of one, says that one feels flat or like slides, or wants a vertical version of one for Instagram Reels, TikTok or Shorts.
---

# Launch video

You make the film and the person directs it. They judge with their eyes and ears, so get something in front of them early, change only what they ask for, and never lose a version they liked.

## Rules that matter most

1. **The real product is the hero.** Show its real screens, words and colours, on a clean background: white, or one flat colour. Do not hide it behind a 3D world, a paper craft look or a metaphor.
2. **Tell the story of the annoyance that made them build it.** Ask for it. It is better than any slogan you can invent. **On screen it is the viewer's problem: say "you", never "I" or "my".** A launch film introduces a product. Their own "I built this because" goes in the post above the film.
3. **Make a film, not slides.** The camera moves in and out, someone uses the product, and things have weight. A headline above a card, five times in a row, is a slide show.
4. **Plain words.** Each line must make sense the first time, with the sound off. If a line is clever and needs a second read, cut it.
5. **Do not compose the music.** Synthesised beds sound cheap. Finish the film with effects only, then offer real songs.
6. **Lock what is approved.** After "I love this part", that part must stay the same, frame for frame and sound for sound.
7. **Pace it for a stranger.** You and the person know every word by heart, so a scene that is too fast looks fine to both of you. Count the reading time (see section 4), then show the film to someone new.
8. **Say what you cannot check.** Unless you can really hear audio, say that you measured it, and name the seconds they should listen to. If you can hear, listen to every version before you show it.

## 1. Brief

**Ask first, and wait for the answers. Do not send a plan in the same message**, because then the film is built on a story that you made up. Ask only what you cannot find in their product, website or code. Five answers are enough:

- What annoyed you so much that you built this?
- What is the product, in one line? If the film is about one feature, ask what the whole product is, so that the film does not call the feature the product.
- What is the one thing people should remember?
- Which one to three launch videos do you love, and is it for the picture, the music or both? Get links.
- Where will it be posted? This sets the shape: 16:9 for a website, YouTube and X, 9:16 for Reels, TikTok and Shorts. For both, finish the wide film first.

The story and the reference decide how good the film gets, so do not skip over an empty one:

- **No story yet?** Ask once more, smaller: "What was the last thing that made you say: there must be a better way?"
- **No reference?** Find three recent launch films that fit, send the links, and let them pick one.
- If they tell you to go on without it, go on, and say what you assumed.
- **The real story comes after the plan?** Write the plan again around it. Do not add it as a detail.

Study the references before you design. Watch frames from the whole film. Note the length, how often the picture changes, where the camera goes close, what moves while words are read, how much of the frame is empty, the size of the type, when the music enters, and when there is silence. Take their standard, never their scenes.

## 2. Story

Write the film as a table of time, picture, **shot**, words and sound. The shot says what the camera does: close on what, moving where. Their annoyance is the spine: it opens the film, the product removes it, and the return shows it gone. Get a yes before you build. This order works:

| Part | Share of the film | Job |
| --- | --- | --- |
| Hook | 10% | Something real happens in the first second. No logo first. |
| The annoyance | 20% | Show the pain, do not describe it. |
| The turn | 5–10% | Introduce the product by name, before a third of the film is over, then say in one short line what it is. The music steps back for it. |
| The product | 45–50% | Three to five real actions, each a step deeper than the last. One short caption each. |
| The return | 5–10% | Go back to where the film started, now solved. |
| The logo | 10% | Name, one line, silence around its own sound. |

Aim for 30 to 45 seconds, and never more than 55. A longer film needs a new thing to say in every scene.

- **Find one simple picture for the annoyance, and end on the same picture, solved.** For example, a to-do list where one item opens into seven more. At the end, the same shot comes back and the item gets its tick.
- **Let the pain happen.** A tick that gets knocked off again says "stress" better than any line about stress.
- **Give each colour one meaning** and keep it: one colour for the problem, one for the product. The change of colour is then the turn.
- **Check every claim, name and number in the product or its code.** If you cannot prove it, leave it out and say so.

Pick one small object (a dot, a cursor, a card) that carries the eye from scene to scene and becomes part of the logo. It makes separate scenes feel like one film, but only when it has a job in every scene.

## 3. Style frames

Make three to five still frames of the most important moments and show them before you animate. At least two must be close-ups, not whole screens. A wrong look costs minutes here and hours after a full render. If they are unsure, show two clearly different looks, not two shades of the same one.

## 4. Build the picture

Use the video tool the person already has. If there is none, use [HyperFrames](https://hyperframes.heygen.com), which turns HTML into video, and load its own skills for the technical rules.

Read [references/motion.md](references/motion.md) before you animate. It has the camera, the hand, the moving object and motion blur, with ready code.

- **Build one scene to the end first**, the one with the most product in it. Compare a few of its frames with the reference, side by side. Go on when it holds up, because the rest of the film will look like it.
- Rebuild the product's screens from its real components, text and colours. Any data shown is a demo, so keep it true and harmless.
- **Put every time in one file** (for example `cues.json`) that both the picture and the sound read. Then a change in pace moves both together.
- Put the times on a beat grid. 120 beats a minute gives a clean half second.
- Things arrive fast and settle slowly. Only one thing asks for attention at a time.
- Keep words still long enough to read: about half a second plus 0.3 seconds a word. This includes the words in the product that the story needs, not only captions. Count from the moment the last word has landed to the moment the first one moves.
- When several things pop up together, the last one has the least time. Hold it for at least a second. If there is no time, show fewer.
- After something is typed, wait about half a second before it is sent.
- Look at single frames from the timeline while you build, and render only when they are right. In HyperFrames: `npx hyperframes snapshot --at 1.5,4,9`.
- Use 1080p and 60 frames a second for fast motion, with motion blur on fast moves.

## 5. Review the picture before any song

The first full version is a draft, so do not offer songs on it. Music makes a flat film louder, not better.

1. Measure it: `uv run scripts/check_film.py film.mp4 --against reference.mp4 --sheet frames.png`
2. Look at frames from every scene, next to the reference, with these questions:
   - Does the camera go close in every product scene, and does the framing change from scene to scene?
   - Can you read the one important thing at the size of a phone?
   - Who causes each thing that happens?
   - What moves in each hold of more than a second? Words that are being read need stillness. A finished table does not.
   - Do the turn and the logo land with the sound off?
3. Write down the three weakest moments with their seconds, and fix them. Then measure and look again.
4. Show it with effects only. Say which moments you still find weak, and ask about the picture, not about music. Go on when they are happy with the picture.

How much a film stands still does not say if it is good. Loved launch films measured from 24% to 69%. Use the list of holds only to find places to look at. What makes a film feel like slides is the same framing every time and screens that nobody uses.

## 6. Sound

Read [references/sound.md](references/sound.md) before you make any sound. In short: effects first, then real songs on the same finished picture, and the person picks.

**Do not choose songs by their title and speed.** Compare many songs with the music of the reference, so the person hears only the best three or four. They still make the final choice.

- **If you can hear audio, listen yourself.** You need no other model and no key.
- **If you cannot,** offer to let a model that can hear do it, with [scripts/listen.py](scripts/listen.py).

## 7. Check, then show

Run this on every version before you show it:

```sh
uv run scripts/check_film.py film.mp4 --sheet frames.png
```

Open `frames.png` and look at it. Then deliver the video itself, not a description of it, with:

- what changed, and at which second,
- what stayed the same,
- what you could not check,
- one question that moves the film forward.

## 8. Feedback

People describe what they feel, not the cause. Find the cause first, then change one thing.

| They say | Look for |
| --- | --- |
| "The beat jumped" or "it starts late" | Silence before the beat, or a song that starts in the middle of its first drum hit |
| "It stopped abruptly" | A fade under 2 seconds |
| "It sounds pasted on" | Music too loud, or its changes do not match the picture |
| "Sounds like a nursery rhyme" | Bells, mallets, or a tune you made yourself |
| "Too fast" | Words that leave before a stranger can read them. Measure every line, then add time only in the crowded places, or show fewer things there. Do not slow the whole film or the song |
| "This scroll or move is too fast" | Its top speed, not only its duration |
| "Now it is too slow" | Your step was too big. Halve every change you just made |
| "It feels flat", "like slides" or "not as good as the other one" | No close-ups, the same framing every time, screens that nobody uses. Fix the picture, not the sound |
| "Confusing" | A clever line, or two things moving at once |
| "Too much" | Effects that hide the product. Take things away |
| "I don't like any of them" | Do not send another batch of guesses. Ask for one song or film whose music or look they love, and compare with it. Also check your mix: loud effects can spoil a good song |
| "It is like me telling the story" | "I" and "my" on screen, or a product that is introduced too late |

- When three rounds in a row are about one small thing, such as one sound, stop and look at the whole film again. The small thing is often not the real problem.
- When they like something, write it down with the exact version.
- Give each version a new file name. Never overwrite the last one, because they may want it back.
- After a change, compare the approved parts with the older version to prove that they did not move.
- When you slow one scene, everything after it moves later. Move the sound with it, then check the quiet moment before the beat again: a longer hold can open a gap there.
- When a comment comes from one viewer, ask which part they missed. To test a new version, do not say what changed. Ask what the product does.
- When they ask which one you prefer, choose one and say why.

## 9. Phone version and posting

Read [references/phone.md](references/phone.md) when the film goes to Instagram, TikTok or Shorts, or when they ask what to post and where. In short: lay every scene out again for a tall screen, keep the same times and sound, and stay clear of the buttons of the apps.

## 10. Finish

- Keep the final film, a version with effects only, the project, the song and the exact commands that rebuild it, including how to get the tools they need. Nothing may depend on a temporary folder.
- Write the music credit line, ready to paste.
- Make a small copy for the website (about 5 to 8 MB) and a still image to show while it loads.
- Offer to tidy up. List what will go and what stays, and move files to the Trash instead of deleting them.
- Do not promise views. Many people first see it with the sound off, so the first two seconds and the captions matter more than the song.
