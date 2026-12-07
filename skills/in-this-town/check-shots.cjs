#!/usr/bin/env node
// Usage: node skills/in-this-town/check-shots.cjs <shots.json>
// Lints a shot list against the "In this town" formula.
const plan = JSON.parse(require('fs').readFileSync(process.argv[2], 'utf8'));
const problems = [], shots = plan.shots || [];
const total = shots.reduce((a, s) => a + (s.dur ?? 1), 0);
if (shots.length < 20) problems.push(`only ${shots.length} shots; aim for 40+ for a ~45-75s short (1 new shot per second)`);
if (total > 90) problems.push(`runtime ${total}s; shorts perform best under ~75s`);
shots.forEach((s, i) => {
  if ((s.dur ?? 1) > 1.5) problems.push(`shot ${i + 1}: ${s.dur}s is long; keep every shot ~1s`);
  const words = (s.caption || '').replace(/\*/g, '').trim().split(/\s+/).filter(Boolean).length;
  if (words > 8) problems.push(`shot ${i + 1}: caption has ${words} words; keep it to 8 or fewer`);
  if (!s.caption) problems.push(`shot ${i + 1}: no caption`);
  if (i && s.cam && s.cam === shots[i - 1].cam && s.scene === shots[i - 1].scene) problems.push(`shot ${i + 1}: same camera and place as the previous shot; vary it`);
});
if (!/in this town/i.test(`${plan.title || ''} ${shots[0]?.caption || ''}`)) problems.push('first shot/title should say "In this town"');
console.log(`${shots.length} shots, ${total.toFixed(1)}s`);
console.log(problems.length ? problems.map(p => '- ' + p).join('\n') : 'looks good');
process.exit(problems.length ? 1 : 0);
