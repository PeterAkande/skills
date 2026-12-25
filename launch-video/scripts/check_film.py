# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""Measures a film: broken frames, size, stillness, loudness, silent gaps and sudden jumps. Can also save a sheet of frames.

Usage: check_film.py FILM [--against REFERENCE] [--sheet frames.png] [--phone]
"""
import argparse
import json
import re
import subprocess

import numpy as np

SR = 48000
STEP = 0.25
LOOKS = 20
# Left, top, width and height as parts of the frame: the title, the post caption, and the column of buttons.
COVERED = ((0, 0, 1, 0.13), (0, 0.76, 1, 0.24), (0.87, 0.44, 0.13, 0.32))

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("film")
parser.add_argument("--against", help="a launch film they love, to compare the stillness with")
parser.add_argument("--sheet", help="save about 30 frames, spread over the film, in one PNG")
parser.add_argument("--phone", action="store_true", help="on the sheet of a 9:16 film, shade the parts that Reels and TikTok cover")
use = parser.parse_args()


def run(*command):
    return subprocess.run(command, capture_output=True, check=True)


def stillness(film):
    raw = run("ffmpeg", "-v", "error", "-i", film, "-an", "-vf", f"fps={LOOKS},scale=160:90,format=gray", "-f", "rawvideo", "-").stdout
    looks = np.frombuffer(raw, np.uint8).reshape(-1, 90, 160).astype(np.int16)
    still = np.abs(np.diff(looks, axis=0)).mean((1, 2)) < 0.05
    edges = np.flatnonzero(np.diff(np.concatenate([[0], still, [0]])))
    holds = [f"{a / LOOKS:.1f}-{b / LOOKS:.1f} s" for a, b in edges.reshape(-1, 2) if b - a >= LOOKS]
    return f"{still.mean() * 100:.0f}% of the film, holds of a second or more: {', '.join(holds) or 'none'}"


info = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", use.film).stdout)
length = float(info["format"]["duration"])
video = next(s for s in info["streams"] if s["codec_type"] == "video")
top, bottom = map(int, video["avg_frame_rate"].split("/"))
print(f"{video['width']}x{video['height']}, {top / bottom:.0f} fps, {length:.2f} s, {int(info['format']['size']) / 1e6:.1f} MB")

errors = run("ffmpeg", "-v", "error", "-i", use.film, "-f", "null", "-").stderr.decode().strip()
print("Broken frames:", errors[:500] or "none")

print("Still:", stillness(use.film))
if use.against:
    print("Still in the reference:", stillness(use.against))

if any(s["codec_type"] == "audio" for s in info["streams"]):
    report = run("ffmpeg", "-hide_banner", "-nostats", "-i", use.film, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-").stderr.decode()
    summary = report[report.rindex("Summary:") :]
    print(f"Loudness {re.search(r'I: +(\S+) LUFS', summary)[1]} LUFS, peak {re.search(r'Peak: +(\S+) dBFS', summary)[1]} dB")
    raw = run("ffmpeg", "-v", "error", "-i", use.film, "-map", "0:a:0", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-").stdout
    sound = np.frombuffer(raw, np.float32)
    size = int(SR * STEP) * 2
    level = 10 * np.log10((sound[: len(sound) // size * size].reshape(-1, size) ** 2).mean(1) + 1e-10)
    quiet = level < -45
    edges = np.flatnonzero(np.diff(np.concatenate([[0], quiet, [0]])))
    gaps = [f"{a * STEP:.2f}-{b * STEP:.2f} s" for a, b in edges.reshape(-1, 2)]
    print("Near-silence:", ", ".join(gaps) or "none")
    jumps = [f"{(i + 1) * STEP:.2f} s (+{level[i + 1] - level[i]:.0f} dB)" for i in np.flatnonzero(np.diff(level) > 15)]
    print("Sudden jumps in level:", ", ".join(jumps) or "none")
else:
    print("No sound track")

if use.sheet:
    shape = "480:-2" if video["width"] >= video["height"] else "-2:480"
    shade = "".join(f"drawbox=x=iw*{x}:y=ih*{y}:w=iw*{w}:h=ih*{h}:color=red@0.18:t=fill," for x, y, w, h in COVERED) if use.phone else ""
    run("ffmpeg", "-v", "error", "-y", "-i", use.film, "-vf", f"fps={30 / length:.5f},{shade}scale={shape},tile=6x5:padding=8", "-frames:v", "1", use.sheet)
    print("Frames:", use.sheet)
