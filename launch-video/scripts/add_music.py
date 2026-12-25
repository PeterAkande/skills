# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy"]
# ///
"""Puts a song under a film that already has its sound effects. The picture is copied, so it takes seconds.

--beat-in is a second of the original song. All other times are seconds of the film.
"""
import argparse
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.ndimage import maximum_filter1d, minimum_filter1d, uniform_filter1d
from scipy.signal import butter, sosfilt, sosfiltfilt

SR = 48000
PEAK = 0.84

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("film", type=Path)
parser.add_argument("song", type=Path)
parser.add_argument("output", type=Path)
parser.add_argument("--beat-in", type=float, required=True, help="where the beat enters in the song, from find_beat.py")
parser.add_argument("--at", type=float, required=True, help="where that beat lands in the film")
parser.add_argument("--speed", type=float, default=1, help="faster, with a higher pitch")
parser.add_argument("--stretch", type=float, default=1, help="faster, at the same pitch")
parser.add_argument("--hush", type=float, nargs=2, metavar=("FROM", "TO"), help="fade the opening out before the beat")
parser.add_argument("--lead", type=float, default=0.03, help="after a hush, bring the song back over this many seconds before the beat")
parser.add_argument("--fade", type=float, nargs=2, metavar=("FROM", "TO"), help="fade the song out, by default over the last 3 seconds")
parser.add_argument("--under", type=float, default=5, help="how far the song sits under the effects, in LU")
parser.add_argument("--louder", type=float, default=0, help="raise the finished sound by this many dB, for phones; peaks are held")
use = parser.parse_args()
if use.output.resolve() == use.film.resolve():
    parser.error("OUTPUT must be a new file")


def read(path, *filters):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-map", "0:a:0", *filters, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(float)


def loudness(sound):
    """Integrated LUFS, as in ITU-R BS.1770, at 48 kHz."""
    weighting = np.array([[1.53512485958697, -2.69169618940638, 1.19839281085285, 1, -1.69065929318241, 0.73248077421585],
                          [1, -2, 1, 1, -1.99004745483398, 0.99007225036621]])
    power = (sosfilt(weighting, sound, axis=0) ** 2).sum(1)
    tenths = np.add.reduceat(power, np.arange(0, len(power), SR // 10))[:-1] / (SR // 10)
    blocks = np.convolve(tenths, np.ones(4) / 4, "valid")
    level = lambda some: -0.691 + 10 * np.log10(some.mean() + 1e-12)
    loud = blocks[-0.691 + 10 * np.log10(blocks + 1e-12) > -70]
    if not len(loud):
        return -70.0
    return level(loud[-0.691 + 10 * np.log10(loud) > level(loud) - 10])


def ease_out(clock, start, end):
    return 0.5 + 0.5 * np.cos(np.pi * np.clip((clock - start) / (end - start), 0, 1))


effects = read(use.film)
song = read(use.song, *(["-af", f"atempo={use.stretch}"] if use.stretch != 1 else []))
clock = np.arange(len(effects)) / SR
length = len(effects) / SR
fade = use.fade or (length - 3, length - 0.1)

where = ((clock - use.at) * use.speed + use.beat_in / use.stretch) * SR
music = np.stack([np.interp(where, np.arange(len(song)), song[:, side], left=0, right=0) for side in (0, 1)], 1)
body = music[int(use.at * SR) : int(fade[0] * SR)]
music *= 10 ** ((loudness(effects) - use.under - loudness(body)) / 20)

begins = max(0, use.at - use.beat_in / use.stretch / use.speed)
music *= np.clip((clock - begins) / 0.8, 0, 1)[:, None]
if use.hush:
    back = np.sin(np.pi / 2 * np.clip((clock - use.at + use.lead) / max(use.lead - 0.02, 0.001), 0, 1))
    music *= np.maximum(ease_out(clock, *use.hush), back)[:, None]
music *= ease_out(clock, *fade)[:, None]
run_up = np.abs(music[: int((use.at - 0.03) * SR)]).max(1)
heard = np.flatnonzero(run_up > 0.02 * np.abs(music).max())
gap = use.at - heard[-1] / SR if len(heard) else use.at

beat = use.beat_in / use.stretch
low = np.abs(sosfiltfilt(butter(2, (35, 160), "band", fs=SR, output="sos"), song.mean(1)))
before, after = (low[max(0, int((beat + a) * SR)) : int((beat + b) * SR)].max(initial=0) for a, b in ((-0.12, -0.03), (0, 0.15)))

# The song dips up to 5 dB under each effect and comes back slowly.
step = SR // 1000
hit = maximum_filter1d(np.abs(effects).max(1)[::step], 15)
for i in range(1, len(hit)):
    hit[i] = max(hit[i], hit[i - 1] * 0.994)
dip = uniform_filter1d(10 ** (-5 * np.clip((hit - 0.08) / 0.5, 0, 1) / 20), 12)
music *= np.interp(np.arange(len(music)), np.arange(len(dip)) * step, dip)[:, None]

mix = (effects + music) * 10 ** (use.louder / 20)
limit = np.minimum(1, PEAK / np.maximum(np.abs(mix).max(1), 1e-9))
mix *= uniform_filter1d(minimum_filter1d(limit, 577), 289)[:, None]

with tempfile.TemporaryDirectory() as folder:
    sound = Path(folder) / "mix.wav"
    wavfile.write(sound, SR, (np.clip(mix, -1, 1) * 32767).astype(np.int16))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(use.film), "-i", str(sound), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", str(use.output)], check=True)
print(f"{use.output}: song starts at {begins:.2f} s, beat at {use.at:.2f} s, song gone by {fade[1]:.2f} s, "
      f"effects {loudness(effects):.1f} LUFS, song {loudness(music):.1f}, film {loudness(mix):.1f}")
if begins > 0.5:
    print(f"Note: there is no music before {begins:.2f} s, because the song has only {use.beat_in:.1f} s before its beat.")
if before > 0.3 * after:
    print("Warning: --beat-in cuts into a drum hit that has already started. It will sound like a jump. Run find_beat.py.")
if use.hush and gap > 0.4:
    print(f"Note: there is no music for {gap:.1f} s before the beat. If the beat feels late or jumps in, raise --lead or lower --at.")
