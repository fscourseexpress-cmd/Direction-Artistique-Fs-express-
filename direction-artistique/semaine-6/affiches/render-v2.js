// node render-v2.js : exporte les 7 affiches v2 en post (1080 × 1350) et en story (1080 × 1920).
const { chromium } = require('playwright');
const path = require('path');
const J = ['1-lundi-28', '2-mardi-29', '3-mercredi-30', '4-jeudi-31', '5-vendredi-1er', '6-samedi-2', '7-dimanche-3'];
(async () => {
  const b = await chromium.launch();
  for (const [h, s, dir, pre] of [[1350, 0, 'png-v2', 'affiche'], [1920, 1, 'png-v2-story', 'story']]) {
    const p = await b.newPage({ viewport: { width: 1080, height: h } });
    for (let d = 1; d <= 7; d++) {
      await p.goto('file://' + path.join(__dirname, 'v2.html') + `?d=${d}${s ? '&s=1' : ''}`);
      await p.waitForSelector('body[data-ok]'); await p.waitForTimeout(250);
      await p.screenshot({ path: path.join(__dirname, dir, `${pre}-${J[d - 1]}.png`) });
    }
    await p.close();
  }
  await b.close();
})();
