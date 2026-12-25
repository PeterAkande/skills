# Phone version and posting

## Make the 9:16 film

Finish and approve the wide film first. Then make a second project from it, 1080 × 1920.

- **Do not crop, and do not put the wide film in the middle of a tall frame.** Lay every scene out again.
- **Keep the same times file.** The sound, the song and the beat then carry over without changes.
- **Caption at the top, product below it**, in the same two places in every scene. Captions can be about a third bigger than in the wide film.
- **Make the product narrower, not smaller.** Set its width to that of a phone and let the text wrap. Hide small labels and keep their icons. Text in the product should be about 28 px or more.
- **Break big lines into two rows**, and lift the text off the centre, because the lower third is covered.
- **Check what passes behind a caption.** A tall page often slides under it. Fade in a white panel behind the words before they arrive.
- **Close-ups cut words off at the sides.** Zoom until the line fills the width, and no more.
- **Side by side does not fit.** Pan from one thing to the other, and leave the edge of the first in view.

### Keep clear of the buttons

Both apps put their own text and buttons on the film. The numbers change and differ between guides, so treat these as a start and look at a draft on a real phone.

| Part of a 1080 × 1920 frame | Keep free of words and actions |
| --- | --- |
| Top | About 250 px |
| Bottom | About 460 px. Ads need about 670 px |
| Right, below the middle | About 140 px |
| Left | About 65 px |

```sh
uv run scripts/check_film.py film-vertical.mp4 --sheet frames.png --phone
```

This shades the covered parts red on every frame. Nothing that the story needs may be in the red.

### Sound and cover

- Raise the sound for small speakers: `add_music.py ... --louder 3`.
- Save a cover image from the line that says what the product does. The profile grid cuts off the top and bottom, so keep the words in the middle.

## What to post where

| Place | Film |
| --- | --- |
| Instagram Reels, TikTok, YouTube Shorts | 9:16 |
| X, LinkedIn, YouTube, the website | 16:9 |

- Upload the file to each app. Do not post a copy that carries the mark of another app.
- Keep the film's own sound. A trending song on top hides the effects and the beat.
- Write the text around the annoyance, in the person's own words. This is the place for "I": "I was building an app, and the billing took over." The first line must work alone, because the rest is folded away. Offer one text for each place, not one for all.
- Keep the text short on Reels and TikTok, so that it covers less of the film.
- Add the music credit line where the licence asks for it. On X it can go in the first reply, with the link.
- Do not invent numbers, users or claims.
