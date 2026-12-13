// Screenshot every .ab artboard (by id) in an HTML file to <outdir>/<id>.png
const { chromium } = require('playwright');
(async () => {
  const [, , html, out, scale] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 1400 }, deviceScaleFactor: Number(scale || 1) });
  await p.goto('file://' + html); await p.waitForTimeout(600);
  const ids = await p.$$eval('.ab', els => els.map(e => e.id));
  for (const id of ids) await p.locator('#' + id).screenshot({ path: `${out}/${id}.png` });
  console.log(ids.length, 'shots');
  await b.close();
})();
