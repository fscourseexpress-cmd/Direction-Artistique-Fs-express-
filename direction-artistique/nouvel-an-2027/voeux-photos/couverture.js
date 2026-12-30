const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1100, height: 1400 }, deviceScaleFactor: 2 });
  await p.goto('file://' + __dirname + '/couverture.html', { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  for (const [i, n] of [['ca', 'A-claire'], ['cb', 'B-bleue']]) await p.locator('#' + i).screenshot({ path: `${__dirname}/png/couverture-${n}.jpg`, type: 'jpeg', quality: 98 });
  await b.close();
})();
