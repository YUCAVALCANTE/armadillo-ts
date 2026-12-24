// Armadillo.ts: conquistas, os selos de vidro da coleção. Celebram o que o próprio jogo consegue observar (concluir um mundo,
// prever bem, acertar sem errar, revisar). Não liberam nada: XP e selos não substituem domínio.
import { L } from './i18n.js';
import { h, icone } from './ui.js';

const doMundo = (no, icone, pt, en, dpt, den) => ({
  id: `mundo-${no}`, icone, nome: { pt, en }, desc: { pt: `Mundo ${no}: ${dpt}.`, en: `World ${no}: ${den}.` },
  medir: (C, st) => {
    const m = C.mundos.find(x => x.numero === no);
    const ids = m ? [...m.licoes, m.desafio] : [];
    return { feitos: ids.filter(id => st.licoes[id]?.concluida).length, total: ids.length };
  },
});

export const CONQUISTAS = [
  doMundo('01', 'cadeado', 'Casco fechado', 'Closed shell', 'etiquetas com o tipo certo, sem any', 'labels with the right type, no any'),
  doMundo('02', 'camadas', 'Molde riscado', 'Marked template', 'contratos de objetos e listas', 'contracts for objects and lists'),
  doMundo('03', 'encaixe', 'Encaixe sem folga', 'Snug joint', 'funções tipadas e testadas', 'typed and tested functions'),
  doMundo('04', 'missao', 'Nenhuma porta esquecida', 'No door forgotten', 'uniões e casos cobertos até o fim', 'unions with every case covered'),
  doMundo('05', 'estrela', 'Molde de estrela', 'Star mold', 'genéricos que guardam o tipo', 'generics that keep the type'),
  doMundo('06', 'vidro', 'Vidros que se compõem', 'Panes that compose', 'componentes, props e composição', 'components, props and composition'),
  doMundo('07', 'lampada', 'Lampião na mão', 'Lantern in hand', 'estado e eventos previsíveis', 'predictable state and events'),
  doMundo('08', 'livro', 'Livro de pedidos', 'Order book', 'listas, formulários e acessibilidade', 'lists, forms and accessibility'),
  doMundo('09', 'olho', 'Janela para fora', 'Window to the outside', 'dados de fora conferidos na entrada', 'outside data checked at the door'),
  doMundo('10', 'medalha', 'A janela viva', 'The living window', 'um aplicativo inteiro, testado e documentado', 'a whole app, tested and documented'),
  {
    id: 'previsor', icone: 'olho', nome: { pt: 'Leu antes de rodar', en: 'Read before running' },
    desc: { pt: 'Acertou 6 previsões sobre o que o código faria.', en: 'Got 6 predictions right about what the code would do.' },
    medir: (C, st) => ({ feitos: Math.min((st.previsoes || []).filter(p => p.certa).length, 6), total: 6 }),
  },
  {
    id: 'surpresa', icone: 'volta', nome: { pt: 'Vidro trincado ensina', en: 'Cracked glass teaches' },
    desc: { pt: 'Teve certeza, viu que não era e mudou de ideia. Duas vezes.', en: 'Was sure, saw it was not so and changed your mind. Twice.' },
    medir: (C, st) => ({ feitos: Math.min((st.previsoes || []).filter(p => p.conf === 3 && !p.certa).length, 2), total: 2 }),
  },
  {
    id: 'limpo', icone: 'certo', nome: { pt: 'Sem uma rachadura', en: 'Not a single crack' },
    desc: { pt: 'Concluiu 5 lições sem errar nenhuma resposta.', en: 'Completed 5 lessons without a single wrong answer.' },
    medir: (C, st) => ({ feitos: Math.min(Object.values(st.licoes).filter(r => r.concluida && r.semErro).length, 5), total: 5 }),
  },
  {
    id: 'memoria', icone: 'chama', nome: { pt: 'Vela que não apaga', en: 'A candle that stays lit' },
    desc: { pt: 'Fez a revisão em 3 dias diferentes.', en: 'Did the review on 3 different days.' },
    medir: (C, st) => ({ feitos: Math.min((st.revisoes || []).length, 3), total: 3 }),
  },
];

export function calcularConquistas(C, st) {
  return CONQUISTAS.map(c => {
    const { feitos, total } = c.medir(C, st);
    return { ...c, feitos, total, ganha: total > 0 && feitos >= total };
  });
}
export const idsGanhas = (C, st) => new Set(calcularConquistas(C, st).filter(c => c.ganha).map(c => c.id));
export const novasDesde = (C, st, antes) => calcularConquistas(C, st).filter(c => c.ganha && !antes.has(c.id));

// O selo: um medalhão de vidro com aro de chumbo; por ganhar, o vidro está apagado
export const seloSVG = (c, ganha = true) => {
  const no = c.id.startsWith('mundo-') ? c.id.slice(6) : null;
  return h('span', { class: `selo-vidro ${ganha ? 'ganho' : ''} ${no ? `de-mundo sv-${no}` : 'de-feito'}`, 'aria-hidden': 'true' }, no ? h('img', { src: `img/cenas/m${no}.svg`, alt: '', loading: 'lazy' }) : [h('img', { src: 'img/ui/selo.svg', alt: '', loading: 'lazy' }), icone(c.icone)]);
};

const rotuloProgresso = c => c.ganha ? L('Conquistado', 'Earned') : L(`${c.feitos} de ${c.total}`, `${c.feitos} of ${c.total}`);

// Seção do mapa com todas as conquistas e quanto falta para cada uma
export function secaoConquistas(C, st) {
  const lista = calcularConquistas(C, st);
  const n = lista.filter(c => c.ganha).length;
  return h('section', { class: 'conquistas', 'aria-labelledby': 'conq-t' },
    h('div', { class: 'conq-cab' }, h('h2', { id: 'conq-t' }, L('Selos', 'Seals')),
      h('p', { class: 'small' }, L(`${n} de ${lista.length}. Marcam o caminho; não liberam nada.`, `${n} of ${lista.length}. They mark the path; they don't unlock anything.`))),
    h('ul', { class: 'conq-lista' }, lista.map(c => h('li', { class: `conq ${c.ganha ? 'ganha' : ''}` },
      seloSVG(c, c.ganha),
      h('div', {}, h('b', {}, L(c.nome.pt, c.nome.en)), h('p', {}, L(c.desc.pt, c.desc.en)),
        h('p', { class: 'conq-prog' }, rotuloProgresso(c),
          c.ganha ? null : h('progress', { class: 'conq-barra', max: c.total, value: c.feitos, 'aria-hidden': 'true' })))))));
}

// Cartão que aparece quando uma conquista nova chega (fim de missão ou de revisão)
export function avisoNovas(novas) {
  if (!novas.length) return null;
  return h('div', { class: 'conq-nova', role: 'status' },
    ...novas.map(c => h('div', { class: 'conq-nova-item' }, seloSVG(c, true),
      h('div', {}, h('p', { class: 'kicker' }, L('Novo selo', 'New seal')), h('b', {}, L(c.nome.pt, c.nome.en)), h('p', {}, L(c.desc.pt, c.desc.en))))));
}
