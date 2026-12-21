// node pdf.js : imprime pdf/planning.html en PDF A4 (Content-planning-21-27-dec.pdf).
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + path.join(__dirname, 'pdf', 'planning.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: path.join(__dirname, 'Content-planning-21-27-dec.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="font:8px Inter,sans-serif;color:#4f6370;width:100%;padding:0 13mm;display:flex;justify-content:space-between"><span>FS Express · Content planning 21–27 décembre</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>' });
  await b.close();
})();
