// node render.js : exporte les bannières en PNG transparents 1080 × 1920 (png/), plus des aperçus sur fond gris (apercu/).
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const d of ['png', 'apercu']) fs.mkdirSync(path.join(__dirname, d), { recursive: true });
  for (const s of ['a', 'b']) for (let q = 1; q <= 10; q++) for (const prev of [0, 1]) {
    await p.goto('file://' + path.join(__dirname, 'bannieres.html') + `?q=${q}&s=${s}${prev ? '&preview=1' : ''}`, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    const n = `question-${String(q).padStart(2, '0')}-style-${s.toUpperCase()}.png`;
    await p.screenshot({ path: path.join(__dirname, prev ? 'apercu' : 'png', n), omitBackground: !prev });
  }
  await b.close();
})();
