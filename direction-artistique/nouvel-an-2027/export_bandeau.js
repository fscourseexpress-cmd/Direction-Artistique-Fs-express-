// PNG transparents + animation sur fond vert (à incruster avec « Chroma key »)
const { chromium } = require('playwright'), { execFileSync } = require('child_process'), fs = require('fs'), os = require('os');
(async () => {
  const ff = process.argv[2] || 'ffmpeg', tmp = fs.mkdtempSync(os.tmpdir() + '/bandeau-');
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + __dirname + '/bandeau-video.html', { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: __dirname + '/video/bandeau-vertical-transparent.png', omitBackground: true });
  // 4 pages en parallèle
  await Promise.all([0, 1, 2, 3].map(async k => {
    const q = await b.newPage({ viewport: { width: 1080, height: 1920 } });
    await q.goto('file://' + __dirname + '/bandeau-video.html', { waitUntil: 'load' });
    await q.evaluate(() => { document.body.style.background = '#00d000'; return document.fonts.ready.then(() => 0); });
    for (let i = k; i < 240; i += 4) {
      await q.evaluate(t => at(t), i / 30);
      await q.screenshot({ path: `${tmp}/${String(i).padStart(4, '0')}.png` });
    }
  }));
  await b.close();
  execFileSync(ff, ['-y', '-loglevel', 'error', '-framerate', '30', '-i', tmp + '/%04d.png', '-vf', 'scale=out_color_matrix=bt709', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', __dirname + '/video/bandeau-anime-fond-vert.mp4']);
  fs.rmSync(tmp, { recursive: true });
})();
