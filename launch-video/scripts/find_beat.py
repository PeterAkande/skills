# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy"]
# ///
"""Lists where the drums and bass of a song enter, its speed, and its last hits, to the hundredth of a second.

Usage: find_beat.py SONG
"""
import argparse
import subprocess
import sys

import numpy as np
from scipy.signal import butter, sosfiltfilt

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("song")
path = parser.parse_args().song

SR = 16000
FRAME = SR // 200  # 5 ms
WINDOW = 4 * 200  # 4 s of frames


def level(samples):
    frames = samples[: len(samples) // FRAME * FRAME].reshape(-1, FRAME)
    return (frames**2).mean(1)


raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
song = np.frombuffer(raw, np.float32).astype(float)
low = level(sosfiltfilt(butter(2, (35, 160), "band", fs=SR, output="sos"), song))
if len(low) < 2 * WINDOW:
    sys.exit("The song is shorter than 8 seconds.")

total = np.concatenate([[0], np.cumsum(low)])
middle = np.arange(WINDOW, len(low) - WINDOW)
floor = low.mean() * 1e-3
after = (total[middle + WINDOW] - total[middle]) / WINDOW + floor
before = (total[middle] - total[middle - WINDOW]) / WINDOW + floor
rise = 10 * np.log10(after / before)

found = []
while len(found) < 5 and rise.max() > 3:
    best = int(rise.argmax())
    rise[max(0, best - WINDOW) : best + WINDOW] = -np.inf
    near = np.arange(best + WINDOW - 100, best + WINDOW + 100)
    hit = near[np.argmax(low[near] > 0.1 * low[near].max())]
    gain = 10 * np.log10((low[hit : hit + WINDOW].mean() + floor) / (low[hit - WINDOW : hit].mean() + floor))
    found.append((gain, hit / 200))

print("The low end enters here. Use one as --beat-in:")
for gain, second in sorted(found, reverse=True):
    print(f"  {second:7.2f} s   +{gain:.0f} dB")
if not found:
    print("  no clear entry: this song keeps one level, so choose a bar by ear")

WINDOW = 512
frames = np.lib.stride_tricks.sliding_window_view(np.pad(song, (WINDOW // 2, WINDOW)), WINDOW)[::FRAME]
spectrum = np.concatenate([np.log1p(200 * np.abs(np.fft.rfft(frames[i : i + 4000] * np.hanning(WINDOW), axis=1))) for i in range(0, len(frames), 4000)])
onset = np.maximum(0, np.diff(spectrum, axis=0, prepend=spectrum[:1])).sum(1)
onset = np.maximum(0, onset - np.convolve(onset, np.ones(100) / 100, "same"))

count = len(onset)
repeats = np.fft.irfft(np.abs(np.fft.rfft(onset, 2 * count)) ** 2)[:count] / (count - np.arange(count))
speeds = np.arange(70, 150, 0.1)
steady = [np.interp(np.arange(1, 65) * 200 * 60 / speed, np.arange(count), repeats).mean() for speed in speeds]
print(f"Speed: about {speeds[int(np.argmax(steady))]:.1f} beats a minute, or half or double that")

loud = 10 * np.log10(np.convolve(song**2, np.ones(SR // 5) / (SR // 5), "same")[::FRAME][:count] + 1e-9)
peaks = np.flatnonzero((onset[1:-1] > onset[:-2]) & (onset[1:-1] >= onset[2:]) & (onset[1:-1] > 0.35 * np.percentile(onset, 99))) + 1
last = [peak / 200 for peak in peaks if loud[peak : peak + 30].max() > np.percentile(loud, 70) - 8][-4:]
print("The last strong hits:", ", ".join(f"{second:.2f} s" for second in last), f"(the file ends at {len(song) / SR:.1f} s)")
drop = np.percentile(loud, 70) - np.median(loud[max(0, int(last[-1] * 200) - 1000) : int(last[-1] * 200)]) if last else 0
print("The song fades out. For a clean ending, end on a strong beat earlier in the song, with --goes-on." if drop > 5 else "The song keeps its level until the end, so it can finish on its own last hit.")
