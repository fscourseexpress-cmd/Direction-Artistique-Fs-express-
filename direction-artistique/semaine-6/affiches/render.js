// node render.js : exporte les 7 affiches du jour (1080 × 1350) et leur version story (1080 × 1920) en PNG.
const { chromium } = require('playwright');
const path = require('path');
const J = ['1-lundi-28', '2-mardi-29', '3-mercredi-30', '4-jeudi-31', '5-vendredi-1er', '6-samedi-2', '7-dimanche-3'];
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (let d = 1; d <= 7; d++) {
    await p.goto('file://' + path.join(__dirname, 'affiche.html') + '?d=' + d);
    await p.waitForSelector('body[data-ok]'); await p.waitForTimeout(200);
    await p.screenshot({ path: path.join(__dirname, 'png', `affiche-${J[d - 1]}.png`) });
  }
  // version story 1080 × 1920 (zones hautes et basses laissées libres pour l’interface)
  await p.setViewportSize({ width: 1080, height: 1920 });
  for (let d = 1; d <= 7; d++) {
    await p.goto('file://' + path.join(__dirname, 'affiche.html') + '?s=1&d=' + d);
    await p.waitForSelector('body[data-ok]'); await p.waitForTimeout(200);
    await p.screenshot({ path: path.join(__dirname, 'png-story', `story-${J[d - 1]}.png`) });
  }
  await b.close();
})();
