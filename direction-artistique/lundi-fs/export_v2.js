const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1700, height: 1000 } });
  await p.goto('file://' + __dirname + '/lundi-v2.html', { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  for (const id of ['story', 'bandeau', 'post'])
    await p.locator('#' + id).screenshot({ path: `${__dirname}/png/lundi-fs-${id}.jpg`, type: 'jpeg', quality: 92 });
  await b.close();
})();
