// png/<id>-story.png (fond) et png/<id>-transparent.png (à poser sur une photo)
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 2000 } });
  await p.goto('file://' + __dirname + '/bonne-annee.html', { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  const n = { a: '1-elle-demarre-fort', b: '2-colis-2027', c: '3-cest-parti' };
  console.log(await p.evaluate(() => [...document.querySelectorAll('.crea>*:not(.bg):not(svg)')].filter(e => { const r = e.getBoundingClientRect(); return r.right > 1040 || r.left < 30 }).map(e => e.textContent.slice(0, 30) + ' ' + e.getBoundingClientRect().right)));
  for (const i in n) await p.locator('#' + i).screenshot({ path: `${__dirname}/png/${n[i]}-story.png` });
  await p.evaluate(() => { document.body.classList.add('nobg'); document.querySelectorAll('.crea').forEach(e => e.classList.add('nobg')); });
  for (const i in n) await p.locator('#' + i).screenshot({ path: `${__dirname}/png/${n[i]}-transparent.png`, omitBackground: true });
  await b.close();
})();
