// node render.js : exporte chaque slide des carrousels en PNG 1080 × 1350 (dossier png/).
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  const url = (c, s) => 'file://' + path.join(__dirname, 'carrousels.html') + `?c=${c}&s=${s}`;
  await p.goto(url('mode-emploi', 1)); await p.evaluate(() => document.fonts.ready);
  const N = await p.evaluate(() => window.N);
  fs.mkdirSync(path.join(__dirname, 'png'), { recursive: true });
  for (const [c, n] of Object.entries(N)) for (let s = 1; s <= n; s++) {
    await p.goto(url(c, s)); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(150);
    await p.screenshot({ path: path.join(__dirname, 'png', `${c}-${s}.png`) });
  }
  console.log(N); await b.close();
})();
