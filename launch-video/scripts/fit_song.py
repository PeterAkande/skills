# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy"]
# ///
"""Cuts a song so that its beat enters and its last hit lands exactly where the film needs them.

The middle of the song is shortened by whole beats, at the place where both sides sound most alike.
Then add_music.py puts the result under the film with `--beat-in AT --at AT`.

--beat-in and --last-hit are seconds of the song, from find_beat.py. All other times are seconds of the film.
"""
import argparse
import subprocess

import numpy as np
from scipy.io import wavfile
from scipy.ndimage import uniform_filter1d
from scipy.signal import butter, fftconvolve, sosfilt

SR = 48000
STEP = 480  # 10 ms

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("song")
parser.add_argument("output", help="a .wav file")
parser.add_argument("--bpm", type=float, required=True)
parser.add_argument("--beat-in", type=float, required=True, help="where the beat enters in the song")
parser.add_argument("--last-hit", type=float, required=True, help="the hit in the song that ends the film's music")
parser.add_argument("--at", type=float, required=True, help="where the beat lands in the film")
parser.add_argument("--end", type=float, required=True, help="where the last hit lands in the film")
parser.add_argument("--goes-on", action="store_true", help="the song continues after --last-hit, so stop it there")
parser.add_argument("--soft", type=float, metavar="FROM", help="from here until the beat, play the song softly and muffled, as if from the next room")
use = parser.parse_args()
beat = 60 / use.bpm
room = use.end - use.at


def read(stretch):
    change = ["-af", f"atempo={stretch:.6f}"] if abs(stretch - 1) > 1e-4 else []
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", use.song, *change, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(float)


def fingerprint(mono):
    windows = np.lib.stride_tricks.sliding_window_view(np.pad(mono, 2048), 4096)[::STEP] * np.hanning(4096)
    notes = np.fft.rfftfreq(4096, 1 / SR)
    edges = np.geomspace(60, 9000, 41)
    bands = [np.flatnonzero((notes >= low) & (notes < max(high, low + 24))) for low, high in zip(edges, edges[1:])]
    size = np.concatenate([np.abs(np.fft.rfft(windows[i : i + 2000], axis=1)) for i in range(0, len(windows), 2000)])
    shape = np.log1p(5 * np.stack([size[:, band].sum(1) for band in bands], 1))
    shape -= shape.mean(0)
    return shape / (np.linalg.norm(shape, axis=1, keepdims=True) + 1e-9)


def alike(shape, one, two):
    """How alike the bar before and the bar after these seconds sound. 1 is the same."""
    reach = int(4 * beat * SR / STEP)
    a, b = int(one * SR / STEP), int(two * SR / STEP)
    back = min(reach, a, b)
    ahead = min(reach, len(shape) - a, len(shape) - b)
    return float((shape[a - back : a + ahead] * shape[b - back : b + ahead]).sum(1).mean())


def choose_cut(shape):
    """Returns the match, the change of speed, the second to leave the song and the second to come back in."""
    span = use.last_hit - use.beat_in
    choices = []
    for beats in range(-32, int(span / beat) + 1):  # Below zero, a phrase plays twice.
        stretch = (span - beats * beat) / room
        if not 0.955 < stretch < 1.05:
            continue
        if beats == 0:
            choices.append((1 - abs(stretch - 1), stretch, use.last_hit, use.last_hit))
            continue
        whole_bars = 0 if beats % 4 == 0 else 0.12
        for bar in range(8, int(room * stretch / beat) - 3, 4):
            leave = use.beat_in + bar * beat
            back = leave + beats * beat
            if back >= use.beat_in and use.last_hit - back > 3.5 * beat:
                choices.append((alike(shape, leave, back) - whole_bars - abs(stretch - 1), stretch, leave, back))
    if not choices:
        raise SystemExit("The song is too short, or no cut fits. Choose another --last-hit, or another song.")
    return max(choices)


song = read(1)
if abs((use.last_hit - use.beat_in) / beat - round((use.last_hit - use.beat_in) / beat)) > 0.2:
    print("Warning: --last-hit is not on a beat, counted from --beat-in. The end may feel early or late.")
match, stretch, leave, back = choose_cut(fingerprint(song.mean(1)))

played = read(stretch)
place = lambda second: round(second / stretch * SR)
start = place(use.beat_in) - round(use.at * SR)
if leave == back:
    fitted = played[max(0, start) :]
else:
    seam = round(0.012 * SR)
    first = played[max(0, start) : place(leave)].copy()
    rest = played[place(back) - seam :].copy()
    rise = np.sin(np.linspace(0, np.pi / 2, seam))[:, None]
    rest[:seam] = rest[:seam] * rise + first[-seam:] * rise[::-1]
    fitted = np.concatenate([first[:-seam], rest])
fitted = np.concatenate([np.zeros((max(0, -start), 2)), fitted])[: round((use.end + 4) * SR)]
clock = np.arange(len(fitted)) / SR

if use.soft is not None:
    muffled = sosfilt(butter(4, 380, fs=SR, output="sos"), fitted, axis=0)
    body = np.sqrt((fitted[round(use.at * SR) : round(use.end * SR)] ** 2).mean())
    level = np.sqrt(np.maximum(0, uniform_filter1d((muffled**2).mean(1), int(1.5 * SR))))
    gain = np.clip(body * 10 ** (-8.3 / 20) / (level + 1e-6), 0.2, 2)
    muffled *= uniform_filter1d(gain, SR // 2)[:, None]
    closing = min(3, (use.at - use.soft) / 2)
    shut = np.interp(clock, [use.soft, use.soft + closing, use.at - 0.55, use.at - 0.05], [0, 1, 1, 0])
    shut = (0.5 - 0.5 * np.cos(np.pi * shut))[:, None]
    fitted = fitted * (1 - shut) + muffled * shut

# The last hit rings out in a small room, so that the music does not stop dead.
send = fitted * np.interp(clock, [use.end - 0.07, use.end - 0.03, use.end + 0.3, use.end + 0.5], [0, 1, 1, 0])[:, None]
if use.goes_on:
    fitted *= np.where(clock < use.end + 0.16, 1, np.exp(-(clock - use.end - 0.16) / 0.07))[:, None]
age = np.arange(2 * SR) / SR
echo = np.random.default_rng(1).normal(size=(len(age), 2)) * (np.exp(-age / 0.38) * np.minimum(1, age / 0.012))[:, None]
echo = sosfilt(butter(2, (140, 4200), "band", fs=SR, output="sos"), echo, axis=0)
echo /= np.sqrt((echo**2).sum(0))
fitted += 0.6 * np.stack([fftconvolve(send[:, side], echo[:, side])[: len(fitted)] for side in (0, 1)], 1)

wavfile.write(use.output, SR, (fitted / max(1, np.abs(fitted).max() / 0.98) * 32767).astype(np.int16))
cut = "no cut" if leave == back else f"cut at {use.at + (leave - use.beat_in) / stretch:.2f} s of the film, match {match:.2f}"
print(f"{use.output}: beat at {use.at:.2f} s, last hit at {use.end:.2f} s, {(stretch - 1) * 100:+.1f}% speed, {cut}")
if leave != back and match < 0.4:
    print("Warning: the two sides of the cut are not alike. Listen to it, or choose another --last-hit.")
