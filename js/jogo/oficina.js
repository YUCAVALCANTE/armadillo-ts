// Armadillo.ts: conversa com a oficina: o compilador (js/ts/trabalhador.js), o executor (código sem tela) e a prévia (React).
// oficina({ ... }) devolve { ok, etapa, ... }: a etapa diz onde a missão parou (compila, forca, tipo, roda, prova, testes, mutantes).
import { L } from './i18n.js';
import { trabalhando } from './espera.js';
let W = null, n = 0;
const espera = new Map();
function compilador() {
  if (W) return W;
  W = new Worker(new URL('../ts/trabalhador.js', import.meta.url));
  W.onmessage = e => { const p = espera.get(e.data.id); if (!p) return; espera.delete(e.data.id); p(e.data.falha ? { falha: e.data.falha } : e.data.r); };
  W.onerror = e => { e.preventDefault?.(); const ps = [...espera.values()]; espera.clear(); W?.terminate(); W = null; ps.forEach(p => p({ falha: e.message || 'worker' })); };
  return W;
}
const pedir = (tipo, pedido) => new Promise(ok => { const id = ++n; espera.set(id, ok); try { compilador().postMessage({ id, tipo, pedido }); } catch (e) { espera.delete(id); ok({ falha: String(e) }); } });
export const preparar = react => pedir('preparar', { react });
export const compilar = p => pedir('compilar', { ...p, arquivos: soCodigo(p.arquivos), editaveis: p.editaveis.filter(a => /\.tsx?$/.test(a)) });
export const tipoEm = p => (/\.tsx?$/.test(p.arquivo) ? pedir('tipo', { ...p, arquivos: soCodigo(p.arquivos) }) : null);

function executar(p) {
  return new Promise(ok => {
    const w = new Worker(new URL('../ts/executor.js', import.meta.url));
    const fim = r => { clearTimeout(t); w.terminate(); ok(r); };
    const t = setTimeout(() => fim({ erro: { nome: 'Tempo', msg: '' }, saida: [], provas: {}, avisos: [] }), 12000);
    w.onmessage = e => fim(e.data);
    w.onerror = e => { e.preventDefault?.(); fim({ falha: e.message || 'worker' }); };
    w.postMessage(p);
  });
}
// quadro: onde a prévia mora. Cada rodada abre um quadro novo, sempre isolado.
function previa(p, quadro, titulo) {
  return new Promise(ok => {
    const f = document.createElement('iframe');
    f.setAttribute('sandbox', 'allow-scripts allow-forms'); f.setAttribute('allow', 'focus-without-user-activation *'); f.title = titulo; f.className = 'previa-quadro'; if (quadro.closest('[aria-hidden]')) f.tabIndex = -1;
    const capa = document.createElement('p'); capa.className = 'previa-capa'; capa.textContent = L('Montando a prévia…', 'Building the preview…');
    const fim = r => { clearTimeout(t); if (r.erro) capa.textContent = L('A prévia não abriu: veja o erro na saída.', 'The preview did not open: see the error in the output.'); else if (r.vazia) capa.textContent = L('O componente rodou, mas não desenhou nada na tela.', 'The component ran, but drew nothing on the screen.'); else capa.remove(); ok(r); };
    const t = setTimeout(() => { limpar(); fim({ erro: { nome: 'Tempo', msg: '' }, saida: [], provas: {}, avisos: [] }); }, 25000);
    const ouve = e => {
      if (!f.isConnected) { limpar(); return; }
      if (e.source !== f.contentWindow) return;
      if (e.data.oficina === 'aberta') f.contentWindow.postMessage(p, '*');
      if (e.data.oficina === 'altura') f.style.height = `${Math.min(620, Math.max(120, e.data.h))}px`;
      if (e.data.oficina === 'pronto') fim(e.data.r);
    };
    const limpar = () => removeEventListener('message', ouve);
    addEventListener('message', ouve);
    f.src = 'previa.html';
    quadro.replaceChildren(f, capa);
  });
}

// ex: o exercício já no idioma certo { arquivos, editaveis, principal, provas, react, mostra, ... }
// arquivos que não são código (README.md) não passam pelo compilador, só pelas provas de texto
const soCodigo = o => Object.fromEntries(Object.entries(o).filter(([k]) => /\.tsx?$/.test(k)));
export const oficina = (...a) => trabalhando(rodarOficina(...a));
async function rodarOficina(ex, { quadro, titulo, aoCompilar } = {}) {
  const c = await pedir('compilar', { arquivos: soCodigo(ex.arquivos), editaveis: ex.editaveis.filter(a => /\.tsx?$/.test(a)), principal: ex.principal, provas: ex.provas, provaImporta: ex.provaImporta, opcoes: ex.opcoes, mutantes: ex.mutantes, react: ex.react });
  if (c.falha) return { falha: c.falha };
  aoCompilar?.(c);
  if (c.erros.length) return { ok: false, etapa: 'compila', erros: c.erros };
  const permite = ex.permite || [];
  const f = c.forcados.filter(x => !permite.includes(x.que));
  if (f.length) return { ok: false, etapa: 'forca', forcados: f };
  const provas = ex.provas || [];
  const pedido = { js: c.js, entrada: ex.principal, alvo: c.alvo, codigo: ex.arquivos[ex.principal], aguarda: ex.aguarda, testes: ex.testes, mutantes: c.mutantes, mostra: ex.mostra, idioma: ex.idioma };
  const r = ex.react ? await previa(pedido, quadro, titulo) : await executar(pedido);
  if (r.falha) return r;
  const base = { saida: r.saida || [], avisos: r.avisos || [], testes: r.testes };
  if (r.erro) return { ...base, ok: false, etapa: 'roda', erro: r.erro };
  for (const [i, p] of provas.entries()) {
    const v = p.tipo === 'tipo' ? c.provasTipo[i] : p.tipo === 'texto' ? new RegExp(p.codigo, 's').test(ex.editaveis.map(a => semComentarios(ex.arquivos[a])).join('\n')) !== !!p.nega : r.provas[i];
    if (v !== true) return { ...base, ok: false, etapa: p.tipo === 'tipo' ? 'tipo' : 'prova', prova: i, detalhe: typeof v === 'string' ? v : '' };
  }
  if (ex.testes?.length) {
    const minimo = ex.minTestes || 1;
    const ruim = r.testes.find(t => !t.ok);
    if (ruim) return { ...base, ok: false, etapa: 'testes', teste: ruim };
    if (r.testes.length < minimo) return { ...base, ok: false, etapa: 'poucos', quantos: r.testes.length, minimo };
    const vazio = r.testes.find(t => !t.conferiu);
    if (vazio) return { ...base, ok: false, etapa: 'vazio', teste: vazio };
    const vivo = (r.mutantes || []).findIndex(m => !m);
    if (vivo >= 0) return { ...base, ok: false, etapa: 'mutante', mutante: vivo };
  }
  return { ...base, ok: true };
}
export const semComentarios = t => t.replace(/("(?:[^"\\\n]|\\.)*"|'(?:[^'\\\n]|\\.)*'|`(?:[^`\\]|\\.)*`)|\/\/[^\n]*|\/\*[\s\S]*?\*\//g, (m, s) => s || '');
