// node presentation.js : imprime presentation.html en PDF 16:9 (Micro-trottoir-des-fetes.pdf).
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
  await p.goto('file://' + path.join(__dirname, 'presentation.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: path.join(__dirname, 'Micro-trottoir-des-fetes.pdf'), width: '1280px', height: '720px', printBackground: true, preferCSSPageSize: true });
  await b.close();
})();
