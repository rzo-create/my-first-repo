const {chromium} = require('playwright');
const fs = require('fs');
(async () => {
  const html = fs.readFileSync(require('path').join(__dirname,'..','getty-tshirt.html'), 'utf8');
  const extra = `<style>
    .recipe,.tips,footer{display:none!important}
    header .lead{display:none!important}
    .wrap{max-width:900px!important;padding-block:36px 40px!important}
    .ways{grid-template-columns:1fr!important;border-bottom:0!important;padding-block:28px 0!important}
    .pair{gap:28px!important}
    .way h2{font-size:18px!important}
    .proof-note{font-family:var(--f-body);color:var(--mute);font-size:14px;margin:8px 0 0}
  </style>`;
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 900, height: 600}, deviceScaleFactor: 2});
  await p.setContent('<!doctype html><meta charset=utf-8><body>' + html + extra);
  await p.evaluate(() => {
    const n = document.createElement('p');
    n.className = 'proof-note';
    n.textContent = 'デザイン確認用のイメージです。色味・サイズは実際の刷り上がりと異なります。';
    document.querySelector('header').appendChild(n);
    document.querySelector('header .eyebrow').textContent = 'すぱげってぃー AND ONE · オリジナルTシャツ';
    document.querySelector('header h1').innerHTML = 'ゲッティー Tシャツ <em>デザイン案</em>';
    document.querySelectorAll('.way h2').forEach(h => { h.innerHTML = '<b>' + h.querySelector('b').textContent + '</b>'; });
  });
  await p.waitForTimeout(3000);
  const ways = await p.$$('.way');
  for (const [i, name] of [[0, require('path').join(__dirname,'..','proof','getty-black.png')], [1, require('path').join(__dirname,'..','proof','getty-white.png')]]) {
    await p.evaluate((i) => document.querySelectorAll('.way').forEach((w, j) => { w.hidden = j !== i; }), i);
    await p.screenshot({path: name, fullPage: true});
  }
  await b.close();
})();
