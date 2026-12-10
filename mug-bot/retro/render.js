const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1200, height: 1000 } });
  const only = process.argv.slice(2);
  for (const f of fs.readdirSync('svg').sort()) {
    if (only.length && !only.includes(f.replace('.svg',''))) continue;
    const src = fs.readFileSync('svg/' + f, 'utf8'); const m = src.match(/width="(\d+)" height="(\d+)"/);
    await pg.setViewportSize({ width: +m[1], height: +m[2] });
    fs.writeFileSync('page.html', `<html><body style="margin:0">${src}</body></html>`);
    await pg.goto('file://' + path.resolve('page.html')); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(150);
    await pg.evaluate(() => { for (const g of document.querySelectorAll('g[data-max]')) { const m=+g.dataset.max,x=+g.dataset.x,y=+g.dataset.y,w=g.getBBox().width; if (w>m){const k=m/w; g.setAttribute('transform',`translate(${x},${y}) scale(${k}) translate(${-x},${-y})`);} } });
    await pg.screenshot({ path: 'art/' + f.replace('.svg', '.png'), clip: { x: 0, y: 0, width: +m[1], height: +m[2] } });
  }
  await b.close();
})();
