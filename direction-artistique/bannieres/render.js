// node render.js : exporte la bannière en PNG (couverture Facebook et post Instagram), en taille réelle et en x2.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  for (const [f, w, h] of [['fb', 1640, 624], ['ig', 1080, 1350]]) {
    for (const s of [1, 2]) {
      const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: s });
      await p.goto('file://' + path.join(__dirname, 'journee.html') + '?f=' + f);
      await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
      await p.screenshot({ path: path.join(__dirname, `journee-fs-${f}${s === 2 ? '@2x' : ''}.png`) });
      await p.close();
    }
  }
  await b.close();
})();
