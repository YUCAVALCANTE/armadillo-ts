// Gera os PNG a partir dos SVG já gravados em img/: ícones (48, 180, 192, 512 e maskable) e a imagem de compartilhamento.
// Uso: node ferramentas/arte/png.mjs   (precisa do Playwright; também roda por renderizar.py --png)
import { createRequire } from 'node:module';
import { readFileSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import path from 'node:path';

const { chromium } = createRequire(import.meta.url)('playwright');
const RAIZ = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const url = (f, tipo) => `data:${tipo};base64,${readFileSync(path.join(RAIZ, f)).toString('base64')}`;
const img = f => url(`img/${f}`, 'image/svg+xml'), fonte = f => url(`fontes/${f}.woff2`, 'font/woff2');

const b = await chromium.launch(), p = await b.newPage();
async function grava(nome, w, h, html) {
  await p.setViewportSize({ width: w, height: h });
  await p.setContent(`<style>*{margin:0;box-sizing:border-box}body{width:${w}px;height:${h}px;overflow:hidden;position:relative}img{position:absolute}</style>${html}`);
  await p.evaluate(() => Promise.all([document.fonts.ready, ...[...document.images].map(i => i.decode())]));
  writeFileSync(path.join(RAIZ, 'img', nome), await p.screenshot({ omitBackground: true }));
}
for (const [nome, q] of [['favicon-48.png', 48], ['icone-192.png', 192], ['icone-512.png', 512]]) await grava(nome, q, q, `<img src="${img('icone.svg')}" width="${q}" height="${q}">`);
// iOS e Android recortam os cantos: fundo cheio, com o desenho dentro da área segura
for (const [nome, q, k] of [['apple-touch-icon.png', 180, 0.96], ['icone-maskable-512.png', 512, 0.82]]) await grava(nome, q, q, `<div style="position:absolute;inset:0;background:#14172f"></div><img src="${img('icone.svg')}" width="${q * k}" height="${q * k}" style="left:${(q * (1 - k)) / 2}px;top:${(q * (1 - k)) / 2}px">`);

await grava('og.png', 1200, 630, `<style>
  @font-face{font-family:T;font-weight:700;src:url(${fonte('cormorant-garamond-latin-700-normal')})} @font-face{font-family:X;font-weight:600;src:url(${fonte('inter-latin-600-normal')})}
  body{background:#14172f url(${img('ui/pedra.svg')})} .luz{position:absolute;inset:0;background:radial-gradient(circle at 895px 270px,#f0b44a40,transparent 430px)}
  h1{position:absolute;left:64px;top:164px;font:700 106px/1 T;color:#f3efe6;letter-spacing:-.01em} h1 b{color:#f0b44a} p{position:absolute;left:68px;font:600 33px/1.35 X;color:#f3efe6;width:480px} .cf{top:104px;font-size:24px;color:#f5c46a}
</style><div class="luz"></div><img src="${img('cenas/rosacea.svg')}" width="560" height="560" style="left:616px;top:-18px"><img src="${img('cenas/prateleira.svg')}" id="and" style="left:560px;bottom:0;width:640px"><img src="${img('bichos/armadillo.svg')}" style="left:640px;bottom:76px;width:440px">
<p class="cf">Code Fauna</p><h1>Armadillo<b>.ts</b></h1><p style="top:300px">Curso grátis de TypeScript e React, com código de verdade no navegador</p>`);
await b.close();
console.log('PNG gravados em img/');
