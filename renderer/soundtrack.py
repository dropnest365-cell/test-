#!/usr/bin/env python3
"""Synthesize a simple music/SFX bed for a timed shot list and mix it with the narration.

Usage: soundtrack.py <timed.json> <narration.wav> <out.wav>
- night/inside shots: low eerie drone; sunset shots: warm pad
- shots with "flash": a boom; "black" cards: a deep hit
"""
import json, sys
import numpy as np, soundfile as sf

SR = 24000
plan = json.load(open(sys.argv[1])); narr, sr = sf.read(sys.argv[2], dtype="float32"); assert sr == SR
total = sum(s.get("dur", 1) for s in plan["shots"]); n = int(total * SR)
bed = np.zeros(n, dtype="float32"); rng = np.random.default_rng(1)

def env(length, a=0.02, r=0.05):
    e = np.ones(length, dtype="float32"); ai, ri = int(a * SR), int(r * SR)
    e[:ai] = np.linspace(0, 1, ai); e[-ri:] = np.linspace(1, 0, ri); return e

t0 = 0.0
for sh in plan["shots"]:
    d = sh.get("dur", 1); i, L = int(t0 * SR), int(d * SR); t = (np.arange(L) / SR + t0).astype("float32")
    mood = sh.get("mood", plan.get("mood", "sunset"))
    if mood in ("night", "inside"):
        f = [55, 58.3, 82.4] if mood == "night" else [49, 51.9, 73.4]
        x = sum(np.sin(2 * np.pi * fi * t) for fi in f) / 3
        x += 0.25 * np.sin(2 * np.pi * 440 * t + 3 * np.sin(2 * np.pi * 0.3 * t)) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.17 * t))
        x *= 0.22 * (0.8 + 0.2 * np.sin(2 * np.pi * 4.5 * t))
    else:
        x = sum(np.sin(2 * np.pi * fi * t) for fi in [261.6, 329.6, 392.0, 523.3]) / 4 * 0.16
    bed[i:i + L] += (x * env(L, .01, .01)).astype("float32")
    if sh.get("flash") or sh.get("black"):
        hl = int(0.7 * SR); ht = np.arange(hl) / SR
        boom = np.sin(2 * np.pi * (70 * np.exp(-ht * 3) + 35) * ht) * np.exp(-ht * 5)
        noise = rng.standard_normal(hl) * np.exp(-ht * 18) * (0.5 if sh.get("flash") == "white" else 0.25)
        k = min(hl, n - i); bed[i:i + k] += (0.45 * boom + 0.5 * noise)[:k].astype("float32")
    t0 += d

narr = np.pad(narr, (0, max(0, n - len(narr))))[:n]
# duck the bed under the voice
v = np.convolve(np.abs(narr), np.ones(2400) / 2400, mode="same"); duck = 1 - 0.6 * np.clip(v / 0.05, 0, 1)
mix = narr + bed * duck * 0.6
mix /= max(1e-6, np.abs(mix).max()) / 0.95
sf.write(sys.argv[3], mix, SR)
print(f"wrote {sys.argv[3]} ({total:.1f}s)")
