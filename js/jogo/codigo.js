// Armadillo.ts: a missão de código. O editor fica no painel; ao lado, o que o compilador diz (ao vivo), a prévia, a saída e
// os testes (no celular, embaixo). O compilador olha enquanto a pessoa escreve; só o botão conta como resposta.
import { tx, L, getLang } from './i18n.js';
import { h, limpar, rico, icone, anunciar } from './ui.js';
import { criarEditor, trecho } from './editor.js';
import { oficina, compilar, tipoEm } from './oficina.js';
import { explicar, explicarQueda, FORCADO } from './explica.js';
import { som } from './audio.js';

const nomeDe = f => f.replace(/^\//, '');

export function exercicioCodigo(c) {
  const { ex, corpo, lado, botao, principal } = c;
  const base = tx(ex.base), sol = tx(ex.solucao), provas = tx(ex.provas) || [], mutantes = tx(ex.mutantes) || [];
  const editaveis = ex.editaveis ? tx(ex.editaveis) : Object.keys(base), inicial = c.rascunho?.() || base;
  const pedido = arquivos => ({ arquivos, editaveis, principal: tx(ex.principal), provas, provaImporta: ex.provaImporta ? tx(ex.provaImporta) : undefined, opcoes: ex.opcoes, permite: ex.permite, react: ex.react, mostra: ex.mostra, aguarda: ex.aguarda, testes: ex.testes ? tx(ex.testes) : undefined, minTestes: ex.minTestes, mutantes, idioma: getLang() === 'en' ? 'en' : 'pt-BR' });
  let tentativas = 0, ocupado = false, tv, versao = 0;

  // ---------- os painéis ao lado ----------
  const diag = h('div', { class: 'diag', 'aria-live': 'off' });
  const tipo = h('p', { class: 'ed-tipo', 'aria-live': 'polite' }, L('Toque num nome do código para ver o tipo dele.', 'Tap a name in the code to see its type.'));
  const quadro = h('div', { class: 'previa' }, h('p', { class: 'saida-vazia' }, L('Confira o código para montar a prévia.', 'Check the code to build the preview.')));
  const saida = h('div', { class: 'saida', role: 'region', 'aria-label': L('Saída do programa', 'Program output'), tabindex: '0' }), testes = h('div', { class: 'testes' });
  const bloco = (k, ic, titulo, el) => h('section', { class: `ofi ofi-${k}` }, h('h2', { class: 'ofi-rot' }, icone(ic), titulo), el);
  const bPrevia = bloco('previa', 'olho', L('Prévia', 'Preview'), quadro), bSaida = bloco('saida', 'seta', L('Saída', 'Output'), saida), bTestes = bloco('testes', 'teste', L('Testes', 'Tests'), testes);
  // sem prévia para mostrar, o quadro continua desenhado fora da vista: com display none, campo nenhum lá dentro recebe foco e os testes que digitam falham
  if (!ex.mostra) { bPrevia.className = 'visualmente-oculto'; bPrevia.setAttribute('aria-hidden', 'true'); }
  bSaida.hidden = true; bTestes.hidden = !ex.testes;
  if (ex.testes) testes.append(h('p', { class: 'saida-vazia' }, L('Os seus testes aparecem aqui, um por um.', 'Your tests show up here, one by one.')));
  const ilus = c.ilustra();
  limpar(lado).append(ilus, h('div', { class: 'oficina' }, bloco('diag', 'encaixe', L('O compilador diz', 'The compiler says'), diag), bPrevia, bTestes, bSaida));

  const ed = criarEditor({ arquivos: inicial, editaveis, pecas: ex.pecas ? tx(ex.pecas) : [],
    aoMudar: () => { if (!c.feito() && !ocupado) principal.disabled = false; c.guardar?.(ed.arquivos()); clearTimeout(tv); tv = setTimeout(aoVivo, 450); },
    aoCursor: async (arq, pos) => {
      const r = await tipoEm({ ...pedido(ed.arquivos()), arquivo: arq, pos });
      if (r && corpo.isConnected) limpar(tipo).append(h('code', {}, r.txt.replace(/\s+/g, ' ').slice(0, 260)));
    } });
  const refazer = h('button', { class: 'btn alt mini', type: 'button', onclick: () => { if (c.feito()) return; ed.repor(base); som('virar'); ed.area.focus(); } }, icone('volta'), h('span', {}, L('Recomeçar', 'Reset')));
  corpo.append(h('div', { class: 'cod' }, ed.el, tipo));
  const resumo = h('button', { class: 'ed-resumo', type: 'button', hidden: true, onclick: () => diag.closest('.ofi').scrollIntoView({ block: 'center', behavior: document.documentElement.classList.contains('sem-movimento') ? 'auto' : 'smooth' }) });
  ed.acoes.append(resumo, refazer);
  principal.title = L('Ctrl + Enter também confere', 'Ctrl + Enter also checks');
  ed.area.addEventListener('keydown', e => { if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); if (!principal.disabled) principal.click(); } });

  function pintarDiag(erros, estado) {
    const lac = ed.lacunas();
    if (lac) { ed.marcar([]); limpar(diag).append(rico(L(lac === 1 ? 'Falta 1 peça: preencha a lacuna `___`.' : `Faltam ${lac} peças: preencha as lacunas \`___\`.`, lac === 1 ? '1 piece missing: fill the `___` blank.' : `${lac} pieces missing: fill the \`___\` blanks.`), 'p', { class: 'saida-vazia' })); return; }
    if (!erros) { limpar(diag).append(h('p', { class: 'saida-vazia' }, estado)); return; }
    ed.marcar(erros);
    resumo.hidden = false; resumo.classList.toggle('limpo', !erros.length);
    limpar(resumo).append(icone(erros.length ? 'errado' : 'certo'), erros.length ? L(`${erros.length} ${erros.length === 1 ? 'erro' : 'erros'}`, `${erros.length} ${erros.length === 1 ? 'error' : 'errors'}`) : L('sem erros', 'no errors'), erros.length ? h('span', { 'aria-hidden': 'true' }, ' ↓') : null);
    if (!erros.length) { limpar(diag).append(h('p', { class: 'diag-ok' }, icone('certo'), L('Nenhum erro de tipo. Falta ver se faz o que foi pedido.', 'No type errors. Now see whether it does what was asked.'))); return; }
    limpar(diag).append(h('ul', {}, erros.slice(0, 6).map(e => {
      const ctx = explicar(e), pt = L(e.msg[0].pt, null);
      return h('li', {}, h('button', { type: 'button', class: 'diag-onde', onclick: () => ed.ir(e.arquivo, e.ini) }, `${nomeDe(e.arquivo || '')}:${e.linha}`, h('span', { class: 'visualmente-oculto' }, L(' (ir para a linha)', ' (go to line)'))), h('span', { class: 'diag-cod' }, `TS${e.cod}`),
        ctx ? rico(ctx) : null, h('p', { class: 'diag-orig', lang: 'en' }, e.msg.map(m => m.en).join(' → ')), pt && !ctx ? h('p', {}, pt) : null);
    })), erros.length > 6 ? h('p', { class: 'small' }, L(`E mais ${erros.length - 6}. Resolva os primeiros: muitos somem juntos.`, `And ${erros.length - 6} more. Fix the first ones: many vanish together.`)) : null);
  }
  async function aoVivo() {
    if (ocupado || !corpo.isConnected || c.feito()) return;
    const v = ++versao;
    if (ed.lacunas()) { pintarDiag(null); return; }
    const r = await compilar({ ...pedido(ed.arquivos()), provas: [], mutantes: [] });
    if (v !== versao || !corpo.isConnected || c.feito()) return;
    if (r.falha) pintarDiag(null, L('O compilador não abriu. Confira a conexão.', 'The compiler did not open. Check your connection.')); else pintarDiag(r.erros);
  }
  pintarDiag(null, L('Abrindo o compilador…', 'Opening the compiler…')); aoVivo();

  // ---------- conferir ----------
  function mostrarResultado(r) {
    ilus.hidden = true;
    const e = r.erro;
    if (r.saida?.length || e || (!ex.react && !ex.testes)) {
      bSaida.hidden = false;
      limpar(saida).append(r.saida?.length ? h('pre', {}, r.saida.join('\n')) : e ? null : h('p', { class: 'saida-vazia' }, L('O programa rodou e não escreveu nada.', 'The program ran and printed nothing.')),
        e ? h('div', { class: 'saida-erro' }, rico(explicarQueda(e)), h('pre', { lang: 'en' }, `${e.nome}: ${e.msg}`)) : null);
    }
    if (r.avisos?.length) { bSaida.hidden = false; saida.append(h('div', { class: 'saida-aviso' }, h('p', {}, h('b', {}, L('O React avisou no console:', 'React warned in the console:'))), h('pre', { lang: 'en' }, r.avisos.slice(0, 3).join('\n')))); }
    if (r.testes) limpar(testes).append(h('ul', { class: 'lista-testes' }, r.testes.map(t => h('li', { class: t.ok ? 'passou' : 'falhou' }, icone(t.ok ? 'certo' : 'errado'), h('span', {}, t.nome, h('span', { class: 'visualmente-oculto' }, t.ok ? L(': passou', ': passed') : L(': falhou', ': failed')), t.ok ? null : h('code', { class: 'teste-erro' }, t.erro.msg.slice(0, 260)))))));
    corpo.closest('.foco').classList.add('rodou');
  }
  const mostrarSolucao = () => {
    c.aoVerSolucao?.();
    if (!corpo.querySelector('.solucao')) corpo.append(h('div', { class: 'solucao' }, h('p', { class: 'pista-rot' }, L('Uma solução possível', 'One possible solution')), Object.entries(sol).filter(([f, t]) => t !== base[f]).map(([f, t]) => [Object.keys(sol).length > 1 ? h('p', { class: 'sol-arq' }, nomeDe(f)) : null, trecho(t)])));
  };
  function semOficina() {
    c.mostrarRetorno(false, L('A oficina não abriu aqui', 'The workshop did not open here'), L('Pode ser a conexão ou um navegador antigo. Tente de novo, ou siga lendo a solução comentada; a missão conta do mesmo jeito.', 'It may be your connection or an old browser. Try again, or go on by reading the solution; the mission still counts.'),
      h('div', { class: 'acoes esq' }, h('button', { class: 'btn alt mini', type: 'button', onclick: () => { c.limparRetorno(); mostrarSolucao(); c.acertou(null); } }, L('Ver a solução e seguir', 'See the solution and go on'))));
  }
  // onde a missão parou -> [título, texto, detalhe]
  function porque(r) {
    const n = i => provas[i];
    switch (r.etapa) {
      case 'compila': { const e = r.erros[0]; return [L(r.erros.length === 1 ? 'O compilador recusou 1 peça' : `O compilador recusou ${r.erros.length} peças`, r.erros.length === 1 ? 'The compiler refused 1 piece' : `The compiler refused ${r.erros.length} pieces`), explicar(e) || L(e.msg[0].pt || e.msg[0].en, e.msg[0].en), `${nomeDe(e.arquivo)}:${e.linha}`, `TS${e.cod}`]; }
      case 'forca': return [L('Encaixou à força', 'Forced into place'), FORCADO[r.forcados[0].que]().replace('{n}', r.forcados[0].linha), null, `forca:${r.forcados[0].que}`];
      case 'tipo': return [L('Compila, mas o tipo ainda não é o pedido', 'It compiles, but the type is not what was asked'), n(r.prova).fb, null, `prova${r.prova}`];
      case 'prova': return [L('Compila, mas ainda não faz o que foi pedido', 'It compiles, but does not do what was asked yet'), n(r.prova).fb, /^(AssertionError|TestingLibrary|TypeError|Error)/.test(r.detalhe) ? r.detalhe.slice(0, 220) : null, `prova${r.prova}`];
      case 'roda': return [L('Compilou e quebrou rodando', 'It compiled and broke at run time'), explicarQueda(r.erro), `${r.erro.nome}: ${r.erro.msg}`.slice(0, 200), r.erro.nome];
      case 'testes': return [L('Um dos seus testes falhou', 'One of your tests failed'), L('Ou o teste espera a coisa errada, ou ele achou um defeito. Leia o que veio e o que era esperado.', 'Either the test expects the wrong thing, or it found a bug. Read what came and what was expected.'), `${r.teste.nome}: ${r.teste.erro.msg}`.slice(0, 220), 'teste'];
      case 'poucos': return [L('Faltam testes', 'More tests needed'), L(`Você escreveu ${r.quantos}; a encomenda pede pelo menos ${r.minimo}.`, `You wrote ${r.quantos}; the order asks for at least ${r.minimo}.`), null, 'poucos'];
      case 'vazio': return [L('Um teste não confere nada', 'One test checks nothing'), L(`“${r.teste.nome}” roda e passa sem nenhum \`expect\`. Ele passaria com qualquer código.`, `“${r.teste.nome}” runs and passes with no \`expect\`. It would pass with any code.`), null, 'vazio'];
      case 'mutante': return [L('Os testes passam até com o código quebrado', 'The tests pass even with broken code'), mutantes[r.mutante].fb, null, `mutante${r.mutante}`];
      default: return [L('Ainda não', 'Not yet'), '', null, r.etapa];
    }
  }
  async function executar() {
    if (ocupado || c.feito()) return;
    if (ed.lacunas()) { pintarDiag(null); c.mostrarRetorno(false, L('Ainda tem lacuna', 'There is still a blank'), L('Preencha todas as `___` antes de conferir. As peças de vidro ajudam.', 'Fill every `___` before checking. The glass pieces help.')); return; }
    ocupado = true; versao++; principal.disabled = true; c.limparRetorno();
    const antes = principal.textContent; principal.textContent = L('Conferindo…', 'Checking…');
    const r = await oficina(pedido(ed.arquivos()), { quadro, titulo: L('Prévia do seu componente', 'Preview of your component'), aoCompilar: x => pintarDiag(x.erros) });
    ocupado = false;
    if (!corpo.isConnected) return;
    principal.textContent = antes; principal.disabled = false;
    if (r.falha) { console.warn(r.falha); semOficina(); return; }
    if (r.etapa !== 'compila' && r.etapa !== 'forca') mostrarResultado(r);
    if (r.ok) { if (ex.exporta) c.aoExportar?.({ arquivos: ed.arquivos(), testes: r.testes }); ed.travar(); c.acertou(ex.certo); return; }
    tentativas++;
    const [titulo, fb, det, chave] = porque(r);
    c.errou(null, chave);
    c.mostrarRetorno(false, titulo, fb, det ? h('p', {}, h('code', { class: 'ret-det' }, det)) : null,
      tentativas >= 3 && !corpo.querySelector('.solucao') ? h('div', { class: 'acoes esq' }, h('button', { class: 'btn alt mini', type: 'button', onclick: () => { mostrarSolucao(); corpo.querySelector('.solucao .trecho').focus(); } }, L('Ver uma solução comentada', 'See an explained solution'))) : null);
    anunciar(L('Ainda não. A explicação está no rodapé.', 'Not yet. The explanation is at the bottom.'));
    principal.focus({ preventScroll: true });
    if (matchMedia('(max-width: 900px)').matches && !['compila', 'forca'].includes(r.etapa)) (ex.mostra ? bPrevia : ex.testes ? bTestes : bSaida).scrollIntoView({ block: 'start', behavior: document.documentElement.classList.contains('sem-movimento') ? 'auto' : 'smooth' });
  }
  botao(L('Conferir o código', 'Check the code'), executar);
}
