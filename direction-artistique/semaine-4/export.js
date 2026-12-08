// Usage : node export.js            (exporte toutes les pages de html/ dans png/)
//         node export.js 2-mardi    (une seule page)
// Chaque bloc [data-name] devient un PNG à sa taille (1080 x 1350 ou 1080 x 1920).
// Les calques (« calque » dans le nom) sont exportés sur fond transparent.
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

(async () => {
  const only = process.argv[2];
  const out = path.join(__dirname, 'png');
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  const files = fs.readdirSync(path.join(__dirname, 'html')).filter((f) => f.endsWith('.html') && (!only || f.startsWith(only)));
  const issues = [];
  for (const f of files) {
    await page.goto('file://' + path.join(__dirname, 'html', f), { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(600);
    // Signale le texte qui sort de son visuel ou passe sous la pastille d'appel à l'action.
    issues.push(...(await page.evaluate(() => {
      const r = [];
      document.querySelectorAll('[data-name]').forEach((s) => {
        const b = s.getBoundingClientRect();
        const pill = s.querySelector(':scope > .pill');
        const pb = pill && pill.getBoundingClientRect();
        s.querySelectorAll('.main .t, .main .body, .main .kick, .main .c3, .main .bb, .main .tli, .main .ribbon').forEach((e) => {
          const x = e.getBoundingClientRect();
          if (!x.width || !x.height) return;
          if (x.right > b.right + 1 || x.bottom > b.bottom + 1 || x.left < b.left - 1) r.push(s.dataset.name + ' : déborde (' + e.className + ')');
          else if (pb && x.bottom > pb.top + 2 && x.top < pb.bottom && !e.closest('.pill')) r.push(s.dataset.name + ' : touche la pastille (' + (e.className.baseVal ?? e.className) + ')');
        });
      });
      return [...new Set(r)];
    })));
    const items = page.locator('[data-name]');
    const n = await items.count();
    for (let i = 0; i < n; i++) {
      const el = items.nth(i);
      const name = await el.getAttribute('data-name');
      await el.scrollIntoViewIfNeeded();
      await page.waitForTimeout(150);
      await el.screenshot({ path: path.join(out, name + '.png'), omitBackground: name.includes('calque') });
    }
    console.log(f, ':', n, 'PNG');
  }
  console.log(issues.length ? issues.join('\n') : 'aucun débordement');
  await browser.close();
})().catch((e) => { console.error(e); process.exit(1); });
