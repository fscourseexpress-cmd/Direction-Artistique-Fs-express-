// node render-partenaires.js ["Nom 1" "Nom 2" ...] : carte générique + une carte personnalisée par nom donné.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  const jobs = [['', 'voeux-partenaires-2027.png'], ...process.argv.slice(2).map(n => [n, 'voeux-2027-' + n.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^\w]+/g, '-').replace(/^-|-$/g, '').toLowerCase() + '.png'])];
  for (const [n, out] of jobs) {
    await p.goto('file://' + path.join(__dirname, 'partenaires.html') + (n ? '?n=' + encodeURIComponent(n) : ''));
    await p.waitForSelector('body[data-ok]'); await p.waitForTimeout(200);
    await p.screenshot({ path: path.join(__dirname, 'png-v2', out) });
  }
  await b.close();
})();
