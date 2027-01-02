// Armadillo.ts: peças de tela.
import { t, tx, L } from './i18n.js';

export function h(tag, attrs = {}, ...filhos) {
  const el = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (v == null || v === false) continue;
    if (k.startsWith('on') && typeof v === 'function') el.addEventListener(k.slice(2), v);
    else if (k === 'class') el.className = v;
    // estilo pelo CSSOM (a política de segurança da página não aceita o atributo style)
    else if (k === 'style') String(v).split(';').forEach(d => { const i = d.indexOf(':'); if (i > 0) el.style.setProperty(d.slice(0, i).trim(), d.slice(i + 1).trim()); });
    else el.setAttribute(k, v === true ? '' : v);
  }
  for (const f of filhos.flat(Infinity)) if (f != null && f !== false) el.append(f instanceof Node ? f : document.createTextNode(String(f)));
  return el;
}

// Elementos SVG (h() cria HTML)
const NS = 'http://www.w3.org/2000/svg';
export function s(tag, attrs = {}, ...filhos) {
  const el = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (v == null || v === false) continue;
    if (k.startsWith('on') && typeof v === 'function') el.addEventListener(k.slice(2), v);
    else if (k === 'style') String(v).split(';').forEach(d => { const i = d.indexOf(':'); if (i > 0) el.style.setProperty(d.slice(0, i).trim(), d.slice(i + 1).trim()); });
    else el.setAttribute(k, v === true ? '' : v);
  }
  for (const f of filhos.flat(Infinity)) if (f != null && f !== false) el.append(f instanceof Node ? f : document.createTextNode(String(f)));
  return el;
}

let vivo;
export function anunciar(msg) {
  vivo = vivo || document.getElementById('anuncio');
  if (!vivo) return;
  vivo.textContent = '';
  setTimeout(() => { vivo.textContent = msg; }, 50);
}

// Ação sem volta: o primeiro clique só pergunta e quem confirma é outro clique, separado.
// Duplo clique, toque duplo e tecla segurada contam como um clique só.
export function cliqueSeparado() {
  let ultimo = -1e9;
  return e => { const colado = e.detail > 1 || e.timeStamp - ultimo < 600; ultimo = e.timeStamp; return !colado; };
}

// Esvazia o elemento e devolve um append que ignora null/false (o append nativo escreveria "null")
export const limpar = el => {
  el.replaceChildren();
  return { append: (...k) => { el.append(...k.flat(Infinity).filter(x => x != null && x !== false)); return el; } };
};

export function svgUso(simbolo, viewBox, classe) {
  return s('svg', { viewBox, 'aria-hidden': 'true', class: classe }, s('use', { href: `#${simbolo}` }));
}

// Ícones entalhados (símbolos na página, de img/ui/icones.svg)
export const icone = (nome, classe = '') => svgUso(`i-${nome}`, '0 0 64 64', `ic ${classe}`);

// Os bichos: Armadillo (tatu-bola, artesão e guia), Rosa (rolinha-roxa, aprendiz) e Madre Lúmen (suindara, guardiã da obra).
// Cada um é um <template> na página; clonar deixa as partes (cabeça, olhos, pálpebras, cauda, asa) livres para se mexer.
const QUEM = { armadillo: ['Armadillo', 'Armadillo'], rosa: ['Rosa', 'Rosa'], lumen: ['Madre Lúmen', 'Mother Lúmen'] };
export const nomeQuem = q => L(...(QUEM[q] || QUEM.armadillo));
// Cada cópia ganha ids próprios: dois bichos iguais na tela não podem dividir o mesmo degradê.
let copias = 0;
const comIds = (txt, k) => txt.replace(/(\bid="|url\(#)(\w+)/g, `$1$2_${k}`);
export function bicho(quem, classe = '') {
  const el = (document.getElementById(`tpl-${quem}`) || document.getElementById('tpl-armadillo')).content.firstElementChild.cloneNode(false);
  const novo = new DOMParser().parseFromString(comIds((document.getElementById(`tpl-${quem}`) || document.getElementById('tpl-armadillo')).innerHTML, ++copias), 'image/svg+xml').documentElement;
  el.append(...[...document.importNode(novo, true).childNodes]);
  el.setAttribute('class', `vivo vivo-${quem} ${classe}`); el.setAttribute('aria-hidden', 'true');
  return el;
}
// O vitral de cada mundo entra na página como SVG vivo: cada pedaço de vidro tem um véu de sombra (classe "s kN", N de 0 a 9)
// que some conforme a luz (0 a 1) sobe. Enquanto o arquivo não chega, fica só a moldura de pedra.
const guardados = new Map();
const pegar = nome => { if (!guardados.has(nome)) guardados.set(nome, fetch(`img/cenas/${nome}.svg`).then(r => (r.ok ? r.text() : Promise.reject(new Error(nome)))).catch(e => { guardados.delete(nome); throw e; })); return guardados.get(nome); };
export function vitral(nome, { luz = 1, classe = '', aoAbrir } = {}) {
  const el = h('div', { class: `vitral vitral-${nome} ${classe}`, 'aria-hidden': 'true' });
  let v = luz;
  el.acender = x => { v = x; const n = Math.round(x * 10); el.querySelectorAll('.s').forEach(p => p.classList.toggle('aceso', Number(p.classList[1].slice(1)) < n)); el.classList.toggle('cheio', x >= 1); };
  pegar(nome).then(txt => { el.append(document.importNode(new DOMParser().parseFromString(comIds(txt, ++copias), 'image/svg+xml').documentElement, true)); aoAbrir?.(el); el.acender(v); }).catch(() => {});
  return el;
}
export const cena = (nome, classe = '', luz = 1) => vitral(nome, { luz, classe: `cena ${classe}` });
// Reação momentânea do bicho: feliz (pula), pensa (inclina a cabeça), erro (encolhe), festa (dança)
export function reagir(el, tipo) {
  if (!el) return;
  ['feliz', 'pensa', 'erro', 'festa'].forEach(c => el.classList.remove('r-' + c));
  void el.getBoundingClientRect();
  el.classList.add('r-' + tipo);
  clearTimeout(el._r); el._r = setTimeout(() => el.classList.remove('r-' + tipo), 1400);
}
// Pose que fica: no acerto a cabeça sobe e a cauda abana, no erro a cabeça baixa e o olho semicerra
export function posar(el, tipo) {
  el.classList.remove('p-feliz', 'p-erro', 'p-festa');
  if (tipo) el.classList.add('p-' + tipo);
}

export function fala(quem, ...conteudo) {
  return h('div', { class: `fala fala-${quem}` }, h('div', { class: 'fala-poca' }, bicho(quem, 'fala-bicho')), h('div', { class: 'fala-tira' }, h('p', { class: 'fala-quem' }, nomeQuem(quem)), ...conteudo));
}

// Texto do conteúdo com **destaque**, `código`, ``código com ` dentro`` e [link](https://...) (nada de HTML vindo do JSON)
export function rico(o, tag = 'p', attrs = {}) {
  const el = h(tag, attrs);
  String(tx(o)).split(/(\*\*[^*]+\*\*|`` .+? ``|`[^`]+`|\[[^\]]+\]\(https:\/\/[^)\s]+\))/).forEach(p => {
    const link = p.match(/^\[([^\]]+)\]\((https:\/\/[^)\s]+)\)$/);
    if (link) return el.append(h('a', { href: link[2] }, link[1]));
    const dupla = /^`` .+ ``$/.test(p);
    if (dupla) p = p.slice(2, -2); // os espaços de dentro ficam no lugar das crases
    if (!dupla && /^\*\*[^*]+\*\*$/.test(p)) el.append(h('strong', {}, p.slice(2, -2)));
    else if (dupla || /^`[^`]+`$/.test(p)) el.append(h('code', { class: p.length <= 24 ? 'curto' : null }, (p.length <= 24 ? [p.slice(1, -1)] : p.slice(1, -1).split(/(?<=[(.,/=])(?=\w)/)).flatMap((x, i) => (i ? [h('wbr'), x] : [x])))); // quebra depois de ponto ou parêntese, nunca no meio da palavra
    else if (p) el.append(p);
  });
  return el;
}

export function retorno(tipo, titulo, ...texto) {
  return h('div', { class: `retorno retorno-${tipo}`, role: tipo === 'nao' ? 'alert' : 'status' },
    h('p', { class: 'retorno-titulo' }, titulo), ...texto.filter(Boolean).map(x => typeof x === 'string' || (x && !(x instanceof Node)) ? rico(x) : x));
}

// Tabela simples de dados (fichas de campo). Valor null aparece como "sem registro".
export function tabelaDados({ colunas, linhas, legenda }) {
  return h('div', { class: 'tab-rolagem', tabindex: '0', role: 'region', 'aria-label': tx(legenda) || L('Tabela de dados', 'Data table') },
    h('table', { class: 'tab-dados' },
      legenda ? h('caption', {}, tx(legenda)) : null,
      h('thead', {}, h('tr', {}, colunas.map(c => h('th', { scope: 'col' }, tx(c))))),
      h('tbody', {}, linhas.map(l => h('tr', {}, l.map(v => v == null
        ? h('td', { class: 'nulo' }, h('span', { 'aria-hidden': 'true' }, '—'), h('span', { class: 'visualmente-oculto' }, L('sem registro', 'no record')))
        : h('td', { class: typeof v === 'number' ? 'num' : null }, typeof v === 'number' ? String(v).replace('.', L(',', '.')) : tx(v))))))));
}
export { L };
