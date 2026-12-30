const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1700, height: 2000 }, deviceScaleFactor: 1 });
  await p.goto('file://' + __dirname + '/fete.html', { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  await p.locator('#h').screenshot({ path: __dirname + '/png/fete/banniere-horizontale.png' });
  await p.locator('#v').screenshot({ path: __dirname + '/png/fete/story.png' });
  // bandeau vidéo : plein cadre 1080 x 1920, fond transparent
  await p.setViewportSize({ width: 1080, height: 1920 });
  await p.evaluate(() => { document.body.style.background = 'transparent'; document.getElementById('h').remove(); document.getElementById('v').remove();
    Object.assign(document.getElementById('b').style, { position: 'absolute', left: '56px', top: '1300px' }); });
  await p.screenshot({ path: __dirname + '/png/fete/bandeau-video-transparent.png', omitBackground: true });
  await b.close();
})();
