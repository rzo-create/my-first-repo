const {chromium} = require('playwright');
const fs = require('fs');
(async () => {
  const html = fs.readFileSync(require('path').join(__dirname, '..', 'getty-alt.html'), 'utf8');
  const extra = `<style>
    .wrap{max-width:900px!important;padding-block:36px 36px!important}
    section{grid-template-columns:1fr!important;gap:24px!important}
    .pair{gap:28px!important}
    [hidden]{display:none!important}
  </style>`;
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 900, height: 600}, deviceScaleFactor: 2});
  await p.setContent('<!doctype html><meta charset=utf-8><body>' + html + extra);
  await p.waitForTimeout(3000);
  for (const [i, name] of [[0, require('path').join(__dirname, '..', 'proof', 'getty-alt-A.png')], [1, require('path').join(__dirname, '..', 'proof', 'getty-alt-B.png')], [2, require('path').join(__dirname, '..', 'proof', 'getty-alt-C.png')]]) {
    await p.evaluate((i) => document.querySelectorAll('section').forEach((s, j) => { s.hidden = j !== i; }), i);
    await p.screenshot({path: name, fullPage: true});
  }
  await b.close();
})();
