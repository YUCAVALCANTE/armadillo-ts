// Armadillo.ts · ponta a ponta: um navegador joga as 50 lições e missões até o fim, com as respostas tiradas do próprio
// conteúdo e o código compilado e testado de verdade (TypeScript, React e Testing Library). Confere também: errar faz a
// pergunta voltar, XP sobe, o mapa libera em ordem, o projeto final dá nota e entrega os arquivos, as telas abrem, e o
// console fica limpo. O detalhe de cada prova fica em testes/oficina.mjs; aqui vale o caminho de quem joga.
// Uso: node testes/jogo.mjs http://localhost:8765/   (servidor na raiz do repositório)
//   FOTOS=/pasta guarda uma captura de cada bancada e missão · CELULAR=1 joga em tela de celular
//   MUNDOS=03,07 joga só esses mundos · LINGUA=en joga em inglês
import { createRequire } from 'module';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');

const BASE = (process.argv[2] || 'http://localhost:8765/').replace(/\/?$/, '/');
const RAIZ = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
const LG = process.env.LINGUA || 'pt';
const ler = f => JSON.parse(fs.readFileSync(path.join(RAIZ, f), 'utf8'));
const MUNDOS = ler('conteudo/jogo/mundos.json').mundos;
const LICOES = MUNDOS.flatMap(m => ler(`conteudo/jogo/mundo-${m.numero}.json`));
const DEF = Object.fromEntries(LICOES.map(u => [u.id, u]));
const IDS = MUNDOS.flatMap(m => [...m.licoes, m.desafio]);
const EX = Object.fromEntries(LICOES.flatMap(u => u.exercicios.map(e => [e.id, e])));
const tx = o => (o && typeof o === 'object' && 'pt' in o ? o[LG] : o);
const T = (pt, en) => (LG === 'en' ? en : pt);
const soLetras = s => String(s).replace(/\*\*|`/g, '').replace(/\s+/g, ' ').trim();
const CONTINUAR = T('Continuar', 'Continue');

let falhas = 0, oks = 0;
const ok = (cond, msg) => { if (cond) oks++; else { falhas++; console.log('  FALHOU:', msg); } };
const erros = [], envios = [];
const b = await chromium.launch();

async function novaPagina(estado) {
  const ctx = await b.newContext({ viewport: process.env.CELULAR ? { width: 390, height: 844 } : { width: 1280, height: 800 }, locale: 'pt-BR' });
  const p = await ctx.newPage();
  // a prévia roda num iframe sem origem: as fontes dela pedem um cabeçalho que o GitHub Pages manda e este servidor local não
  // 404 só conta fora de /code-fauna/ (os arquivos comuns moram no hub e não existem neste servidor local)
  p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource|fontes\/.* from origin 'null'/.test(m.text())) erros.push(m.text()); });
  p.on('response', r => { if (r.status() >= 400 && !new URL(r.url()).pathname.startsWith('/code-fauna/')) erros.push(`${r.status()} ${r.url()}`); });
  p.on('pageerror', e => erros.push('PAGEERROR ' + e.message));
  p.on('request', r => { if (/supabase\.co\/rest\/v1\/eventos/.test(r.url())) envios.push(r.url()); });
  if (estado) await ctx.addInitScript(e => { if (origin !== 'null' && !localStorage.getItem('armadillo-ts:v1')) localStorage.setItem('armadillo-ts:v1', JSON.stringify(e)); }, estado);
  return p;
}
const comConcluidas = n => ({ v: 1, ajustes: { idioma: LG, sons: false, metricas: false }, licoes: Object.fromEntries(IDS.slice(0, n).map(id => [id, { concluida: true, concluidaEm: Date.now(), passo: 0 }])), xp: 0, dias: [], meta: { porSemana: 0 }, revisao: {}, revisoes: [], previsoes: [], diagnostico: null, antesVisto: true });

async function resolverBancada(p, ex) {
  const d = ex.bancada, area = p.locator('.bancada').last();
  const conferir = () => p.locator('.foco-acoes .foco-btn:visible').click();
  const arrumar = async certos => {
    for (let pos = 0; pos < certos.length; pos++) for (let g = 0; g < 20; g++) {
      const atuais = (await area.locator('.cartao-txt').allInnerTexts()).map(soLetras);
      if (atuais[pos] === certos[pos]) break;
      await area.locator('.cartao-inst').nth(atuais.indexOf(certos[pos])).locator('.mover').first().click();
    }
  };
  if (d.tipo === 'ordenar') { await arrumar(d.cartoes.map(c => soLetras(tx(c.texto)))); await conferir(); await p.waitForTimeout(1900); }
  else if (d.tipo === 'classificar') { for (let i = 0; i < d.itens.length; i++) await area.locator('.cl-item').nth(i).locator(`input[value="${d.itens[i].certa}"]`).check(); await conferir(); }
  else if (d.tipo === 'linha') { await area.locator(`.cl-linha input[value="${d.certa}"]`).check(); await conferir(); }
  else if (d.tipo === 'encaixe') {
    // as peças mudam de lista ao entrar no vão: cada uma é achada de novo pelo texto do código
    for (const it of d.itens.filter(x => x.cabe)) {
      const alvo = soLetras(tx(it.codigo)), textos = (await area.locator('.enc-peca code').allTextContents()).map(soLetras);
      await area.locator('.enc-peca').nth(textos.indexOf(alvo)).click();
    }
    await conferir();
  }
}

const foto = async (p, nome) => { if (process.env.FOTOS) { await p.waitForTimeout(1200); await p.screenshot({ path: path.join(process.env.FOTOS, `${nome}.png`) }); } };

async function jogar(p, id, { errarPrimeira = false } = {}) {
  await p.goto(`${BASE}?lang=${LG}#/licao/${id}`);
  await p.waitForSelector('.foco-btn', { state: 'attached' });
  const btn = p.locator('.foco-btn').first();
  let errou = !errarPrimeira, viuRepetida = false; const vezes = {};
  for (let g = 0; g < 60; g++) {
    if (await p.locator('.fim-licao').count()) return { viuRepetida };
    const t = (await btn.textContent()).trim();
    if (await btn.isVisible() && (t === T('Entendi', 'Got it') || t === CONTINUAR)) { await btn.click(); await p.waitForTimeout(40); continue; }
    const exId = await p.locator('.exercicio').getAttribute('data-ex'), ex = EX[exId];
    vezes[exId] = (vezes[exId] || 0) + 1;
    if (vezes[exId] > 1) viuRepetida = true;
    if (vezes[exId] > 2) { ok(false, `${exId}: não passou`); return { travou: true }; }
    if (ex.tipo === 'escolha') {
      let k = ex.opcoes.findIndex(o => o.ok);
      if (!errou) { k = ex.opcoes.findIndex(o => !o.ok); errou = true; }
      await p.locator('.opcao').nth(k).click(); await btn.click();
    } else if (ex.tipo === 'codigo') {
      for (const [arq, txt] of Object.entries(tx(ex.solucao))) {
        if (txt === tx(ex.base)[arq]) continue; // arquivo só de leitura, igual ao da base
        const aba = p.locator('.foco .ed-aba').filter({ hasText: arq.slice(1) });
        if (await aba.count()) await aba.first().click();
        await p.locator('.foco .ed-area').fill(txt);
      }
      await btn.click();
      await p.locator('.foco-rodape.ok, .foco-rodape.nao').waitFor({ timeout: 90000 });
      await foto(p, exId);
      const passou = await p.locator('.foco-rodape.ok').count();
      ok(passou, `${exId}: a solução não passou no navegador: ${(await p.locator('.foco-retorno').innerText()).slice(0, 900)}`);
      if (!passou) return { travou: true };
    } else {
      if (ex.previsao) { await p.locator('.pv-op input').nth(ex.previsao.certa).check(); await p.locator('.pv-conf input').nth(1).check(); await btn.click(); await p.waitForSelector('.bancada'); }
      await foto(p, exId);
      await resolverBancada(p, ex); await p.waitForTimeout(80);
      const t2 = (await btn.textContent()).trim();
      ok(t2 === CONTINUAR && await btn.isVisible(), `${exId} (${ex.bancada.tipo}): a bancada não liberou o Continuar`);
      if (t2 !== CONTINUAR) return { travou: true };
    }
    await p.waitForTimeout(40);
  }
  ok(false, `${id}: a lição não terminou`);
  return { travou: true };
}

// 1. joga os mundos, alguns ao mesmo tempo (cada página abre com os mundos anteriores já concluídos)
const quais = process.env.MUNDOS?.split(','), fila = MUNDOS.filter(m => !quais || quais.includes(m.numero));
await Promise.all(Array.from({ length: Math.min(3, fila.length) }, async () => {
  for (let m; (m = fila.shift());) {
    const ids = [...m.licoes, m.desafio], p = await novaPagina(comConcluidas(IDS.indexOf(ids[0])));
    try {
      for (const id of ids) {
        const r = await jogar(p, id, { errarPrimeira: id === 'm01-1' });
        if (id === 'm01-1') ok(r.viuRepetida, 'a pergunta errada não voltou no fim da lição');
        if (r.travou) break;
        if (id === m.desafio) await foto(p, `${id}-fim`);
        if (DEF[id].projeto) {
          ok(/100/.test(await p.locator('.fim-projeto table').innerText()), 'a nota do projeto não apareceu');
          const [dl] = await Promise.all([p.waitForEvent('download'), p.locator('.obra-arquivos .btn').click()]);
          ok(/^(janela-viva|living-window)\.zip$/.test(dl.suggestedFilename()), `arquivo do projeto: ${dl.suggestedFilename()}`);
          const zip = fs.readFileSync(await dl.path(), 'latin1'); // o zip sai sem compressão: dá para ler os nomes e o conteúdo
          for (const f of ['package.json', 'tsconfig.json', 'eslint.config.js', 'src/App.tsx', 'src/main.tsx', 'README.md', '.github/workflows/ci.yml']) ok(zip.includes(f), `o projeto baixado não tem ${f}`);
          ok(!/undefined\n|\[object Object\]/.test(zip), 'o projeto baixado saiu com buraco');
          if (process.env.SAIDA) fs.copyFileSync(await dl.path(), path.join(process.env.SAIDA, dl.suggestedFilename()));
        }
      }
      const st = await p.evaluate(() => JSON.parse(localStorage.getItem('armadillo-ts:v1')));
      ok(ids.every(id => st.licoes[id]?.concluida), `mundo ${m.numero}: nem tudo ficou concluído`);
      ok(st.xp >= 80, `mundo ${m.numero}: XP baixo (${st.xp})`);
      console.log(`  ✓ mundo ${m.numero}`);
    } catch (e) { ok(false, `mundo ${m.numero}: ${e.message.split('\n')[0]}`); }
    await p.context().close();
  }
}));

// 2. telas
if (!quais) {
  let p = await novaPagina();
  await p.goto(`${BASE}?lang=pt`); await p.waitForSelector('.capa-cartela');
  ok(await p.locator('.voltar-cf').count() === 1, 'falta o botão "< Code Fauna" no topo');
  ok(await p.locator('.capa-rosacea .petala').count() === 10, 'a rosácea não mostra os 10 mundos');
  await p.goto(`${BASE}?lang=pt#/licao/${IDS[1]}`); await p.waitForTimeout(400);
  ok(!(await p.locator('.foco').count()), 'abriu uma lição travada pelo endereço');
  await p.context().close();

  p = await novaPagina(comConcluidas(IDS.length));
  for (const [rota, sel] of [['', '.faixa-cert'], ['caderno', '.termos'], ['colecao', '.conq-lista'], ['certificado', '.certificado'], ['diagnostico', '.diag-lista'], ['revisao', '.exercicio']]) {
    await p.goto(`${BASE}?lang=pt#/${rota}`); await p.waitForTimeout(500);
    ok(await p.locator(sel).count() > 0, `a tela ${rota || 'início'} não mostrou ${sel}`);
  }
  await p.goto(`${BASE}?lang=en#/`); await p.waitForSelector('.capa-cartela');
  ok(/World 01/i.test(await p.locator('#app').textContent()), 'a versão em inglês não traduziu o mapa');
  await p.context().close();

  // diagnóstico num navegador limpo: acertar tudo libera o mundo 01
  p = await novaPagina();
  await p.goto(`${BASE}?lang=pt#/diagnostico/02`); await p.waitForSelector('.foco-btn', { state: 'attached' });
  for (let g = 0; g < 12 && !(await p.locator('.fim-licao').count()); g++) {
    const ex = EX[await p.locator('.exercicio').getAttribute('data-ex')];
    await p.locator('.opcao').nth(ex.opcoes.findIndex(o => o.ok)).click();
    await p.locator('.foco-btn').click(); await p.waitForTimeout(60); await p.locator('.foco-btn').click(); await p.waitForTimeout(60);
  }
  const st = await p.evaluate(() => JSON.parse(localStorage.getItem('armadillo-ts:v1')));
  ok(MUNDOS[0].licoes.every(id => st.licoes[id]?.concluida), 'o diagnóstico não liberou o Mundo 01');
}
ok(envios.length === 0, 'métricas foram enviadas em localhost');
ok(erros.length === 0, 'erros no console:\n    ' + [...new Set(erros)].join('\n    '));
await b.close();
console.log(`\n${oks} conferências ok, ${falhas} falharam`);
process.exit(falhas ? 1 : 0);
