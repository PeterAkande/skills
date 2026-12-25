# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""Lets a model that can hear judge songs and finished films, for an agent that cannot hear.

The sound is sent to the service at --url, so ask the person first. It works with every service that takes audio in
the OpenAI chat format, for example a gateway with a Gemini model. The key is only read from its file.

  listen.py --url URL --model MODEL --key-file FILE rank REFERENCE SONG [SONG ...]
  listen.py --url URL --model MODEL --key-file FILE review FILM [FILM ...]
  listen.py --url URL --model MODEL --key-file FILE ask "QUESTION" SOUND [SOUND ...]

rank    compares the loudest 20 seconds of each song with the reference, a film or song whose music they love
review  a blind opinion of the whole sound of a film: music, effects, balance, best and worst moment
ask     your own question about one or more files
"""
import argparse
import base64
import json
import re
import subprocess
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

CLIP = 20
RANK = """Audio 1 is the reference: the music of a software launch film that people love. Audio 2 is a candidate for a similar film.
Judge fairly, from what you hear. Do not assume that the candidate is good or bad. Reply with JSON only:
{"heard": "genre and instruments, max 12 words", "similar": 1-10 (style, energy and instruments, compared with audio 1), "quality": 1-10 (recording and playing: real, punchy and modern = 10, thin or programmed = 1), "cheesy": 1-10 (10 = very cheesy stock music), "singing": true or false}"""
REVIEW = """You will hear the full sound of one software launch film: music plus interface sounds. Rate it fairly.
Reply in exactly these lines:
MUSIC: genre and instruments, max 15 words
MUSIC QUALITY 1-10:
EFFECTS QUALITY 1-10:
BALANCE: "effects too loud", "good" or "music too loud", and one reason
CUTS: the second of any clearly audible bad edit (jump, broken rhythm, wrong chord), or "none"
ENDING: "clean final hit", "abrupt cut", "fade" or "still playing", and whether it feels finished
BEST MOMENT: seconds and why
WORST MOMENT: seconds and why"""

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("--url", required=True, help="the address that ends in /v1")
parser.add_argument("--model", required=True)
parser.add_argument("--key-file", type=Path, required=True)
parser.add_argument("job", choices=["rank", "review", "ask"])
parser.add_argument("rest", nargs="+")
use = parser.parse_args()
if use.job != "review" and len(use.rest) < 2:
    parser.error(f"{use.job} needs one thing before the files")
key = use.key_file.read_text().strip()


def loudest(path, skip=None):
    """The start of the loudest CLIP seconds. `skip` is a start whose clip must not be used again."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "8000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    power = np.frombuffer(raw, np.float32)
    seconds = (power[: len(power) // 8000 * 8000].reshape(-1, 8000) ** 2).mean(1)
    if len(seconds) <= CLIP:
        return 0
    sums = np.convolve(seconds, np.ones(CLIP), "valid")
    if skip is not None:
        sums[max(0, skip - CLIP // 2) : skip + CLIP // 2] = 0
    return int(sums.argmax())


def sound(path, start=None):
    part = [] if start is None else ["-ss", str(start), "-t", str(CLIP)]
    mp3 = subprocess.run(["ffmpeg", "-v", "error", *part, "-i", path, "-vn", "-ac", "2", "-b:a", "128k", "-f", "mp3", "-"], capture_output=True, check=True).stdout
    return {"type": "input_audio", "input_audio": {"data": base64.b64encode(mp3).decode(), "format": "mp3"}}


def ask(question, sounds):
    parts = [{"type": "text", "text": question}]
    for number, item in enumerate(sounds, 1):
        parts += [{"type": "text", "text": f"Audio {number}:"}, item]
    body = {"model": use.model, "messages": [{"role": "user", "content": parts}], "temperature": 0.1}
    headers = {"Authorization": "Bearer " + key, "Content-Type": "application/json", "User-Agent": "audio-review/1.0"}
    request = urllib.request.Request(use.url.rstrip("/") + "/chat/completions", json.dumps(body).encode(), headers)
    try:
        answer = json.load(urllib.request.urlopen(request, timeout=110))
    except urllib.error.HTTPError as error:
        raise RuntimeError(f"HTTP {error.code}: " + error.read().decode()[:300].replace(key, "***")) from None
    return answer["choices"][0]["message"]["content"]


def rank(reference, songs):
    start = loudest(reference)
    model_clip = sound(reference, start)

    def judge(name, item):
        try:
            seen = json.loads(re.search(r"\{.*\}", ask(RANK, [model_clip, item]), re.S)[0])
            return 2 * seen["similar"] + seen["quality"] - seen["cheesy"], name, seen
        except (RuntimeError, OSError, TypeError, ValueError, KeyError) as error:
            return None, name, str(error)

    # Another part of the reference goes in as a hidden control. If it is not near the top, the ranking means nothing.
    control = "(control: the reference itself)"
    with ThreadPoolExecutor(6) as pool:
        jobs = [pool.submit(judge, control, sound(reference, loudest(reference, skip=start)))]
        jobs += [pool.submit(lambda path: judge(Path(path).name, sound(path, loudest(path))), path) for path in songs]
        found = [job.result() for job in jobs]
    good = sorted((item for item in found if item[0] is not None), key=lambda item: -item[0])
    for points, name, seen in good:
        print(f"{points:3.0f}  {name:36} similar {seen['similar']}, quality {seen['quality']}, cheesy {seen['cheesy']}{', SINGING' if seen['singing'] else ''} | {seen['heard']}")
    for _, name, problem in (item for item in found if item[0] is None):
        print(f"failed: {name}: {problem}")
    place = [name for _, name, _ in good].index(control) + 1 if control in [name for _, name, _ in good] else None
    if place is None or place > max(1, len(good) // 10):
        print(f"Warning: the control came {'nowhere' if place is None else f'in place {place}'}. Do not trust this ranking. Try a stronger model.")


if use.job == "rank":
    rank(use.rest[0], use.rest[1:])
elif use.job == "review":
    for film in use.rest:
        print(f"== {film}\n{ask(REVIEW, [sound(film)])}\n")
else:
    print(ask(use.rest[0], [sound(path) for path in use.rest[1:]]))
