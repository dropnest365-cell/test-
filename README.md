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

The preview has captions but no voice. three.js is vendored in `renderer/vendor/` (MIT license).
