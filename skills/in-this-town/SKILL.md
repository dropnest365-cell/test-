---
name: in-this-town
description: Make a Roblox-style "In this town..." short (9:16, one new shot per second, fast kid narrator). Use when the user gives an impossible rule and wants a shot list, a narration script, a preview render, or wants Claude to build and film it in Roblox Studio.
---

# In this town

A short-video formula: a ridiculous rule is treated as normal, a fast kid narrates, and the shot changes every second.

## The formula

1. **Impossible rule, said like it's normal.** Open on "In this town, ..." with a rule that is absurd but easy to picture. Example: "In this town, you must dance every time a car honks." Deadpan wins: nobody in the scene reacts like it's weird.
2. **Fast kid narrator.** Short sentences, high energy, no filler. 8 words max per line.
3. **A new shot every second.** Vary camera and location constantly. 40-50 shots makes a 45-75 s short.
4. **Escalate.** The rule has consequences. Each beat is bigger than the last (one person, then the street, then the whole town, then something breaks). End on a hook line, not a summary.
5. **Look.** 9:16, blocky Roblox avatars, warm sunset light, bold white captions with a black outline and one yellow keyword per line.

## Workflow

1. Get the rule from the user. If they give a topic instead, propose 3 rules and pick the funniest.
2. Write the shot list as JSON in the format below. Aim for 40+ shots.
3. Lint it: `node skills/in-this-town/check-shots.cjs shots.json`. Fix everything it reports.
4. Add voice: `narrate.py` then `soundtrack.py` (README), and render the `.timed.json` it writes.
5. Render a preview: `node renderer/render.cjs shots.json out.mp4 24` (see README). This is a stand-in made with simple blocks, good for checking pacing and captions.
6. For the real thing, build and film it in Roblox Studio (next section).

## Shot list format

```json
{
  "title": "IN THIS TOWN",
  "rule": "In this town, you must dance every time a car honks.",
  "cast": { "kid": { "skin": "tan", "hair": "spiky", "hairColor": 6830877, "shirt": 3894232, "mood": "smug" } },
  "shots": [
    { "caption": "you must *dance*", "scene": "street", "cam": "push",
      "chars": [{ "who": "kid", "anim": "point" }], "props": ["car"] }
  ]
}
```

- `caption`: wrap the one key word in `*asterisks*` for yellow.
- `scene`: street, plaza, park, shop, house, school, haunted (outside the haunted house), inside (its dark interior).
- `mood`: per shot or plan-wide: sunset (default), night, inside.
- `black: true`: a black title card (for "10 YEARS LATER"). `flash: "red"` or `"white"`: a hit flash on the cut.
- `cam`: push, pull, orbit, low, top, pan, side, close, shake.
- `anim`: idle, walk, run, wave, dance, point, shock, fall, spin, cheer, bow, punch, hit, float, reach, cry, creep. Optional `travel: [dx, dz]` moves the character over the shot.
- Character `mood` (face): smile, smug, bored, angry, shock, sad, blank, demon. `hair`: spiky, cap, long, short, bald. `scale` (kids ~0.8, adults ~1.15), `beard: true`, `demon: true` (horns and dress), skin `pale` or `demon`.
- `props`: cake, car, balloon, sign (with `text`), tree, crate, coin, cage (`broken: true`), candle, gravestone. Use `{ "type": "car", "pos": [x, z], "color": 0xe85d5d }` to place one.
- `dur`: seconds, default 1.
- `say`: what the narrator speaks, if different from the caption (`""` for silence). `voice`: kid (default), demon, adult, or a Kokoro voice id.

## Building it in Roblox Studio with Claude

This needs Roblox Studio on the user's own computer, so it can't run in a cloud session.

1. In Roblox Studio, turn on its built-in MCP server (a single toggle in Studio's settings; the exact location changes between versions, so check the current Roblox docs).
2. Add that MCP server to Claude (for Claude Code: `claude mcp add`, using the command or URL Studio shows).
3. Give Claude the shot list. For each shot, have it: place the characters and props for the `scene`, apply the `anim`, set the camera path for `cam`, and record about one second.
4. Render the clips, join them in order, and add the captions and narration.
5. Narration: `renderer/narrate.py` voices every caption offline with Kokoro (pitched-up kid narrator, deep demon voice) and `renderer/soundtrack.py` adds a drone/pad and hit booms. See the README for the commands.

## Rule ideas that work

Pick rules a viewer can picture in one second and that cause escalating chaos: honking forces dancing, everyone must hold hands crossing the road, the floor is lava on Mondays, you can only speak in questions, every door is a slide.
