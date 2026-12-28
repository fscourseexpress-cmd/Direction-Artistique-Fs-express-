const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1700, height: 1000 }, deviceScaleFactor: 2 });
  await p.goto('file://' + __dirname + '/lundi.html', { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  console.log('Archivo chargée :', await p.evaluate(() => [...document.fonts].some(f => f.family.includes('Archivo') && f.status === 'loaded')));
  await p.locator('#v').screenshot({ path: __dirname + '/png/lundi-fs-vertical.png' });
  await p.locator('#h').screenshot({ path: __dirname + '/png/lundi-fs-banniere.png' });
  await b.close();
})();
