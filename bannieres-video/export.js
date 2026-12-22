// Exporte chaque cadre de banniere.html en PNG à fond transparent.
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 2000, height: 2000 } });
  await page.goto('file://' + path.join(__dirname, 'banniere.html'), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  for (const el of await page.$$('.cadre')) {
    const id = await el.getAttribute('id');
    await el.screenshot({ path: path.join(__dirname, id + '.png'), omitBackground: true });
  }
  await browser.close();
  console.log('ok');
})();
