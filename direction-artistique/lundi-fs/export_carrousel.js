const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 1400 } });
  await p.goto('file://' + __dirname + '/carrousel.html', { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  for (let i = 1; i < 6; i++) await p.locator('#s' + i).screenshot({ path: `${__dirname}/png/carrousel/lundi-${i}.jpg`, type: 'jpeg', quality: 92 });
  await b.close();
})();
