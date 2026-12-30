// png/fin-vous-vendez-on-livre.png (2160 x 3840) et fin-vous-vendez-on-livre.mp4 (6 s, 1080 x 1920)
const { chromium } = require('playwright'), { execFileSync } = require('child_process'), fs = require('fs'), os = require('os');
(async () => {
  const tmp = fs.mkdtempSync(os.tmpdir() + '/fin-'), b = await chromium.launch(), N = 180, url = 'file://' + __dirname + '/fin.html';
  const open = async s => { const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: s }); await p.goto(url, { waitUntil: 'load' }); await p.evaluate(() => document.fonts.ready.then(() => 0)); return p; };
  await (await open(2)).screenshot({ path: __dirname + '/png/fin-vous-vendez-on-livre.png' });
  await Promise.all([0, 1, 2, 3].map(async k => {
    const p = await open(1);
    for (let i = k; i < N; i += 4) { await p.evaluate(t => at(t), i / 30); await p.screenshot({ path: `${tmp}/${String(i).padStart(4, '0')}.png` }); }
  }));
  await b.close();
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', '30', '-i', tmp + '/%04d.png', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-shortest', '-vf', 'scale=out_color_matrix=bt709', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-movflags', '+faststart', __dirname + '/fin-vous-vendez-on-livre.mp4']);
  fs.rmSync(tmp, { recursive: true });
})();
