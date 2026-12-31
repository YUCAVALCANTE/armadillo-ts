// Quem manda conferir e clica em outra janela não pode ter o código certo reprovado. Com a janela fora de uso, o navegador muda
// o elemento ativo mas não dispara os eventos de foco; aqui isso é imitado engolindo os eventos de foco verdadeiros.
// Toda missão de React cujo teste digita ou mexe no foco precisa passar com a solução, e continuar reprovando a base.
// Uso: node testes/foco.mjs http://localhost:8765/   (servidor na raiz do repositório)
import { createRequire } from 'module';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const { chromium } = createRequire(import.meta.url)('playwright');
const BASE = (process.argv[2] || 'http://localhost:8765/').replace(/\/?$/, '/');
const RAIZ = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
const exs = Array.from({ length: 10 }, (_, i) => JSON.parse(fs.readFileSync(path.join(RAIZ, `conteudo/jogo/mundo-${String(i + 1).padStart(2, '0')}.json`), 'utf8')))
  .flat().flatMap(u => u.exercicios).filter(e => e.tipo === 'codigo' && e.react && /user\.|[Ff]ocus/.test(JSON.stringify([e.provas, e.solucao])));
let oks = 0, falhas = 0;
const ok = (c, m) => { if (c) oks++; else { falhas++; console.log('  FALHOU:', m); } };

const b = await chromium.launch(), p = await b.newPage();
await p.addInitScript(() => { for (const t of ['focus', 'blur', 'focusin', 'focusout']) addEventListener(t, e => { if (e.isTrusted) e.stopImmediatePropagation(); }, true); });
await p.goto(`${BASE}404.html`);
await p.evaluate(async base => { window.O = await import(`${base}js/jogo/oficina.js`); const el = document.createElement('base'); el.href = base; document.head.prepend(el); window.Q = document.createElement('div'); document.body.append(window.Q); }, BASE);
for (const ex of exs) {
  const de = v => (v && typeof v === 'object' && 'pt' in v ? v.pt : v);
  const roda = arquivos => p.evaluate(async x => { const r = await window.O.oficina(x, { quadro: window.Q, titulo: 'teste' }); return { ok: r.ok, etapa: r.etapa, prova: r.prova, detalhe: r.detalhe, falha: r.falha, teste: r.teste }; },
    { arquivos, editaveis: de(ex.editaveis) || Object.keys(de(ex.base)), principal: de(ex.principal), provas: de(ex.provas), provaImporta: de(ex.provaImporta), testes: de(ex.testes), minTestes: ex.minTestes, mutantes: de(ex.mutantes), permite: ex.permite, opcoes: ex.opcoes, aguarda: ex.aguarda, react: true, mostra: ex.mostra, idioma: 'pt' });
  const s = await roda(de(ex.solucao));
  ok(s.ok, `${ex.id}: a solução não passa sem foco na janela: ${JSON.stringify(s).slice(0, 400)}`);
  ok((await roda(de(ex.base))).ok === false, `${ex.id}: a base passa sem mexer em nada`);
}
ok(exs.length > 5, `poucas missões conferidas (${exs.length})`);
await b.close();
console.log(`${oks} conferências ok, ${falhas} falharam (${exs.length} missões de React sem foco na janela)`);
process.exit(falhas ? 1 : 0);
