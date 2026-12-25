# Sound

Good launch films sound expensive because the effects touch the picture and the music leaves room for them.

## Effects first

- Give every visible action one short sound on the exact frame: click, key tap, knock, soft whoosh.
- Use recorded effects where you can. Dry and short is better than big and long.
- Use deep impacts two or three times in the whole film: the turn, and the logo. If they dislike a boom there, change the kind of sound (a click, a soft chord, a breath of air), not only its volume.
- Give the logo its own sound, and let it play alone.
- Leave some near-silence. If everything is loud, nothing lands.
- Finish this version and get a yes on the picture before you add music. It is also the master for every song version.

## Choose songs

1. Ask for one film or song whose **music** they love. The reference for the picture can be the wrong one for the sound.
2. Collect many songs with clear licences: 30 or more if you can compare them by ear, else 6 to 12 that are clearly different in speed, mood and instruments.
3. No singing, unless they want it. Words in a song fight the captions.
4. Compare them with the reference (see below), and keep the best three or four.
5. Put each one on the same finished picture and number the files. The picture is copied and not rendered again, so each version takes seconds.
6. Let the person choose. Say which one you would take, and why.

### Listen before they do

**If you can hear audio, do this yourself**, with no other service and no key. Listen to the reference first, then to each song, then to the finished mix. Listen for the style, the quality, bad cuts, the ending, and whether the music or the effects are too loud. To be sure that you really hear it, name the speed of a song and compare it with `find_beat.py`.

**If you cannot hear**, let another model listen. You need a service with a model that takes audio, for example Gemini, and a key. **The sound is sent to that service, so ask the person first**, and take the key through a private field or a file, never in the chat.

```sh
uv run scripts/listen.py --url https://SERVICE/v1 --model MODEL --key-file key.txt rank reference.mp4 songs/*.mp3
uv run scripts/listen.py --url https://SERVICE/v1 --model MODEL --key-file key.txt review film-song.mp4
```

- **Test the model first.** Ask it for the speed of a song that you measured with `find_beat.py`. Some models accept audio and then guess.
- `rank` hides a second part of the reference between the songs. If that part does not come out near the top, do not trust the ranking.
- **Do not tell it what you hope or fear.** "The client rejected this" makes it find faults. `review` is a blind test.
- Take a second model for a second opinion, and act on what both say. Trust its words about style and faults, but use your own measurements for times.
- It is good at filtering. It does not have the person's taste.

Safe places to look are archive.org, incompetech.com, Mixkit and the Pixabay library. Read the licence of each song on its own page. Write down the title, artist, licence and link at once. "NC" licences are not for a product launch. "ND" licences do not allow a cut to fit a film. Do not get around a login, a payment or a human check: ask the person, or pick another song.

## Fit the song to the film

Find where the beat of the song really enters. A guess is not good enough: 0.15 seconds late cuts into the first drum hit, and people hear it as a jump.

```sh
uv run scripts/find_beat.py song.mp3
```

Then put it under the film. `--beat-in` is a second of the song. All other times are seconds of the film.

```sh
uv run scripts/add_music.py film-effects.mp4 song.mp3 film-song.mp4 \
  --beat-in 21.85 --at 14.4 --hush 9.7 13.9 --lead 0.6 --fade 37.4 39
```

| Moment | What works |
| --- | --- |
| Opening | The quiet start of the song, under the annoyance |
| Before the turn line | `--hush`: fade out over about 4 seconds, not under 1 |
| During the turn line | Only the effects, or the same song soft and muffled |
| After the line | `--at`: the beat lands when the line is finished, never while it still moves, and at most half a second later |
| Just before the beat | `--lead`: the song's own drum fill rises into it, so there is no dead gap. Start with 0.5, and make sure that it does not begin in the middle of a hit |
| The product | Full song, dipping a little under each effect |
| Before the logo | The last hit of the song on the last action, or `--fade`. The song is gone just before the logo sound |

### Make the song end, not fade

A fade says "we ran out of film". It is stronger when the last hit of the song lands on the last action, such as the final tick or click, just before the logo. `find_beat.py` prints the speed and the last hits of a song. `fit_song.py` takes whole beats out of the middle, so that the start and the end both fit:

```sh
uv run scripts/fit_song.py song.mp3 fitted.wav --bpm 119 --beat-in 59.2 --last-hit 91.48 --at 18 --end 46 --soft 8.5
uv run scripts/add_music.py film-effects.mp4 fitted.wav film-song.mp4 --beat-in 18 --at 18 --fade 47.1 47.9
```

- `--soft 8.5` keeps the song under the turn, quiet and muffled as if from the next room, and it opens up with the beat. Try it when silence there feels empty. Then leave out `--hush`.
- `--goes-on` is for a song that fades out or continues after the hit you chose.
- The last hit rings out in a small room. Start `--fade` about a second after it, so that you do not cut the ring.
- Listen to the place of the cut that it prints, or let a model that can hear do it.

### Change the pace

`--stretch 1.08` plays the song 8% faster at the same pitch. Stay under about 12%. `--speed 1.02` changes the pitch too and is good for small fits of 1 to 3%.

## Levels

- **Decide who leads.** Both have been right:
  - The effects lead: `--under 5`, the default. For quiet, mechanical films where each click matters.
  - The music leads: `--under -4`. For funk, brass and other lively songs, and when the reference sounds like that. If the effects cover a lively song, people reject the song.
- Listen to the reference for this too: which one is louder there?
- The whole film near -19 to -14 LUFS, with peaks under -1 dB. For phones, use the louder half of that range: `--louder 3` raises everything by 3 dB and holds the peaks.
- No gap under -45 dB, except where you planned silence.
