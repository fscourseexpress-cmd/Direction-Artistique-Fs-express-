// Rend index.html image par image (30 i/s, 6 s) et encode le MP4 avec ffmpeg.
// Usage : node render.js            → a-suivre-partie-2.mp4
//         PARTIE=3 node render.js   → a-suivre-partie-3.mp4
//         REVIEW_DIR=/chemin node render.js   (écrit aussi quelques images de contrôle)
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

const FPS = 30;
const DURATION = 6.0;
const PARTIE = process.env.PARTIE || '2';
const OUT = path.join(__dirname, `a-suivre-partie-${PARTIE}.mp4`);
const REVIEW = process.env.REVIEW_DIR;
const REVIEW_AT = [0.4, 1.0, 1.5, 2.4, 3.0, 5.0];

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(__dirname, 'index.html') + '?partie=' + PARTIE, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);

  const ff = spawn('ffmpeg', [
    '-y', '-loglevel', 'error',
    '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
    '-f', 'lavfi', '-i', 'anullsrc=channel_layout=stereo:sample_rate=44100',
    '-shortest', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium',
    '-c:a', 'aac', '-movflags', '+faststart', OUT,
  ], { stdio: ['pipe', 'inherit', 'inherit'] });

  const faits = new Set();
  for (let i = 0; i < Math.round(FPS * DURATION); i++) {
    const t = i / FPS;
    await page.evaluate((tt) => window.setT(tt), t);
    const jpg = await page.screenshot({ type: 'jpeg', quality: 95 });
    if (REVIEW) {
      const k = REVIEW_AT.find((r) => Math.abs(r - t) < 0.5 / FPS && !faits.has(r));
      if (k !== undefined) { faits.add(k); fs.writeFileSync(path.join(REVIEW, `t${k.toFixed(1)}.jpg`), jpg); }
    }
    if (!ff.stdin.write(jpg)) await new Promise((r) => ff.stdin.once('drain', r));
  }
  ff.stdin.end();
  await new Promise((r) => ff.on('close', r));
  await browser.close();
  console.log('MP4 :', OUT);
})().catch((e) => { console.error(e); process.exit(1); });
