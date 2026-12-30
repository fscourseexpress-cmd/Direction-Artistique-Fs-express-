const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1100, height: 1400 }, deviceScaleFactor: 2 });
  await p.goto('file://' + __dirname + '/carrousel.html', { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  for (let i = 0; i < 6; i++) await p.locator('#s' + i).screenshot({ path: `${__dirname}/png/voeux-${i + 1}.jpg`, type: 'jpeg', quality: 93 });
  await b.close();
})();
