# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""Measures a film: broken frames, size, loudness, silent gaps and sudden jumps. Can also save a sheet of frames.

Usage: check_film.py FILM [--sheet frames.png]
"""
import argparse
import json
import re
import subprocess

import numpy as np

SR = 48000
STEP = 0.25

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("film")
parser.add_argument("--sheet", help="save about 30 frames, spread over the film, in one PNG")
use = parser.parse_args()


def run(*command):
    return subprocess.run(command, capture_output=True, check=True)


info = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", use.film).stdout)
length = float(info["format"]["duration"])
video = next(s for s in info["streams"] if s["codec_type"] == "video")
top, bottom = map(int, video["avg_frame_rate"].split("/"))
print(f"{video['width']}x{video['height']}, {top / bottom:.0f} fps, {length:.2f} s, {int(info['format']['size']) / 1e6:.1f} MB")

errors = run("ffmpeg", "-v", "error", "-i", use.film, "-f", "null", "-").stderr.decode().strip()
print("Broken frames:", errors[:500] or "none")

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
    run("ffmpeg", "-v", "error", "-y", "-i", use.film, "-vf", f"fps={30 / length:.5f},scale={shape},tile=6x5:padding=8", "-frames:v", "1", use.sheet)
    print("Frames:", use.sheet)
