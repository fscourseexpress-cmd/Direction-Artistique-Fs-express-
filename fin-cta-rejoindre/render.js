// Rend index.html image par image (30 i/s, 5 s), encode le MP4 avec ffmpeg et exporte l'affiche fixe (PNG).
// Usage : node render.js   → rejoignez-fs-express.mp4 + affiche-rejoignez-fs-express.png
//         REVIEW_DIR=/chemin node render.js   (écrit aussi quelques images de contrôle)
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

const FPS = 30;
const DURATION = 5.0;
const OUT = path.join(__dirname, 'rejoignez-fs-express.mp4');
const REVIEW = process.env.REVIEW_DIR;
const REVIEW_AT = [0.5, 1.0, 1.4, 2.0];

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(__dirname, 'index.html') , { waitUntil: 'networkidle' });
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
  // affiche fixe : l'état final de l'animation
  await page.evaluate((tt) => window.setT(tt), DURATION);
  await page.screenshot({ path: path.join(__dirname, 'affiche-rejoignez-fs-express.png') });
  await new Promise((r) => ff.on('close', r));
  await browser.close();
  console.log('MP4 :', OUT);
})().catch((e) => { console.error(e); process.exit(1); });
