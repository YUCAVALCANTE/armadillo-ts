// Armadillo.ts · a verdade do conteúdo, no compilador e no React de verdade (o mesmo motor do jogo, num Chromium):
//  1. todo trecho de código dos cartões e perguntas compila sem erro, ou mostra exatamente os erros que a lição diz mostrar;
//  2. nas bancadas, a "linha recusada" é a única com erro e a mensagem é a que o jogo mostra; cada peça de "encaixe" cabe ou não cabe;
//  3. em cada missão de código, a base NÃO passa e a solução passa, nos dois idiomas; nenhum mutante sobrevive aos testes da solução.
// Uso: node testes/oficina.mjs http://localhost:8765/ [01,05]   (servidor na raiz do repositório)
import { createRequire } from 'module';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const { chromium } = createRequire(import.meta.url)('playwright');
const BASE = (process.argv[2] || 'http://localhost:8765/').replace(/\/?$/, '/'), SO = process.argv[3]?.split(',');
const RAIZ = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
const ler = f => JSON.parse(fs.readFileSync(path.join(RAIZ, f), 'utf8'));
const nums = SO || Array.from({ length: 10 }, (_, i) => String(i + 1).padStart(2, '0'));
const exs = nums.flatMap(n => ler(`conteudo/jogo/mundo-${n}.json`)).flatMap(u => u.exercicios);
const trechos = SO ? nums.flatMap(n => (fs.existsSync(path.join(RAIZ, `testes/trechos-${n}.json`)) ? ler(`testes/trechos-${n}.json`) : ler('testes/trechos.json').filter(t => t.onde.startsWith(`m${n}`)))) : ler('testes/trechos.json');
let oks = 0, falhas = 0;
const ok = (c, m) => { if (c) oks++; else { falhas++; console.log('  FALHOU:', m); } };

const b = await chromium.launch(), p = await b.newPage();
p.on('pageerror', e => ok(false, `PAGEERROR ${e.message}`));
await p.goto(`${BASE}404.html`);
await p.evaluate(async base => { window.O = await import(`${base}js/jogo/oficina.js`); const b = document.createElement('base'); b.href = base; document.head.prepend(b); window.Q = document.createElement('div'); document.body.append(Q); }, BASE);
const compilar = (arquivos, react, opcoes) => p.evaluate(x => window.O.compilar(x), { arquivos, editaveis: Object.keys(arquivos), principal: Object.keys(arquivos)[0], react, opcoes: opcoes || undefined, provas: [] });
const msg = e => `${e.arquivo}:${e.linha} TS${e.cod} ${e.msg.map(m => m.en).join(' > ')}`;

for (const t of trechos) for (const lg of ['pt', 'en']) {
  const r = await compilar({ [t.arquivo]: t.codigo[lg] }, t.react, t.opcoes);
  if (r.falha) { ok(false, `${t.onde} ${r.falha}`); continue; }
  if (t.linha) {
    const ex = exs.find(e => e.id === t.onde), dita = ex.bancada.erro?.[lg];
    ok(r.erros.length === 1 && r.erros[0].linha === t.linha && r.erros[0].cod === t.erra, `${t.onde} (${lg}): esperava só TS${t.erra} na linha ${t.linha}; veio ${r.erros.map(msg).join(' | ') || 'nenhum'}`);
    if (dita && r.erros[0]) ok(r.erros[0].msg.some(m => m.en === dita), `${t.onde} (${lg}): a mensagem é "${r.erros[0].msg.map(m => m.en).join(' > ')}", o jogo mostra "${dita}"`);
  } else ok(JSON.stringify([...new Set(r.erros.map(e => e.cod))].sort((a, c) => a - c)) === JSON.stringify(t.erra), `${t.onde} (${lg}): esperava ${JSON.stringify(t.erra)}; veio ${r.erros.map(msg).join(' | ') || 'nenhum erro'}`);
}
for (const ex of exs.filter(e => e.bancada?.tipo === 'encaixe')) for (const lg of ['pt', 'en']) for (const it of ex.bancada.itens) {
  const nome = ex.bancada.alvo[lg].match(/(?:type|interface) (\w+)(?=[^\n]*$|[\s\S]*$)/g).pop().split(' ')[1];
  const r = await compilar({ '/App.tsx': `${ex.trecho?.[lg] || ''}\n${ex.bancada.alvo[lg]}\nexport const _x: ${nome} = ${it.codigo[lg]};\n` }, !!ex.react, ex.opcoes);
  ok((r.erros?.length === 0) === it.cabe, `${ex.id} (${lg}) ${it.codigo[lg]}: ${it.cabe ? 'devia caber' : 'não devia caber'}; ${(r.erros || []).map(msg).join(' | ')}`);
}
let medio = 0;
for (const ex of exs.filter(e => e.tipo === 'codigo')) for (const lg of ['pt', 'en']) {
  const roda = arquivos => p.evaluate(async x => { const r = await window.O.oficina(x, { quadro: window.Q, titulo: 'teste' }); return { ...r, erros: r.erros?.slice(0, 4) }; }, { arquivos, editaveis: ex.editaveis?.[lg] || Object.keys(arquivos), principal: ex.principal[lg], provas: ex.provas[lg], provaImporta: ex.provaImporta?.[lg], opcoes: ex.opcoes, permite: ex.permite, react: ex.react, mostra: ex.mostra, aguarda: ex.aguarda, testes: ex.testes?.[lg], minTestes: ex.minTestes, mutantes: ex.mutantes?.[lg], idioma: lg });
  const t0 = Date.now(), s = await roda(ex.solucao[lg]); medio += Date.now() - t0;
  const resumo = r => JSON.stringify({ ...r, saida: r.saida?.slice(0, 6), erros: r.erros?.map(msg), testes: r.testes?.filter(t => !t.ok) }).slice(0, 900);
  ok(s.ok, `${ex.id} (${lg}): a solução não passa: ${resumo(s)}${s.prova != null ? ` PROVA ${JSON.stringify(ex.provas[lg][s.prova])}` : ''}`);
  ok(!s.avisos?.length, `${ex.id} (${lg}): a solução faz o React avisar: ${s.avisos}`);
  const a = await roda(ex.base[lg]);
  ok(a.ok === false, `${ex.id} (${lg}): a base já passa sem mexer em nada (${resumo(a)})`);
  if (process.env.VER) console.log(ex.id, lg, 'base para em:', a.etapa, a.prova ?? '', a.erros?.map(msg).join(' | ') || '', s.saida?.length ? `\n    saída: ${s.saida.slice(0, 8).join(' ⏎ ')}` : '');
  // cada prova tem de reprovar alguma coisa: com ERRADAS, os contraexemplos do autor (ex.erradas) precisam parar onde ele disse
  for (const [i, e] of (ex.erradas || []).entries()) { const r = await roda({ ...ex.solucao[lg], ...e[lg] }); ok(r.ok === false, `${ex.id} (${lg}): a resposta errada ${i} passou`); }
}
await b.close();
console.log(`${oks} conferências ok, ${falhas} falharam (${exs.length} exercícios, ${trechos.length} trechos)`);
process.exit(falhas ? 1 : 0);
