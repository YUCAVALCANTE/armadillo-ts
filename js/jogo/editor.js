// Armadillo.ts: o editor de TypeScript e TSX. Um <textarea> comum (teclado, leitor de tela e celular funcionam como em
// qualquer campo), com as cores e os sublinhados do compilador por baixo, uma aba por arquivo e peças que preenchem ___.
import { L } from './i18n.js';
import { h, limpar, icone } from './ui.js';
import { som } from './audio.js';

const PALAVRAS = new Set('abstract as asserts async await break case catch class const continue default do else enum export extends finally for from function get if implements import in infer instanceof interface is keyof let new of private protected public readonly return satisfies set static super switch this throw try type typeof var while yield'.split(' '));
const VALORES = new Set('true false null undefined string number boolean unknown any never void object bigint symbol'.split(' '));
const RE = /(\/\/[^\n]*|\/\*[\s\S]*?\*\/)|("(?:[^"\\\n]|\\.)*"|'(?:[^'\\\n]|\\.)*'|`(?:[^`\\]|\\.)*`)|(___)|(<\/?(?=[A-Za-z>])[A-Za-z][\w.]*(?=[\s/>])|<\/?>(?=[\s<{A-Za-z]))|(\b\d[\d_]*(?:\.\d+)?\b)|([A-Za-zÀ-ÿ_$][\wÀ-ÿ$]*)(?=(\s*\()?)/g;
export function colorir(cod) {
  const fr = document.createDocumentFragment(); let u = 0;
  for (const m of cod.matchAll(RE)) {
    if (m.index > u) fr.append(cod.slice(u, m.index));
    const c = m[1] ? 'com' : m[2] ? 'txt' : m[3] ? 'lac' : m[4] ? 'tag' : m[5] ? 'num' : PALAVRAS.has(m[6]) ? 'pal' : VALORES.has(m[6]) ? 'val' : /^[A-Z]/.test(m[6]) ? 'tip' : m[7] ? 'fun' : '';
    fr.append(c ? h('span', { class: `c-${c}` }, m[0]) : m[0]); u = m.index + m[0].length;
  }
  fr.append(cod.slice(u)); return fr;
}
// Trecho de código só para ler
// linha maior que a folha: a borda some aos poucos, com a mesma seta do editor
const olhaSobra = typeof ResizeObserver === 'undefined' ? null : new ResizeObserver(l => l.forEach(({ target: p }) => sobraTrecho(p)));
const sobraTrecho = p => p.parentElement?.classList.toggle('tem-mais', p.scrollLeft + p.clientWidth < p.scrollWidth - 4);
export const trecho = cod => { const p = trechoPre(cod); p.addEventListener('scroll', () => sobraTrecho(p), { passive: true }); olhaSobra?.observe(p); return h('div', { class: 'trecho-caixa' }, p); };
const trechoPre = cod => h('pre', { class: 'trecho', tabindex: '0', role: 'region', 'aria-label': `${L('Trecho de código', 'Code snippet')}: ${String(cod).trim().split('\n')[0].slice(0, 60)}` }, h('code', {}, colorir(cod)));

const SIMBOLOS = [['  ', '⇥'], ['{}', '{ }'], ['()', '( )'], ['[]', '[ ]'], ['<>', '< >'], ["''", "' '"], ['=>', '=>'], ['|', '|'], ['?', '?'], [': ', ':'], [';', ';']];

// arquivos: { '/main.ts': texto }; editaveis: quais a pessoa pode mudar
export function criarEditor({ arquivos, editaveis, pecas = [], aoMudar, aoCursor }) {
  const nomes = Object.keys(arquivos), txt = { ...arquivos };
  let atual = editaveis[0] || nomes[0], erros = {}, el;
  const area = h('textarea', { class: 'ed-area', spellcheck: 'false', autocapitalize: 'off', autocomplete: 'off', autocorrect: 'off', wrap: 'off' });
  const cores = h('pre', { class: 'ed-cores', 'aria-hidden': 'true' }), marcas = h('pre', { class: 'ed-marcas', 'aria-hidden': 'true' }), linhas = h('div', { class: 'ed-linhas', 'aria-hidden': 'true' });
  const abas = h('div', { class: 'ed-abas', role: 'group', 'aria-label': L('Arquivos', 'Files') });
  const curto = n => n.replace(/^\//, '');

  function pintarAbas() {
    limpar(abas).append(nomes.map(n => h('button', { type: 'button', class: `ed-aba ${erros[n]?.length ? 'com-erro' : ''}`, 'aria-pressed': String(n === atual), onclick: () => { som('clique'); abrir(n); area.focus(); } },
      editaveis.includes(n) ? null : icone('cadeado'), curto(n), erros[n]?.length ? h('span', { class: 'ed-n' }, erros[n].length, h('span', { class: 'visualmente-oculto' }, L(' erros', ' errors'))) : null)));
  }
  function pintarMarcas() {
    const es = (erros[atual] || []).filter(e => e.ini != null), t = area.value, fr = document.createDocumentFragment(); let u = 0;
    for (const e of es) { if (e.ini < u) continue; const fim = Math.max(e.fim, e.ini + 1); fr.append(t.slice(u, e.ini), h('span', { class: 'sub' }, t.slice(e.ini, fim) || ' ')); u = fim; }
    fr.append(t.slice(u) + '\n'); limpar(marcas).append(fr);
    const com = new Set(es.map(e => e.linha)), n = t.split('\n').length;
    limpar(linhas).append(Array.from({ length: n }, (_, i) => h('span', { class: com.has(i + 1) ? 'ruim' : null }, String(i + 1) + '\n')));
  }
  const sobra = () => el.classList.toggle('tem-mais', area.scrollLeft + area.clientWidth < area.scrollWidth - 4);
  function pintar() {
    limpar(cores).append(colorir(area.value + '\n')); area.rows = Math.max(4, area.value.split('\n').length);
    pintarMarcas(); if (el) sobra();
  }
  function mudou() { txt[atual] = area.value; erros[atual] = []; pintar(); aoMudar?.(); }
  function abrir(n) {
    atual = n; area.value = txt[n]; area.readOnly = travado || !editaveis.includes(n); area.setAttribute('aria-label', L(`Código do arquivo ${curto(n)}`, `Code of file ${curto(n)}`) + (editaveis.includes(n) ? '' : L(' (só leitura)', ' (read only)')));
    area.scrollLeft = 0; el?.classList.toggle('so-leitura', !editaveis.includes(n)); pintarAbas(); pintar();
  }
  let travado = false;
  area.addEventListener('input', mudou);
  area.addEventListener('scroll', () => { cores.scrollLeft = marcas.scrollLeft = area.scrollLeft; sobra(); });
  let tc; const cursor = () => { clearTimeout(tc); tc = setTimeout(() => aoCursor?.(atual, area.selectionStart), 220); };
  area.addEventListener('keyup', cursor); area.addEventListener('click', cursor);
  new ResizeObserver(() => el && sobra()).observe(area);
  const inserir = t => {
    if (area.readOnly) return;
    const i = area.value.indexOf('___'), [a, b] = i >= 0 ? [i, i + 3] : [area.selectionStart, area.selectionEnd];
    area.setRangeText(t, a, b, 'end'); som('encaixe'); mudou();
  };
  area.addEventListener('keydown', e => {
    if (e.key === 'Enter' && !e.ctrlKey && !e.metaKey && !e.shiftKey && !area.readOnly) { // mantém o recuo da linha de cima
      const antes = area.value.slice(0, area.selectionStart).split('\n').pop(), base = (antes.match(/^ */) || [''])[0];
      const abre = /[{([]\s*$/.test(antes) || /=>\s*$/.test(antes), fecha = /^[})\]]/.test(area.value.slice(area.selectionStart));
      if (base || abre) { e.preventDefault(); const r = '\n' + base + (abre ? '  ' : ''); area.setRangeText(r, area.selectionStart, area.selectionEnd, 'end'); if (abre && fecha) { const p = area.selectionStart; area.setRangeText('\n' + base, p, p, 'start'); } mudou(); }
    }
  });
  const barra = h('div', { class: 'ed-simbolos', role: 'group', 'aria-label': L('Símbolos e recuo', 'Symbols and indent') },
    SIMBOLOS.filter(([v]) => !pecas.some(p => p.trim() === v.trim())).map(([v, r]) => h('button', { type: 'button', class: 'simb', 'aria-label': v === '  ' ? L('recuo', 'indent') : v, onclick: () => {
      if (area.readOnly) return;
      area.setRangeText(v, area.selectionStart, area.selectionEnd, 'end'); if (/^(\{\}|\(\)|\[\]|<>|'')$/.test(v)) area.selectionStart = area.selectionEnd = area.selectionEnd - 1; mudou(); area.focus(); } }, r)));
  const chips = pecas.length ? h('div', { class: 'ed-pecas', role: 'group', 'aria-label': L('Peças que preenchem a próxima lacuna', 'Pieces that fill the next blank') }, h('span', { class: 'ed-pecas-rot' }, L('Peças de vidro', 'Glass pieces')), pecas.map(p => h('button', { type: 'button', class: 'peca', onclick: () => inserir(p) }, h('code', {}, p)))) : null;
  const acoes = h('div', { class: 'ed-acoes' });
  el = h('div', { class: 'editor' }, h('div', { class: 'ed-topo' }, abas, acoes), h('div', { class: 'ed-folha' }, linhas, h('div', { class: 'ed-pilha' }, cores, marcas, area)), chips, barra);
  abrir(atual);
  return {
    el, area, acoes, abrir, get atual() { return atual; }, arquivos: () => ({ ...txt }),
    lacunas: () => editaveis.reduce((n, f) => n + (txt[f].match(/___/g) || []).length, 0),
    repor(novos) { Object.assign(txt, novos); erros = {}; abrir(atual); aoMudar?.(); },
    marcar(lista) { erros = {}; lista.forEach(e => (erros[e.arquivo] ||= []).push(e)); pintarAbas(); pintarMarcas(); },
    ir(n, pos) { if (n !== atual) abrir(n); area.focus(); area.setSelectionRange(pos, pos); },
    travar() { travado = true; area.readOnly = true; },
  };
}
