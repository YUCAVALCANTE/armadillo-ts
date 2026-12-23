// Armadillo.ts: as bancadas (exercícios sem escrever código). Cada uma devolve { el, conf, ret, pronta() }:
// - conf e ret: o botão de conferir e a explicação; a lição põe os dois na faixa de baixo, sempre à vista.
// - pronta(): a meta foi cumprida; ctx.aoMeta() é chamado na primeira vez; ctx.aoErro(detalhe) a cada tentativa errada.
// Nada exige arrastar: todo controle é botão ou campo nativo.
import { t, tx, L } from './i18n.js';
import { h, anunciar, limpar, rico, icone } from './ui.js';
import { som } from './audio.js';
import { colorir } from './editor.js';

let serial = 0;
const espera = ms => new Promise(r => setTimeout(r, document.documentElement.classList.contains('sem-movimento') ? 0 : ms));
const conferirBtn = fn => h('button', { class: 'btn primario foco-btn', type: 'button', onclick: fn }, t('conferir'));

// Encaixe: a moldura é um tipo, com um vão embaixo; cada peça (um valor) tem um corte próprio. Tocar põe a peça no vão ou tira.
function encaixe(def, ctx) {
  let feita = false;
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });
  const vao = h('ul', { class: 'enc-lista enc-vao', 'aria-label': L('Peças na moldura', 'Pieces in the frame') }), fora = h('ul', { class: 'enc-lista enc-fora', 'aria-label': L('Peças na bancada', 'Pieces on the bench') });
  const cabem = def.itens.filter(x => x.cabe).length;
  const oco = k => h('li', { class: `enc-oco corte-${(k * 2 + 1) % 6}` }, h('span', { class: 'visualmente-oculto' }, L('vão vazio', 'empty gap')));
  const pousar = () => {
    const dentro = pecas.filter(p => p.dentro).map(p => p.li);
    limpar(vao).append(...dentro, ...Array.from({ length: Math.max(0, cabem - dentro.length) }, (_, k) => oco(k + dentro.length))); fora.append(...pecas.filter(p => !p.dentro).map(p => p.li));
    fora.hidden = !fora.children.length;
  };
  const pecas = def.itens.map((it, i) => {
    const fb = h('span', { class: 'enc-fb' }), p = { it, fb, dentro: false };
    p.sinal = h('span', { class: 'enc-sinal', 'aria-hidden': 'true' });
    p.b = h('button', { type: 'button', class: `enc-peca corte-${i % 6}`, 'aria-pressed': 'false', onclick: () => {
      if (feita) return;
      p.dentro = !p.dentro; limparMarca(p); p.b.setAttribute('aria-pressed', String(p.dentro)); pousar(); p.b.focus({ preventScroll: true }); som('encaixe');
    } }, h('code', {}, colorir(tx(it.codigo))), p.sinal);
    p.li = h('li', { class: `corte-${i % 6}` }, h('div', { class: 'enc-assento' }, p.b), fb);
    return p;
  });
  const limparMarca = p => { p.b.classList.remove('certo', 'errado'); p.fb.textContent = ''; limpar(p.sinal); };
  const marca = (p, ok) => { p.b.classList.add(ok ? 'certo' : 'errado'); limpar(p.sinal).append(icone(ok ? 'certo' : 'errado')); limpar(p.fb).append(rico(p.it.fb, 'span')); };
  const conf = conferirBtn(() => {
    if (feita) return;
    const ruins = pecas.filter(p => p.dentro !== p.it.cabe);
    pecas.forEach(limparMarca);
    if (!ruins.length) { feita = true; pecas.forEach(p => { marca(p, p.it.cabe); p.b.disabled = true; }); limpar(ret).append(h('p', { class: 'ok' }, L('Todas as peças no lugar.', 'Every piece in place.'))); ctx.aoMeta(); return; }
    som('erro');
    const p = ruins[0]; marca(p, false);
    limpar(ret).append(h('p', {}, L(ruins.length === 1 ? 'Falta acertar 1 peça: a vermelha, com o ✗.' : `Faltam acertar ${ruins.length} peças. Comece pela vermelha, com o ✗.`, ruins.length === 1 ? '1 piece still wrong: the red one, with the ✗.' : `${ruins.length} pieces still wrong. Start with the red one, with the ✗.`)));
    ctx.aoErro?.(`encaixe:${ruins.length}`);
  });
  pousar();
  return { el: h('div', { class: 'bancada-encaixe' }, h('div', { class: 'enc-moldura' }, h('p', { class: 'enc-rot' }, icone('encaixe'), h('span', {}, L('A moldura', 'The frame'))), h('pre', {}, h('code', {}, colorir(tx(def.alvo)))), vao),
    h('p', { class: 'small enc-dica' }, L(`${cabem === 1 ? 'Cabe 1 peça' : `Cabem ${cabem} peças`}. Toque numa peça para pôr no vão; toque de novo para tirar.`, `${cabem} ${cabem === 1 ? 'piece fits' : 'pieces fit'}. Tap a piece to put it in the gap; tap again to take it out.`)), fora), conf, ret, pronta: () => feita };
}

// Linha: qual linha o compilador recusa? (ou qual quebra rodando)
function linha(def, ctx) {
  const id = `ln${++serial}`;
  let feita = false;
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' }), msg = h('div', { class: 'linha-msg', hidden: true });
  const ls = tx(def.codigo).split('\n');
  const itens = ls.map((l, i) => (l.trim() && !/^\s*(\/\/.*|[})\];,]+)$/.test(l) ? h('label', { class: 'cl-linha' }, h('input', { type: 'radio', name: id, value: i + 1, onchange: () => som('clique') }), h('span', { class: 'cl-n', 'aria-hidden': 'true' }, i + 1), h('code', {}, colorir(l))) : h('div', { class: 'cl-linha solta' }, h('span', { class: 'cl-n', 'aria-hidden': 'true' }, i + 1), h('code', {}, l ? colorir(l) : ' '))));
  const el = h('fieldset', { class: 'bancada-linha' }, h('legend', {}, rico(def.rotulo || { pt: 'Marque a linha que o compilador recusa.', en: 'Mark the line the compiler refuses.' }, 'span')), h('div', { class: 'linha-folha', tabindex: '0', role: 'group', 'aria-label': L('Código', 'Code') }, itens), msg);
  const conf = conferirBtn(() => {
    if (feita) return;
    const v = Number(el.querySelector('input:checked')?.value || 0);
    itens.forEach(x => x.classList.remove('certo', 'errado'));
    if (!v) { limpar(ret).append(h('p', {}, L('Escolha uma linha.', 'Pick a line.'))); return; }
    if (v === def.certa) {
      feita = true; itens[v - 1].classList.add('certo'); el.querySelectorAll('input').forEach(i => { i.disabled = true; });
      if (def.erro) { msg.hidden = false; limpar(msg).append(h('code', { lang: 'en' }, tx(def.erro))); }
      limpar(ret).append(h('p', { class: 'ok' }, L(`Linha ${v}.`, `Line ${v}.`))); ctx.aoMeta(); return;
    }
    som('erro'); itens[v - 1].classList.add('errado');
    limpar(ret).append(rico(def.fbs?.[v] || { pt: 'Essa linha passa. Siga o valor desde onde ele nasce e veja onde o tipo deixa de servir.', en: 'That line is fine. Follow the value from where it is born and see where its type stops fitting.' }));
    ctx.aoErro?.(`linha:${v}`);
  });
  return { el, conf, ret, pronta: () => feita };
}

function classificar(def, ctx) {
  const id = `cl${++serial}`;
  let feita = false;
  const linhas = def.itens.map((it, i) => {
    const nome = `${id}-${i}`;
    const fb = h('p', { class: 'cl-fb', 'aria-live': 'polite' });
    const fs = h('fieldset', { class: 'cl-item' },
      h('legend', {}, rico(it.texto, 'span')),
      h('div', { class: 'cl-opcoes' }, def.categorias.map(c => h('label', { class: 'cl-op' },
        h('input', { type: 'radio', name: nome, value: c.id, onchange: () => som('clique') }), h('span', {}, tx(c.texto))))),
      fb);
    return { it, fs, fb, nome };
  });
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });
  const conferir = h('button', { class: 'btn primario foco-btn', type: 'button', onclick: () => {
    let certas = 0, vazias = 0;
    linhas.forEach(({ it, fs, fb, nome }) => {
      const v = fs.querySelector(`input[name="${nome}"]:checked`)?.value;
      fs.classList.remove('certo', 'errado');
      fb.textContent = '';
      if (!v) { vazias++; return; }
      if (v === it.certa) { certas++; fs.classList.add('certo'); }
      else { fs.classList.add('errado'); fb.textContent = tx(it.fb) || L('Releia a ideia da lição.', 'Reread the idea of the lesson.'); }
    });
    const total = linhas.length;
    if (certas === total) {
      limpar(ret).append(h('p', { class: 'ok' }, L(`Todas as ${total} certas.`, `All ${total} correct.`)));
      if (!feita) { feita = true; ctx.aoMeta(); }
    } else {
      som('erro');
      const msg = vazias ? L(`${certas} de ${total} certas; faltam ${vazias} sem resposta.`, `${certas} of ${total} correct; ${vazias} still unanswered.`)
        : L(`${certas} de ${total} certas. As marcadas têm uma explicação embaixo.`, `${certas} of ${total} correct. The marked ones have an explanation underneath.`);
      limpar(ret).append(h('p', {}, msg));
      ctx.aoErro?.(`classificar:${certas}/${total}`);
    }
  } }, t('conferir'));
  return { el:  h('div', { class: 'bancada-classificar' }, h('p', { class: 'cl-ajuda' }, L('Marque uma opção em cada ficha.', 'Mark one option on each card.')), ...linhas.map(l => l.fs)), conf: conferir, ret, pronta: () => feita };
}

// Ordenar: pôr os passos na sequência certa, com os botões ↑ ↓ ou arrastando. def.cartoes vem na ordem CERTA.
function ordenar(def, ctx) {
  let ordem = [...(def.embaralho || def.cartoes.map((_, i) => i).reverse())];
  let feita = false;
  const lista = h('ol', { class: 'cartoes' });
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });
  const recuo = c => (c.recuo ? ` recuo-${c.recuo}` : '');

  function desenhar(focoIdx = null, focoDir = null) {
    limpar(lista).append(ordem.map((k, pos) => {
      const c = def.cartoes[k];
      const cima = h('button', { class: 'mover', type: 'button', 'aria-label': L(`Subir: ${tx(c.texto)}`, `Move up: ${tx(c.texto)}`), disabled: pos === 0 || feita ? true : null, onclick: () => trocar(pos, pos - 1, 'cima') }, '↑');
      const baixo = h('button', { class: 'mover', type: 'button', 'aria-label': L(`Descer: ${tx(c.texto)}`, `Move down: ${tx(c.texto)}`), disabled: pos === ordem.length - 1 || feita ? true : null, onclick: () => trocar(pos, pos + 1, 'baixo') }, '↓');
      const li = h('li', { class: `cartao-inst${recuo(c)}`, 'data-pos': pos, draggable: feita ? null : 'true' },
        h('span', { class: 'cartao-n', 'aria-hidden': 'true' }, pos + 1),
        h('span', { class: 'cartao-txt' }, rico(c.texto, 'span')),
        h('span', { class: 'cartao-mover' }, cima, baixo));
      arrastavel(li, pos);
      return li;
    }));
    if (focoIdx != null) lista.children[focoIdx]?.querySelector(focoDir === 'cima' ? '.mover' : '.mover:last-child')?.focus();
  }
  function trocar(a, b, dir) {
    if (b < 0 || b >= ordem.length) return;
    [ordem[a], ordem[b]] = [ordem[b], ordem[a]];
    som('mover');
    lista.querySelectorAll('.cartao-inst').forEach(x => x.classList.remove('certo', 'errado'));
    desenhar(b, dir === 'cima' && b === 0 ? 'baixo' : dir === 'baixo' && b === ordem.length - 1 ? 'cima' : dir);
    anunciar(L(`${tx(def.cartoes[ordem[b]].texto)}: agora na posição ${b + 1}.`, `${tx(def.cartoes[ordem[b]].texto)}: now in position ${b + 1}.`));
  }
  // arrastar (ponteiro): soltar sobre outro cartão troca de lugar
  let origem = null;
  function arrastavel(li, pos) {
    li.addEventListener('dragstart', e => { origem = pos; li.classList.add('arrastando'); e.dataTransfer?.setData('text/plain', String(pos)); });
    li.addEventListener('dragend', () => li.classList.remove('arrastando'));
    li.addEventListener('dragover', e => { e.preventDefault(); li.classList.add('alvo-drop'); });
    li.addEventListener('dragleave', () => li.classList.remove('alvo-drop'));
    li.addEventListener('drop', e => {
      e.preventDefault(); li.classList.remove('alvo-drop');
      if (origem == null || origem === pos) return;
      const [x] = ordem.splice(origem, 1);
      ordem.splice(pos, 0, x);
      origem = null; som('mover'); desenhar();
    });
  }
  const conferir = h('button', { class: 'btn primario foco-btn', type: 'button', onclick: () => {
    const els = [...lista.children];
    let primeiroErro = -1;
    ordem.forEach((k, pos) => {
      const ok = def.cartoes[pos] && tx(def.cartoes[k].texto) === tx(def.cartoes[pos].texto); // cartões iguais podem trocar entre si
      els[pos].classList.toggle('certo', ok); els[pos].classList.toggle('errado', !ok);
      if (!ok && primeiroErro < 0) primeiroErro = pos;
    });
    if (primeiroErro < 0) {
      limpar(ret).append(h('p', { class: 'ok' }, L('A sequência funciona do começo ao fim.', 'The sequence works from start to finish.')));
      if (!feita) { feita = true; desenhar(); executar(); }
    } else {
      som('erro');
      const k = ordem[primeiroErro];
      const certos = ordem.filter((x, p) => tx(def.cartoes[x].texto) === tx(def.cartoes[p].texto)).length;
      limpar(ret).append(h('p', {}, L(`${certos} de ${ordem.length} no lugar certo. O cartão ${primeiroErro + 1} ainda não:`, `${certos} of ${ordem.length} in the right place. Card ${primeiroErro + 1} is not yet:`)),
        def.cartoes[k].fb ? rico(def.cartoes[k].fb, 'p', { class: 'small' }) : null);
      ctx.aoErro?.(`ordenar:${certos}/${ordem.length}`);
    }
  } }, L('Conferir a ordem', 'Check the order'));
  // depois de acertar, "executa" a sequência: cada cartão acende por vez
  async function executar() {
    conferir.hidden = true;
    const els = [...lista.children];
    for (const el of els) { el.classList.add('rodando'); som('passo'); await espera(260); el.classList.remove('rodando'); el.classList.add('feito'); }
    ctx.aoMeta();
  }
  desenhar();
  return { el: h('div', { class: 'bancada-ordenar' },
    h('p', { class: 'dica-teclado small' }, L('Use ↑ e ↓ em cada cartão, ou arraste. Depois confira.', 'Use ↑ and ↓ on each card, or drag. Then check.')),
    lista), conf: conferir, ret, pronta: () => feita };
}

const TIPOS = { classificar, ordenar, encaixe, linha };
export function criarBancada(def, ctx) {
  const fn = TIPOS[def.tipo];
  if (!fn) throw new Error('bancada desconhecida: ' + def.tipo);
  return fn(def, ctx);
}
