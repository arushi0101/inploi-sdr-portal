const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('https://inploi-funnel-live.vercel.app/', { waitUntil: 'networkidle', timeout: 120000 });
  await p.waitForTimeout(8000);
  const out = await p.evaluate(() => { const s = dash.data('funnel'); return s; });
  require('fs').writeFileSync(process.argv[2], JSON.stringify(out));
  await b.close();
})();
