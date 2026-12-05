// Render HTML files to PDF (and optionally PNG) with the pre-installed Chromium.
// Usage: node tools/render.js jobs.json
// jobs.json: [{"html": "/abs/in.html", "pdf": "/abs/out.pdf"} | {"html": ..., "png": ..., "width": 1080, "height": 1080, "scale": 1}]
const fs = require('fs');
const { chromium } = require('playwright');

(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const browser = await chromium.launch();
  for (const job of jobs) {
    const page = await browser.newPage(job.png ? {
      viewport: { width: job.width, height: job.height }, deviceScaleFactor: job.scale || 1,
    } : {});
    await page.goto('file://' + job.html, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    if (job.pdf) {
      await page.pdf({ path: job.pdf, preferCSSPageSize: true, printBackground: true, tagged: true, outline: true });
    } else {
      await page.screenshot({ path: job.png, fullPage: !!job.fullPage });
    }
    await page.close();
    process.stdout.write('.');
  }
  await browser.close();
  process.stdout.write('\n');
})().catch((e) => { console.error(e); process.exit(1); });
