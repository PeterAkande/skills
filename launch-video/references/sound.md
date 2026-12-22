# Sound

Good launch films sound expensive because the effects touch the picture and the music leaves room for them.

## Effects first

- Give every visible action one short sound on the exact frame: click, key tap, knock, soft whoosh.
- Use recorded effects where you can. Dry and short is better than big and long.
- Use deep impacts two or three times in the whole film: the turn, and the logo.
- Give the logo its own sound, and let it play alone.
- Leave some near-silence. If everything is loud, nothing lands.
- Finish and approve this version before you add music. It is also the master for every song version.

## Choose songs

1. Pick 6 to 12 songs that are clearly different: speed, mood, instruments.
2. No singing, unless they want it. Words in a song fight the captions.
3. Put each song on the same finished picture and number the files. The picture is copied and not rendered again, so each version takes seconds.
4. Let the person choose two. Then work only on those two.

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
| During the turn line | Only the effects |
| After the line | `--at`: the beat lands when the line is finished, never while it still moves, and at most half a second later |
| Just before the beat | `--lead`: the song's own drum fill rises into it, so there is no dead gap |
| The product | Full song, dipping a little under each effect |
| Before the logo | `--fade`: the song is gone just before the logo sound |

To change the pace, `--stretch 1.08` plays the song 8% faster at the same pitch. Stay under about 12%. `--speed 1.02` changes the pitch too and is good for small fits of 1 to 3%.

## Levels

- Music about 5 LU under the effects. `add_music.py` starts from there.
- The whole film near -19 to -14 LUFS, with peaks under -1 dB.
- No gap under -45 dB, except where you planned silence.
