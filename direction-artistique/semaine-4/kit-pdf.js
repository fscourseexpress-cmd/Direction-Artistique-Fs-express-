// Exporte html/kit.html en PDF A4 + un aperçu PNG par page.
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'html', 'kit.html'));
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(800);
  fs.mkdirSync(path.join(__dirname, 'kit'), { recursive: true });
  await p.pdf({ path: path.join(__dirname, 'kit', 'Kit-Noel-du-vendeur-FS-Express.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true });
  const pages = await p.$$('.pg');
  const over = await p.$$eval('.pg', ps => ps.map((pg, i) => {
    const r = pg.getBoundingClientRect(); const f = pg.querySelector('footer').getBoundingClientRect();
    let max = 0; pg.querySelectorAll(':scope > *:not(footer):not(.ghostk)').forEach(e => { max = Math.max(max, e.getBoundingClientRect().bottom); });
    return max > f.top - 4 ? `page ${i + 1} : contenu sur le pied de page (${Math.round(max - f.top)} px)` : null;
  }).filter(Boolean));
  for (let i = 0; i < pages.length; i++) await pages[i].screenshot({ path: path.join(__dirname, 'kit', `apercu-p${i + 1}.png`) });
  console.log(over.length ? over.join('\n') : 'aucun débordement', '·', pages.length, 'pages');
  await b.close();
})();
