// node render-bonne-annee.js : exporte l'affiche festive « Bonne année 2027 » en post (1080 × 1350) et en story (1080 × 1920).
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  for (const [h, s, out] of [[1350, '', 'bonne-annee-2027-post.png'], [1920, '?s=1', 'bonne-annee-2027-story.png']]) {
    const p = await b.newPage({ viewport: { width: 1080, height: h } });
    await p.goto('file://' + path.join(__dirname, 'bonne-annee.html') + s);
    await p.waitForSelector('body[data-ok]'); await p.waitForTimeout(300);
    await p.screenshot({ path: path.join(__dirname, 'png-v2', out) });
    await p.close();
  }
  await b.close();
})();
