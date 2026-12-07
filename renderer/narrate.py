#!/usr/bin/env python3
"""Make the narration track for a shot list with Kokoro TTS (offline).

Usage: narrate.py <shots.json> <out.wav> --model kokoro-v1.0.onnx --voices voices-v1.0.bin [--timed timed.json]

Each shot's line is `say` if set, else its caption without asterisks. Shots with `"say": ""` are silent.
Voices: plan "voice" (default kid narrator) or shot "voice": "kid" | "demon" | any Kokoro voice id.
A shot whose line is longer than its duration is stretched to fit the line, and the new timings are
written to --timed so the video can be rendered in sync.
"""
import argparse, json, re, subprocess, tempfile, os
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

SR = 24000
# name -> (kokoro voice, speed, pitch factor)
PRESETS = {"kid": ("af_sky", 1.2, 1.22), "demon": ("am_onyx", 0.85, 0.72), "adult": ("am_michael", 1.15, 1.0)}

def shift(x, pitch):
    """Pitch-shift without changing length, using ffmpeg."""
    if abs(pitch - 1) < 1e-3: return x
    with tempfile.TemporaryDirectory() as d:
        a, b = os.path.join(d, "a.wav"), os.path.join(d, "b.wav")
        sf.write(a, x, SR)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", a, "-af",
                        f"asetrate={int(SR * pitch)},aresample={SR},atempo={1 / pitch:.5f}", b], check=True)
        y, _ = sf.read(b, dtype="float32")
    return y

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan"); ap.add_argument("out")
    ap.add_argument("--model", required=True); ap.add_argument("--voices", required=True)
    ap.add_argument("--timed", help="write the plan with stretched durations here")
    a = ap.parse_args()
    plan = json.load(open(a.plan)); k = Kokoro(a.model, a.voices)
    clips, t = [], 0.0
    for sh in plan["shots"]:
        text = sh.get("say", re.sub(r"\*", "", sh.get("caption", ""))).strip()
        dur = sh.get("dur", 1)
        if text:
            v = sh.get("voice", plan.get("voice", "kid")); voice, speed, pitch = PRESETS.get(v, (v, 1.15, 1.0))
            x, sr = k.create(text, voice=voice, speed=speed, lang="en-us"); assert sr == SR
            x = shift(np.asarray(x, dtype="float32"), pitch)
            nz = np.flatnonzero(np.abs(x) > 0.01)  # trim silence
            if len(nz): x = x[max(0, nz[0] - 240): nz[-1] + 480]
            need = len(x) / SR + 0.08
            if need > dur: dur = round(need + 0.02, 2)
            clips.append((t + 0.04, x))
        sh["dur"] = dur; t += dur
    out = np.zeros(int(t * SR) + SR, dtype="float32")
    for st, x in clips:
        i = int(st * SR); out[i:i + len(x)] += x
    out = out[: int(t * SR)]
    out /= max(1e-6, np.abs(out).max()) / 0.9
    sf.write(a.out, out, SR)
    if a.timed: json.dump(plan, open(a.timed, "w"), indent=1)
    print(f"{len(clips)} lines, {t:.1f}s total")

if __name__ == "__main__":
    main()
