# In This Town

Tools for making Roblox-style "In this town..." shorts: a deadpan impossible rule, a fast kid narrator, and a new shot every second.

- `skills/in-this-town/SKILL.md`: the formula, the shot-list format, and how to build the real thing in Roblox Studio with Claude.
- `skills/in-this-town/check-shots.cjs`: lints a shot list against the formula.
- `skills/in-this-town/example-shots.json`: a 23-shot example.
- `shorts/haunted-house.json` / `.mp4`: a 44-shot horror short (haunted house, 10 years later, demon mother fight).
- `renderer/`: renders a shot list to a 1080x1920 MP4 preview in a blocky, Roblox-like style. It is not Roblox, only a stand-in for checking pacing and captions.

## Render a preview

Needs Node 22, Playwright with Chromium, and ffmpeg.

```
node skills/in-this-town/check-shots.cjs skills/in-this-town/example-shots.json
node renderer/render.cjs skills/in-this-town/example-shots.json example.mp4 24
```

Check every shot first with `node renderer/render.cjs shots.json --stills stills/` (one PNG per shot). Software rendering is slow: about 10 s of CPU per second of video at 24 fps.

## Add voice and sound

Narration uses [Kokoro](https://github.com/thewh1teagle/kokoro-onnx) (offline TTS, Apache-2.0). Set it up once:

```
python3 -m venv tts && tts/bin/pip install kokoro-onnx soundfile
curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
```

Then, for a shot list:

```
tts/bin/python renderer/narrate.py shots.json narration.wav --model kokoro-v1.0.onnx --voices voices-v1.0.bin --timed shots.timed.json
tts/bin/python renderer/soundtrack.py shots.timed.json narration.wav mix.wav
node renderer/render.cjs shots.timed.json silent.mp4 24
ffmpeg -i silent.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5 -c:a aac -b:a 192k -shortest final.mp4
```

`narrate.py` lengthens any shot whose line doesn't fit, so render the `.timed.json` it writes. A shot's `say` overrides the spoken text; `voice` picks `kid` (default), `demon`, `adult` or any Kokoro voice id. three.js is vendored in `renderer/vendor/` (MIT license).
