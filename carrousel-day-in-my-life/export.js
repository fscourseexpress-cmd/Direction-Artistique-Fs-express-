// Exporte chaque slide de carrousel.html en PNG 1080×1350 dans png/ et signale les textes qui débordent.
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

(async () => {
  const out = path.join(__dirname, 'png');
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1200, height: 1500 } });
  await page.goto('file://' + path.join(__dirname, 'carrousel.html'), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  const slides = await page.$$('.slide');
  for (const [i, s] of slides.entries()) {
    const id = await s.getAttribute('id');
    // Débordements : un bloc qui sort de la slide
    const hors = await s.evaluate(el => {
      const r = el.getBoundingClientRect();
      return [...el.querySelectorAll('.abs, .ph, .cut')].filter(c => {
        const b = c.getBoundingClientRect();
        return b.right > r.right + 1 || b.bottom > r.bottom + 1 || b.left < r.left - 1;
      }).map(c => c.className + ': ' + (c.textContent || '').trim().slice(0, 40));
    });
    if (hors.length) console.log(id, 'déborde :', hors);
    await s.screenshot({ path: path.join(out, `${String(i + 1).padStart(2, '0')}-${id}.png`) });
  }
  await browser.close();
  console.log(slides.length, 'PNG exportés');
})();
