const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 2700, height: 1120 } });
  for (const f of fs.readdirSync('svg').sort()) {
    await pg.goto('file://' + path.resolve('svg/' + f));
    await pg.screenshot({ path: 'art/' + f.replace('.svg', '.png'), clip: { x: 0, y: 0, width: 2700, height: 1120 } });
  }
  await b.close();
})();
