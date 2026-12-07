#!/usr/bin/env node
// Usage: node renderer/render.cjs <shots.json> <out.mp4> [fps=24]
//        node renderer/render.cjs <shots.json> --stills <dir>   (one PNG per shot, for checking)
// Renders a 1080x1920 (9:16) short from a shot list, deterministically, frame by frame.
const http = require('http'), fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const { chromium } = require('playwright');

const [planFile, out, fpsArg] = process.argv.slice(2);
if (!planFile || !out) { console.error('usage: node renderer/render.cjs <shots.json> <out.mp4> [fps]'); process.exit(1); }
const fps = out === '--stills' ? 1 : Number(fpsArg || 24);
const root = __dirname;
const plan = JSON.parse(fs.readFileSync(planFile, 'utf8'));

const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json' };
const server = http.createServer((req, res) => {
  const p = path.join(root, decodeURIComponent(req.url.split('?')[0]).replace(/^\/+/, '') || 'index.html');
  if (!p.startsWith(root) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' });
  fs.createReadStream(p).pipe(res);
});

(async () => {
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const port = server.address().port;
  const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const page = await browser.newPage({ viewport: { width: 540, height: 960 }, deviceScaleFactor: 2 });
  page.on('pageerror', e => console.error('page error:', e.message));
  await page.goto(`http://127.0.0.1:${port}/index.html`);
  await page.waitForFunction('window.__ready === true');
  const total = await page.evaluate(p => window.loadPlan(p), plan);
  if (out === '--stills') {
    const dir = fpsArg || 'stills'; fs.mkdirSync(dir, { recursive: true }); let t = 0;
    for (let i = 0; i < plan.shots.length; i++) {
      const d = plan.shots[i].dur ?? 1; await page.evaluate(x => window.renderAt(x), t + d * .7); t += d;
      await page.locator('#stage').screenshot({ path: path.join(dir, `shot${String(i + 1).padStart(2, '0')}.png`) });
    }
    await browser.close(); server.close(); return console.log(`wrote ${plan.shots.length} stills to ${dir}`);
  }
  const frames = Math.round(total * fps);
  console.log(`${plan.shots.length} shots, ${total.toFixed(1)}s, ${frames} frames @ ${fps}fps`);

  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let i = 0; i < frames; i++) {
    await page.evaluate(t => window.renderAt(t), i / fps);
    const buf = await page.locator('#stage').screenshot({ type: 'jpeg', quality: 92 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 48 === 0) process.stdout.write(`\r${i}/${frames}`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
  await browser.close(); server.close();
  console.log(`\nwrote ${out}`);
})().catch(e => { console.error(e); process.exit(1); });
