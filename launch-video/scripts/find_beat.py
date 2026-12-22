# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy"]
# ///
"""Lists the moments where the drums and bass of a song enter, to the hundredth of a second.

Usage: find_beat.py SONG
"""
import subprocess
import sys

import numpy as np
from scipy.signal import butter, sosfiltfilt

SR = 16000
FRAME = SR // 200  # 5 ms
WINDOW = 4 * 200  # 4 s of frames


def level(samples):
    frames = samples[: len(samples) // FRAME * FRAME].reshape(-1, FRAME)
    return (frames**2).mean(1)


raw = subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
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
