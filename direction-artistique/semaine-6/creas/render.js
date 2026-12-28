// node render.js : exporte les couvertures des 8 vidéos et les questions à l'écran (PNG transparents 1080 × 1920), plus deux aperçus.
const { chromium } = require('playwright');
const path = require('path');
const V = ['LU-V', 'MA-V', 'ME-V1', 'ME-V2', 'JE-V', 'VE-V', 'SA-V', 'DI-V'];
const Q = ['LU-V', 'MA-V', 'ME-V1', 'ME-V2', 'JE-V', 'VE-V', 'SA-V', 'DI-V-1', 'DI-V-2', 'DI-V-3'];
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  const go = async (file, qs, out, transparent) => {
    await p.goto('file://' + path.join(__dirname, file) + qs);
    await p.waitForSelector('body[data-ok]'); await p.waitForTimeout(200);
    await p.screenshot({ path: path.join(__dirname, 'png', out), omitBackground: transparent });
  };
  for (const v of V) await go('couverture-v2.html', '?v=' + v, `couverture-${v}.png`, true);
  for (const q of Q) await go('question.html', '?q=' + q, `question-${q}.png`, true);
  await go('couverture-v2.html', '?v=LU-V&bg=26-equipe-formation.jpg', 'apercu-couverture.png', false);
  await go('question.html', '?q=MA-V&bg=26-equipe-formation.jpg', 'apercu-question.png', false);
  await b.close();
})();
