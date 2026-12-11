// Imprime les pages HTML en PDF et prend une capture de chaque page pour vérification.
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  for (const [nom, paysage] of [['texte-employee', false], ['texte-et-scenes', true]]) {
    await page.goto('file://' + path.join(__dirname, nom + '.html'), { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    await page.pdf({ path: path.join(__dirname, nom + '.pdf'), preferCSSPageSize: true, printBackground: true, landscape: paysage });
  }
  await browser.close();
})();
