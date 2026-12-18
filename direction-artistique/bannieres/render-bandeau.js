// node render-bandeau.js : exporte les bandeaux vidéo en PNG transparent 1080 × 1920, plus un aperçu sur photo.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  const go = async (qs, out, transparent) => {
    await p.goto('file://' + path.join(__dirname, 'bandeau.html') + qs);
    await p.waitForSelector('body[data-ok]'); await p.waitForTimeout(200);
    await p.screenshot({ path: path.join(__dirname, out), omitBackground: transparent });
  };
  for (const v of ['1', '2', '3']) {
    await go('?v=' + v, `bandeau-bonne-journee-${v}.png`, true);
    await go('?v=' + v + '&bg=26-equipe-formation.jpg', `apercu-bandeau-${v}.jpg`.replace('.jpg', '.png'), false);
  }
  await b.close();
})();
