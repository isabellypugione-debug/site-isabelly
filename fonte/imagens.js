// Gera as imagens dos textos. Uso: NODE_PATH=/opt/npm-tools/node_modules node fonte/imagens.js [endereco-do-texto]
// fonte/artes/<endereco>-1.html -> img/textos/<endereco>-1.webp (1080x1350, serve também para o Instagram)
// foto + titulo -> img/textos/<endereco>-capa.jpg (1200x630, aparece ao compartilhar o link)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const F = __dirname, R = path.dirname(F), D = path.join(R, 'img/textos'), so = process.argv[2];
(async () => {
  const b = await chromium.launch();
  const abre = async (html, w, h) => {
    const tmp = path.join(F, 'artes/_tmp.html'); fs.writeFileSync(tmp, '<!doctype html><meta charset="utf-8">' + html);
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.goto('file://' + tmp, { waitUntil: 'load' }); await p.evaluate(() => document.fonts.ready); return p;
  };
  const webp = async (png, q) => {
    const p = await b.newPage(); const u = await p.evaluate(async ([s, q]) => { const i = new Image(); i.src = 'data:image/png;base64,' + s; await i.decode(); const c = document.createElement('canvas'); c.width = i.width; c.height = i.height; c.getContext('2d').drawImage(i, 0, 0); return c.toDataURL('image/webp', q); }, [png.toString('base64'), q]);
    await p.close(); return Buffer.from(u.split(',')[1], 'base64');
  };
  for (const f of fs.readdirSync(path.join(F, 'artes')).filter((x) => /-\d+\.html$/.test(x) && (!so || x.startsWith(so)))) {
    const p = await abre('<link rel="stylesheet" href="_base.css">' + fs.readFileSync(path.join(F, 'artes', f), 'utf8'), 1080, 1350);
    const passa = await p.evaluate(() => { const r = document.querySelector('footer').getBoundingClientRect().top; return [...document.body.children].filter((e) => !['STYLE', 'LINK', 'FOOTER'].includes(e.tagName) && e.getBoundingClientRect().bottom > r - 14).length || [...document.querySelectorAll('body *')].some((e) => e.getBoundingClientRect().right > 1081); });
    if (passa) console.log('AVISO: conteudo passando do limite em', f);
    fs.writeFileSync(path.join(D, f.replace('.html', '.webp')), await webp(await p.screenshot(), 0.86)); await p.close();
  }
  for (const f of fs.readdirSync(path.join(F, 'conteudos')).filter((x) => !so || x.startsWith(so))) {
    const s = f.replace('.html', ''), d = JSON.parse(fs.readFileSync(path.join(F, 'conteudos', f), 'utf8').split('\n---\n')[0]);
    if (!fs.existsSync(path.join(D, s + '.webp'))) { console.log('sem foto:', s); continue; }
    const p = await abre(`<link rel="stylesheet" href="_base.css"><style>body{width:1200px;height:630px;padding:0;display:grid;grid-template-columns:1fr 470px;background:#6B3A22}div{padding:58px 40px 50px 64px;display:flex;flex-direction:column;justify-content:space-between}h1{color:#FFF7EA;font-size:${d.titulo.length > 42 ? 70 : 84}px;margin:0}span{color:#FFE08A;font-weight:600;font-size:26px}img{width:470px;height:630px;object-fit:cover;object-position:50% 20%}</style><div><span>${d.tema}</span><h1>${d.titulo}</h1><img src="../../img/logo-claro.svg" style="width:290px;height:auto"></div><img src="../../img/textos/${s}.webp">`, 1200, 630);
    await p.screenshot({ path: path.join(D, s + '-capa.jpg'), type: 'jpeg', quality: 84 }); await p.close();
  }
  if (!so) { // capa do kit, com o vinil
    const h = fs.readFileSync(path.join(F, 'home/body.part'), 'utf8').match(/<div class="single revela"[\s\S]*?\n    <\/div>/)[0].replace(/src(set)?="img/g, 'src$1="../../img').replace(/, img/g, ', ../../img').replace('revela', '').replace(/loading="lazy"/g, '');
    const p = await abre(`<link rel="stylesheet" href="../../styles.css"><style>body{background:transparent!important;width:760px;padding:30px}body::after{display:none!important}.single{width:560px!important;max-width:none!important}.capa .tit{font-size:56px!important}.capa .preco-selo{font-size:54px!important}.vinil{animation:none!important}</style>${h}`, 760, 640);
    await p.waitForTimeout(400); fs.writeFileSync(path.join(R, 'img/kit-capa-47.webp'), await webp(await p.screenshot({ omitBackground: true }), 0.86)); await p.close();
  }
  fs.rmSync(path.join(F, 'artes/_tmp.html'), { force: true }); await b.close(); console.log('imagens ok');
})();
