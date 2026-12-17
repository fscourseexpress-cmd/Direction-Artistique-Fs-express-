// node render.js : rend les 3 cartes de fin (MP4 3,5 s + PNG de la dernière image).
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
const FPS = 30, DUR = 3.5;
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const v of ['decouverte', 'nurturing', 'conversion']) {
    await page.goto('file://' + path.join(__dirname, 'endcard.html') + '?v=' + v, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready); await page.waitForTimeout(800);
    const out = path.join(__dirname, `fin-${v}.mp4`);
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
      '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '14', '-preset', 'slow', '-c:a', 'aac', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let i = 0; i < FPS * DUR; i++) {
      await page.evaluate((t) => window.setT(t), i / FPS);
      const jpg = await page.screenshot({ type: 'jpeg', quality: 100 });
      if (!ff.stdin.write(jpg)) await new Promise((r) => ff.stdin.once('drain', r));
    }
    ff.stdin.end(); await new Promise((r) => ff.on('close', r));
    await page.evaluate(() => window.setT(10));
    await page.screenshot({ path: path.join(__dirname, `fin-${v}.png`) });
    console.log(v, 'ok');
  }
  await browser.close();
})();
