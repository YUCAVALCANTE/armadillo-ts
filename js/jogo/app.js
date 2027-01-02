// Armadillo.ts: entrada do jogo. O endereço raiz abre o jogo: a catedral à noite, com a rosácea que é o mapa, o Armadillo no
// andaime e, na nave, as dez janelas dos mundos. Cada lição concluída acende um pedaço do vitral.
// Telas: #/, #/licao/<id>, #/revisao, #/caderno, #/colecao, #/diagnostico, #/certificado.
import { aindaFechada } from './cuidados.js';
import { t, tx, L, setLang, getLang } from './i18n.js';
import { h, s, anunciar, limpar, rico, icone, bicho, cena, vitral, reagir, cliqueSeparado } from './ui.js';
import * as E from './estado.js';
import { abrirLicao, nomeNivel } from './licao.js';
import { nivelPorXP, calibracao } from './logica.js';
import { painelRevisao, telaRevisao } from './revisao.js';
import { secaoConquistas, calcularConquistas } from './conquistas.js';
import { iniciarConta, botaoConta, usuario, telaDeConsulta } from './conta.js';
import { iniciarMetricas } from './metricas.js';
import { telaCertificado, cursoCompleto } from './certificado.js';
import { som, ligarSom, somLigado } from './audio.js';
import { vozDoBicho, ligarVoz, vozLigada } from './voz.js';
import { andarNoMapa } from './caminho.js';

const raiz = document.getElementById('app');
const CHAVE_IDIOMA = 'code-fauna-idioma'; // a mesma da ementa e do hub: o idioma acompanha a pessoa
let C = null, encerrarTela = null;

async function carregarConteudo() {
  const base = new URL('../../conteudo/jogo/', import.meta.url);
  const pega = async u => { const r = await fetch(new URL(u, base)); if (!r.ok) throw new Error(u); return r.json(); };
  const j = await pega('mundos.json');
  const licoes = Object.fromEntries((await Promise.all(j.mundos.map(m => pega(`mundo-${m.numero}.json`)))).flat().map(l => [l.id, l]));
  return { mundos: j.mundos, licoes, ordem: j.mundos.flatMap(m => [...m.licoes, m.desafio]) };
}

// clicar no Armadillo, em qualquer tela, faz ele falar
document.addEventListener('click', e => { if (e.target.closest?.('.vivo-armadillo')) vozDoBicho(); });
const viajante = () => h('span', { class: 'marco-anda', 'aria-hidden': 'true' }, h('img', { src: 'img/bichos/armadillo.svg', alt: '' })); // quem anda pela nave até a janela da vez
function aplicarAjustes() {
  const a = E.estado().ajustes;
  const reduz = matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.documentElement.classList.toggle('texto-maior', !!a.textoMaior);
  document.documentElement.classList.toggle('alto-contraste', !!a.contraste);
  const parado = a.animacoes === false || (a.animacoes == null && reduz);
  document.documentElement.classList.toggle('sem-movimento', parado);
  ligarSom(a.sons !== false);
  ligarVoz(a.somBicho ?? a.sons !== false); // quem já jogava sem som continua sem som
}

function idiomaInicial() {
  const url = new URLSearchParams(location.search).get('lang');
  if (url === 'pt' || url === 'en') return url;
  const a = E.estado().ajustes.idioma;
  if (a) return a;
  try { const v = localStorage.getItem(CHAVE_IDIOMA); if (v === 'pt' || v === 'en') return v; } catch { /* sem armazenamento */ }
  return /^pt/i.test(navigator.language || '') ? 'pt' : 'en';
}

function trocarIdioma(l) {
  setLang(l);
  E.ajustar('idioma', l);
  try { localStorage.setItem(CHAVE_IDIOMA, l); } catch { /* sem armazenamento */ }
  montarTopo();
  rota();
}

// ---------- estado derivado ----------
const feita = id => E.concluida(id);
const totalFeitas = () => C.ordem.filter(feita).length;
// Uma lição abre quando a anterior foi concluída (a primeira está sempre aberta)
const liberada = id => { const i = C.ordem.indexOf(id); return i <= 0 || feita(C.ordem[i - 1]); };
const proxima = () => C.ordem.find(id => !feita(id)) || null;
const mundoDe = id => C.mundos.find(m => m.jogavel && (m.licoes.includes(id) || m.desafio === id));
const rotuloMundo = m => `${t('mundo', { n: m.numero })} · ${tx(m.titulo)}`;

// ---------- topo ----------
const algumSom = () => somLigado() || vozLigada(); // o botão do topo cala tudo; na roda dentada cada um tem o seu
const ICONE_SOM = on => icone(on ? 'som' : 'mudo');
function montarTopo() {
  const topo = document.getElementById('topo');
  const st = E.estado();
  const btnSom = h('button', { class: 'botao-icone', type: 'button', 'aria-pressed': String(algumSom()), 'aria-label': t('sons'), title: t('sons'), onclick: () => {
    const v = !algumSom(); ligarSom(v); ligarVoz(v); E.ajustar('sons', v); E.ajustar('somBicho', v); btnSom.setAttribute('aria-pressed', String(v)); limpar(btnSom).append(ICONE_SOM(v)); if (v) som('ok');
  } }, ICONE_SOM(algumSom()));
  limpar(topo).append(h('div', { class: 'envelope topo-linha' },
    h('a', { class: 'voltar-cf', href: '/code-fauna/', 'aria-label': L('Voltar para a Code Fauna', 'Back to Code Fauna') }, h('span', { 'aria-hidden': 'true' }, '<'), h('span', { class: 'vt', 'aria-hidden': 'true' }, ' Code Fauna')),
    h('a', { class: 'marca', href: '#/', 'aria-label': 'Armadillo.ts' }, h('img', { src: 'img/icone.svg', alt: '', width: 36, height: 36, class: 'marca-icone' }), h('span', { class: 'marca-txt', 'aria-hidden': 'true' }, 'Armadillo', h('b', {}, '.ts'))),
    h('div', { class: 'controles' },
      h('span', { class: 'pilula xp-pil', title: 'XP' }, h('b', {}, String(st.xp || 0)), ' XP'),
      h('span', { class: 'pilula seq-pil', title: L('Dias seguidos', 'Day streak') }, icone('chama'),
        h('b', {}, String(E.sequencia())), h('span', { class: 'visualmente-oculto' }, L(' dias seguidos', ' day streak'))),
      btnSom,
      h('button', { class: 'botao-icone', type: 'button', 'aria-label': t('ajustes'), title: t('ajustes'), onclick: abrirAjustes }, icone('ajustes')),
      botaoConta(),
      h('div', { class: 'idioma', role: 'group', 'aria-label': 'Idioma / Language' },
        ['pt', 'en'].map(l => h('button', { type: 'button', 'aria-pressed': String(getLang() === l), onclick: () => trocarIdioma(l) }, l.toUpperCase()))))));
}

function abrirAjustes() {
  const a = E.estado().ajustes;
  const voltar = document.activeElement;
  const caixa = (rotulo, valor, aoMudar) => h('label', { class: 'ajuste' },
    h('input', { type: 'checkbox', checked: valor, onchange: e => { aoMudar(e.target.checked); aplicarAjustes(); montarTopo(); } }), h('span', {}, rotulo));
  let confirmar = false; const separado = cliqueSeparado();
  const apagar = h('button', { class: 'btn perigo mini', type: 'button', onclick: e => {
    if (!separado(e)) return;
    if (!confirmar) { confirmar = true; apagar.textContent = t('apagarQ'); return; }
    E.limparProgresso(usuario()?.id); anunciar(t('apagado')); fechar(); montarTopo(); rota();
  } }, usuario() ? L('Apagar meu progresso neste aparelho e na conta', 'Delete my progress on this device and in the account') : t('apagarProgresso'));
  const fechar = () => { dlg.close(); dlg.remove(); if (voltar?.isConnected) voltar.focus?.(); };
  const dlg = h('dialog', { class: 'ajustes', 'aria-labelledby': 'aj-t' },
    h('div', { class: 'aj-cab' }, h('h2', { id: 'aj-t' }, t('ajustes')), h('button', { class: 'botao-icone', type: 'button', 'aria-label': t('fechar'), onclick: () => fechar() }, icone('errado'))),
    caixa(L('Sons do jogo', 'Game sounds'), somLigado(), v => { E.ajustar('somBicho', vozLigada()); E.ajustar('sons', v); }),
    caixa(L('Som do bicho', 'Animal sounds'), vozLigada(), v => { E.ajustar('somBicho', v); ligarVoz(v); vozDoBicho(); }),
    caixa(t('textoMaior'), !!a.textoMaior, v => E.ajustar('textoMaior', v)),
    caixa(t('contraste'), !!a.contraste, v => E.ajustar('contraste', v)),
    caixa(t('animacoes'), !document.documentElement.classList.contains('sem-movimento'), v => E.ajustar('animacoes', v)),
    caixa(L('Métricas anônimas', 'Anonymous metrics'), a.metricas !== false, v => E.ajustar('metricas', v)),
    h('p', { class: 'small aj-nota' }, L('Contam, sem nome nem conta, em que passo as pessoas param e que erro mais confunde, para melhorar as lições. Nada do que você digita é enviado. Com “Não rastrear” ligado no navegador, nada sai.', 'They count, with no name or account, where people stop and which mistake confuses most, to improve the lessons. Nothing you type is sent. With “Do Not Track” on in your browser, nothing is sent.')),
    h('hr'), apagar);
  dlg.addEventListener('cancel', e => { e.preventDefault(); fechar(); });
  document.body.append(dlg);
  dlg.showModal();
}

// ---------- a catedral: capa, painéis e nave ----------
const idsMundo = m => [...m.licoes, m.desafio];
const completo = m => idsMundo(m).every(feita);
const luzDe = m => idsMundo(m).filter(feita).length / idsMundo(m).length;
// Quatro vãos, com a cor das pétalas da rosácea
const VAOS = [
  { ms: [1, 2, 3], pt: 'Vão vermelho · Os tipos', en: 'Red bay · Types', dpt: 'O que cada valor é, que forma tem e onde encaixa.', den: 'What each value is, what shape it has and where it fits.' },
  { ms: [4, 5], pt: 'Vão azul · As decisões', en: 'Blue bay · Decisions', dpt: 'Casos que se separam e moldes que servem para muitos.', den: 'Cases that part ways and molds that serve many.' },
  { ms: [6, 7, 8], pt: 'Vão verde · Os painéis', en: 'Green bay · Panels', dpt: 'React: componentes, estado, listas e formulários.', den: 'React: components, state, lists and forms.' },
  { ms: [9, 10], pt: 'Vão violeta e ouro · A obra', en: 'Violet and gold bay · The work', dpt: 'Dados de fora, falhas de verdade e o aplicativo inteiro.', den: 'Outside data, real failures and the whole app.' }];

function telaInicio() {
  const st = E.estado();
  const prox = proxima();
  const def = prox ? C.licoes[prox] : null;
  const m = prox ? mundoDe(prox) : null;
  const nv = nivelPorXP(st.xp || 0);
  const feitas = totalFeitas();
  const comecou = feitas > 0 || Object.values(st.licoes).some(l => l.passo > 0);
  const conq = calcularConquistas(C, st);
  const guia = bicho('armadillo', 'capa-armadillo');
  guia.addEventListener('pointerenter', () => reagir(guia, 'feliz'));
  guia.addEventListener('click', () => { reagir(guia, 'festa'); });

  const rosacea = vitral('rosacea', { classe: 'capa-rosacea', aoAbrir: el => { const placas = s('g', {}); el.querySelector('svg').append(placas); C.mundos.forEach((x, i) => {
    const p = el.querySelector(`.p${i + 1}`), n = Math.round(luzDe(x) * 10);
    const leg = s('g', { class: 'legenda', transform: `${p.querySelector('.medalha').getAttribute('transform')} translate(${i === 3 ? '15 80' : '0 88'})` }, s('rect', { x: i === 3 ? -100 : -110, y: -28, width: i === 3 ? 200 : 220, height: 54, rx: 8 }), s('text', { 'text-anchor': 'middle', y: 14 }, tx(x.titulo)));
    placas.append(leg); leg.addEventListener('click', () => p.dispatchEvent(new Event('click'))); // acima de todos os contornos
    leg.classList.toggle('cheia', n === 10); leg.classList.toggle('agora', x === m);
    p.classList.toggle('cheia', n === 10); p.classList.toggle('agora', x === m);
    p.querySelectorAll('.s').forEach(v => v.classList.toggle('aceso', Number(v.classList[1].slice(1)) < Math.max(n, x === m ? 2 : 0)));
    p.addEventListener('click', () => document.getElementById(`mundo-${x.numero}`)?.scrollIntoView({ block: 'center', behavior: document.documentElement.classList.contains('sem-movimento') ? 'auto' : 'smooth' }));
  }); } });
  rosacea.acender = () => {}; // cada pétala tem a sua própria luz

  const capa = h('section', { class: 'capa', 'aria-labelledby': 'jr-t' },
    h('div', { class: 'capa-titulo' },
      h('p', { class: 'capa-nome', 'aria-hidden': 'true' }, 'Armadillo', h('b', {}, '.ts')),
      h('p', { class: 'capa-sub' }, comecou ? L('Dê forma. Confie.', 'Shape it. Trust it.') : L('TypeScript e React de verdade, no navegador. A catedral perdeu os vitrais, e cada peça só encaixa quando o tipo está certo. São dez janelas, do primeiro contrato a um aplicativo testado.', 'Real TypeScript and React, in the browser. The cathedral lost its stained glass, and each piece only fits when the type is right. Ten windows, from the first contract to a tested app.'))),
    h('div', { class: 'capa-obra' }, rosacea,
      h('div', { class: 'capa-andaime', 'aria-hidden': 'true' }, h('img', { src: 'img/cenas/prateleira.svg', alt: '', width: 760, height: 142 }), h('div', { class: 'capa-guia' }, guia), h('div', { class: 'capa-rosa' }, bicho('rosa')))),
    h('div', { class: 'capa-cartela painel' },
      h('p', { class: 'kicker' }, def ? `${rotuloMundo(m)} · ${def.tipo === 'desafio' ? L('Missão', 'Mission') : `${def.minutos} min`}` : L('As dez janelas acesas', 'All ten windows lit')),
      h('h2', { id: 'jr-t' }, def ? tx(def.titulo) : L('A catedral está inteira!', 'The cathedral is whole!')),
      def ? h('a', { class: 'btn primario grande', href: `#/licao/${prox}` }, comecou ? L('Continuar a obra', 'Continue the work') : L('Começar a obra', 'Start the work'))
        : h('a', { class: 'btn primario grande', href: '#/certificado' }, L('Ver o certificado', 'See the certificate')),
      h('div', { class: 'capa-nivel' },
        h('div', { class: 'barra-xp', role: 'progressbar', 'aria-label': L('XP até o próximo nível', 'XP to next level'), 'aria-valuemin': '0', 'aria-valuemax': String(nv.faixa), 'aria-valuenow': String(nv.dentro) }, h('i', { style: `width:${Math.round((nv.dentro / nv.faixa) * 100)}%` })),
        h('p', { class: 'small' }, h('b', {}, L(`Nível ${nv.nivel}`, `Level ${nv.nivel}`)), ` · ${nomeNivel(nv.nivel)}`, h('br'), L(`${feitas} de ${C.ordem.length} peças no lugar`, `${feitas} of ${C.ordem.length} pieces in place`)))));

  const nConq = conq.filter(c => c.ganha).length;
  const predela = (ic, titulo, txt, href, acao, k) => h('section', { class: `pred pred-${k}` }, h('span', { class: 'pred-ic', 'aria-hidden': 'true' }, icone(ic)), h('h2', {}, titulo), h('p', {}, txt), h('a', { class: 'btn alt mini', href }, acao));
  const paineis = h('div', { class: 'predela' }, [
    painelRevisao(C),
    predela('livro', L('Caderno', 'Notebook'), L('As palavras e as regras das lições que você já fez.', 'The words and rules from the lessons you have done.'), '#/caderno', L('Abrir o caderno', 'Open the notebook'), 2),
    predela('medalha', L('Coleção', 'Collection'), L(`${nConq} de ${conq.length} selos ganhos.`, `${nConq} of ${conq.length} seals earned.`), '#/colecao', L('Ver os selos', 'See the seals'), 3),
    predela('missao', L('Já sei um pouco', 'I know a bit'), L('Responda algumas perguntas e comece mais adiante.', 'Answer a few questions and start further on.'), '#/diagnostico', L('Fazer o diagnóstico', 'Take the placement test'), 4)]);

  const vaos = VAOS.map((v, k) => h('section', { class: `vao vao-${k + 1}`, 'aria-labelledby': `vao-${k + 1}` },
    h('header', { class: 'vao-cab' }, h('h2', { id: `vao-${k + 1}` }, L(v.pt, v.en)), h('p', {}, L(v.dpt, v.den))),
    h('ol', { class: `janelas janelas-${v.ms.length}` }, v.ms.map(n => C.mundos[n - 1]).filter(Boolean).map(x => janela(x, prox)))));

  limpar(raiz).append(
    h('div', { class: 'catedral' },
      h('h1', { class: 'visualmente-oculto', tabindex: '-1' }, L('Armadillo.ts: curso de TypeScript e React', 'Armadillo.ts: TypeScript and React course')),
      capa,
      cursoCompleto(C) ? h('a', { class: 'faixa-cert', href: '#/certificado' }, icone('estrela'), L('Você acendeu as dez janelas. Ver e emitir o certificado', 'You lit all ten windows. View and issue the certificate')) : null,
      paineis, h('div', { class: 'nave' }, vaos)),
    rodape());
  andarNoMapa(raiz.querySelector('.marco-anda'), [...raiz.querySelectorAll('.janela[data-mundo]')].map(el => ({ id: el.dataset.mundo, el: el.querySelector('.jan-vitral') })), String(m?.numero ?? ''));
}

// Um mundo é uma janela gótica: o vitral em cima, que acende conforme as lições, e embaixo as vidraças das lições
function janela(m, prox) {
  const ids = idsMundo(m), n = ids.filter(feita).length, nn = m.numero;
  const aberta = ids.some(liberada), aqui = ids.includes(prox), fim = completo(m);
  const meio = aberta && !fim;
  const li = h('li', { id: `mundo-${nn}`, 'data-mundo': nn, class: `janela jan-${nn} ${aberta ? 'aberta' : 'fechada'} ${aqui ? 'aqui expandida' : ''} ${fim ? 'completa' : ''}` },
    h('div', { class: 'jan-vitral' }, meio ? vitral(m.lugar, { luz: Math.max(.2, luzDe(m)) }) : h('img', { src: `img/cenas/${m.lugar}.svg`, alt: '', width: 480, height: 560, loading: 'lazy' }), aqui ? viajante() : null),
    h('div', { class: 'jan-soleira' },
      h('h3', {}, h('span', { class: 'jan-n' }, t('mundo', { n: nn }), ` · ${n}/${ids.length}`), h('b', {}, tx(m.titulo))),
      h('p', { class: 'jan-txt' }, tx(m.abertura)),
      h('button', { type: 'button', class: 'btn alt mini so-m-bt', 'aria-expanded': String(aqui), 'aria-controls': `lic-${nn}`, onclick: e => { const v = li.classList.toggle('expandida'); e.currentTarget.setAttribute('aria-expanded', String(v)); e.currentTarget.textContent = v ? L('Fechar as lições', 'Hide the lessons') : L('Ver as lições', 'Show the lessons'); } }, aqui ? L('Fechar as lições', 'Hide the lessons') : L('Ver as lições', 'Show the lessons'))),
    h('ol', { class: 'vidracas', id: `lic-${nn}` }, ids.map(id => vidraca(id, id === prox))));
  return li;
}

function vidraca(id, atual) {
  const def = C.licoes[id];
  const ok = feita(id), livre = liberada(id), missao = def.tipo === 'desafio';
  const estado = ok ? L('Feita', 'Done') : atual ? L('Próxima', 'Next up') : livre ? L('Aberta', 'Open') : L('Fechada', 'Locked');
  const corpo = [h('span', { class: 'vid-ic', 'aria-hidden': 'true' }, icone(ok ? 'certo' : !livre ? 'cadeado' : missao ? 'missao' : 'vidro')), h('span', { class: 'vid-txt' }, h('b', {}, tx(def.titulo)), h('span', { class: 'vid-estado' }, missao ? L('Missão · ', 'Mission · ') : '', estado))];
  return h('li', { class: `vidraca ${ok ? 'feita' : ''} ${atual ? 'atual' : ''} ${livre ? '' : 'trancada'} ${missao ? 'missao' : ''}` },
    livre ? h('a', { href: `#/licao/${id}`, 'aria-current': atual ? 'step' : null }, ...corpo) : h('span', { class: 'vid-corpo' }, ...corpo));
}

function rodape() {
  return h('footer', { class: 'rodape-jogo' }, h('div', { class: 'envelope' },
    h('p', {}, L('Armadillo.ts faz parte da Code Fauna: jogos gratuitos e open source para aprender tecnologia.', 'Armadillo.ts is part of Code Fauna: free, open-source games to learn technology.')),
    h('p', { class: 'rodape-links' },
      h('a', { href: 'ementa/' }, L('Ementa completa', 'Full syllabus')), ' · ',
      h('a', { href: 'aulas/' }, L('Aulas abertas', 'Free lessons')), ' · ',
      h('a', { href: '/code-fauna/privacidade/' + L('', '#en') }, L('Privacidade', 'Privacy')), ' · ',
      h('a', { href: '/code-fauna/termos/' + L('', '#en') }, L('Termos de uso', 'Terms of use')), ' · ',
      h('a', { href: 'https://github.com/YUCAVALCANTE/armadillo-ts' }, 'GitHub'), ' · ',
      h('button', { type: 'button', class: 'como-link', onclick: abrirAjustes }, L('Apagar progresso', 'Delete progress'))),
    h('p', { class: 'small' }, L('A catedral, os moradores e os dados das encomendas são inventados. TypeScript é marca da Microsoft; React, da Meta. Este jogo é independente.', 'The cathedral, its people and the order data are invented. TypeScript is a trademark of Microsoft; React, of Meta. This game is independent.'))));
}

// cabeçalho das páginas de dentro: título na pedra e um bicho da catedral ao lado
function cabPagina(quem, titulo, lead) {
  return h('header', { class: 'pag-cab' },
    h('div', { class: 'pag-txt' }, h('a', { class: 'voltar', href: '#/' }, '← ', t('voltarMapa')), h('h1', { tabindex: '-1' }, titulo), lead ? h('p', { class: 'lead' }, lead) : null),
    h('div', { class: `pag-bicho pag-${quem}`, 'aria-hidden': 'true' }, bicho(quem), h('img', { src: 'img/cenas/prateleira.svg', alt: '', width: 760, height: 142 })));
}

// ---------- caderno de conceitos ----------
function telaCaderno() {
  const st = E.estado();
  const cal = calibracao(st.previsoes || []);
  const nomes = [t('certeza1'), t('certeza2'), t('certeza3')];
  const blocos = C.mundos.filter(m => m.jogavel).map(m => {
    const ids = [...m.licoes, m.desafio];
    const termos = ids.filter(feita).flatMap(id => (C.licoes[id].cartoes || []).filter(c => c.termo).map(c => c.termo));
    const regras = ids.filter(feita).map(id => C.licoes[id].diario).filter(Boolean);
    return h('section', { class: 'caderno-mundo' }, cena(m.lugar),
      h('h2', {}, rotuloMundo(m)),
      termos.length ? h('dl', { class: 'termos' }, termos.flatMap(tm => [h('dt', {}, rico(tm.termo, 'span')), h('dd', {}, rico(tm.def, 'span'))]))
        : h('p', { class: 'vazio-txt' }, L('Página em branco: conclua uma lição deste mundo para as palavras aparecerem aqui.', 'Blank page: complete a lesson in this world for its words to show up here.')),
      regras.length ? h('ul', { class: 'regras' }, regras.map(r => rico(r, 'li'))) : null);
  });
  limpar(raiz).append(h('article', { class: 'pagina envelope' },
    cabPagina('lumen', L('Caderno de conceitos', 'Concept notebook'), L('As palavras e as regras de cada lição concluída, para consultar quando quiser.', 'The words and rules from each completed lesson, to look up whenever you like.')),
    ...blocos,
    h('section', { class: 'cartao calibracao', 'aria-labelledby': 'cal-t' },
      h('h2', { id: 'cal-t' }, L('Suas previsões', 'Your predictions')),
      cal.total ? h('table', { class: 'tab-dados tab-mini' },
        h('caption', {}, L('Acertos por grau de certeza', 'Hits by level of confidence')),
        h('thead', {}, h('tr', {}, [L('Certeza', 'Confidence'), L('Previsões', 'Predictions'), L('Certas', 'Right')].map(c => h('th', { scope: 'col' }, c)))),
        h('tbody', {}, cal.niveis.map((n, k) => h('tr', {}, h('th', { scope: 'row' }, nomes[k]), h('td', { class: 'num' }, n.total), h('td', { class: 'num' }, n.certas)))))
        : h('p', { class: 'vazio-txt' }, L('Em alguns exercícios você prevê o que o código faz. Aqui aparece o quanto a sua certeza combina com os acertos.', 'In some exercises you predict what the code does. This is where you see how well your confidence matches your hits.')),
      cal.surpresas ? h('p', { class: 'small' }, L(`Surpresas que ensinaram (tinha certeza e não era): ${cal.surpresas}.`, `Surprises that taught you (sure, but it wasn't so): ${cal.surpresas}.`)) : null)));
}

function telaColecao() {
  limpar(raiz).append(h('article', { class: 'pagina envelope' },
    cabPagina('armadillo', L('Coleção', 'Collection'), L('Um selo de vidro por janela acesa, e alguns pelo jeito de estudar.', 'One glass seal per lit window, and a few for the way you study.')),
    secaoConquistas(C, E.estado())));
}

// ---------- diagnóstico "Já sei um pouco" ----------
// Escolha até onde pular: duas perguntas de cada mundo anterior. Acertando 3 de cada 4, os mundos anteriores ficam concluídos.
function telaDiagnostico(alvo) {
  const jog = C.mundos.filter(m => m.jogavel);
  const k = jog.findIndex(m => m.numero === alvo);
  if (k <= 0) {
    limpar(raiz).append(h('article', { class: 'pagina envelope' },
      cabPagina('rosa', L('Já sei um pouco', 'I know a bit'), L('Se você já escreve TypeScript ou React, pode pular mundos. Responda duas perguntas de cada mundo anterior; acertando 3 de cada 4, eles ficam concluídos e você começa direto no mundo escolhido.', 'If you already write TypeScript or React, you can skip worlds. Answer two questions from each earlier world; get 3 out of every 4 right and they are marked complete, so you start straight in the chosen world.')),
      h('ul', { class: 'diag-lista' }, jog.slice(1).map(m => h('li', {}, h('a', { class: 'diag-op', href: `#/diagnostico/${m.numero}` }, cena(m.lugar),
        h('span', { class: 'diag-txt' }, h('span', { class: 'diag-n' }, L(`Janela ${m.numero}`, `Window ${m.numero}`)), h('b', {}, tx(m.titulo)), h('span', { class: 'diag-perg' }, L(`começar aqui · ${(jog.indexOf(m)) * 2} perguntas`, `start here · ${jog.indexOf(m) * 2} questions`))))))),
      h('p', { class: 'small' }, L('Errou? Sem problema: nada se perde, e você começa do Mundo 01 com tudo liberado em ordem.', 'Missed some? No problem: nothing is lost, and you start from World 01 in order.'))));
    return null;
  }
  const exs = jog.slice(0, k).flatMap(m => m.licoes.slice(0, 2).map(id => {
    const d = C.licoes[id];
    const ex = (d.exercicios || []).find(e => ['escolha'].includes(e.tipo));
    return ex ? { ...ex, _origem: d.titulo, quem: ex.quem || d.quem, pistas: [] } : null;
  })).filter(Boolean);
  let certas = 0;
  return abrirLicao({ id: 'diagnostico', tipo: 'revisao', titulo: { pt: 'Diagnóstico', en: 'Placement test' }, exercicios: exs }, raiz, {
    C, lugar: 'm04', mundo: L('Diagnóstico', 'Placement test'), aoSair: () => { location.hash = '#/'; },
    revisao: {
      aoResponder: (ex, ok) => { if (ok) certas++; },
      aoFim: ({ palco, botao }) => {
        const passou = certas >= Math.ceil(exs.length * 0.75);
        if (passou) {
          const ids = jog.slice(0, k).flatMap(m => [...m.licoes, m.desafio]);
          E.liberarPorDiagnostico(ids, alvo);
          E.ganharXP(10);
        }
        limpar(palco).append(h('section', { class: 'fim-licao' },
          h('p', { class: 'kicker' }, L('Diagnóstico', 'Placement test')),
          h('h2', { tabindex: '-1' }, L(`Você acertou ${certas} de ${exs.length}`, `You got ${certas} of ${exs.length}`)),
          h('p', {}, passou ? L(`Mundos anteriores concluídos. Você começa no Mundo ${alvo}. Se quiser, as lições puladas continuam abertas para rever.`, `Earlier worlds marked complete. You start at World ${alvo}. The skipped lessons stay open if you want to revisit them.`)
            : L('Ainda não deu para pular, e tudo bem: começar do Mundo 01 vai ser rápido para você. As primeiras lições levam poucos minutos.', 'Not enough to skip yet, and that is fine: starting from World 01 will be quick for you. The first lessons take just a few minutes.'))));
        palco.querySelector('h2').focus();
        som(passou ? 'fim' : 'passo');
        botao(passou ? L('Ir para a catedral', 'Go to the cathedral') : L('Começar do Mundo 01', 'Start from World 01'), () => { location.hash = passou ? '#/' : `#/licao/${C.ordem[0]}`; });
      },
    },
  });
}

// ---------- rotas ----------
function rota() {
  encerrarTela?.(); encerrarTela = null;
  document.body.classList.remove('em-foco');
  const [, tela, id] = (location.hash || '').match(/^#\/([\w-]+)(?:\/([\w-]+))?/) || [];
  document.title = t('titulo');
  const voltar = () => { location.hash = '#/'; };
  if (tela === 'licao' && C.licoes[id]) {
    if (!liberada(id)) { aindaFechada(); location.replace('#/'); return; }
    const def = C.licoes[id], m = mundoDe(id);
    const i = C.ordem.indexOf(id), prox = C.ordem[i + 1];
    document.title = `${tx(def.titulo)} · Armadillo.ts`;
    encerrarTela = abrirLicao(def, raiz, { C, refazer: rota, certificado: () => cursoCompleto(C), mundo: tx(m.titulo), lugar: m.lugar, aoSair: () => { montarTopo(); voltar(); }, proxima: prox ? () => { montarTopo(); location.hash = `#/licao/${prox}`; } : null });
  } else if (tela === 'revisao') {
    document.title = `${L('Revisão', 'Review')} · Armadillo.ts`;
    encerrarTela = telaRevisao(C, raiz, { aoSair: () => { montarTopo(); voltar(); } });
  } else if (tela === 'diagnostico') {
    document.title = `${L('Diagnóstico', 'Placement test')} · Armadillo.ts`;
    encerrarTela = telaDiagnostico(id);
  } else if (tela === 'caderno') {
    document.title = `${L('Caderno de conceitos', 'Concept notebook')} · Armadillo.ts`;
    telaCaderno();
  } else if (tela === 'colecao') {
    document.title = `${L('Coleção', 'Collection')} · Armadillo.ts`;
    telaColecao();
  } else if (tela === 'certificado') {
    document.title = `${L('Certificado', 'Certificate')} · Armadillo.ts`;
    telaCertificado(C, raiz);
  } else telaInicio();
  const foco = raiz.querySelector('h1');
  if (foco) foco.focus({ preventScroll: true });
  scrollTo(0, 0);
}

async function iniciar() {
  E.carregar();
  setLang(idiomaInicial());
  aplicarAjustes();
  montarTopo();
  try { C = await carregarConteudo(); }
  catch { limpar(raiz).append(h('div', { class: 'envelope vazio' }, h('p', {}, t('erroCarregar')), h('button', { class: 'btn primario', type: 'button', onclick: () => location.reload() }, L('Tentar de novo', 'Try again')))); return; }
  addEventListener('hashchange', rota);
  rota();
  iniciarMetricas();
  const aoMudarConta = () => {
    montarTopo();
    const tela = (location.hash.match(/^#\/([\w-]+)/) || [])[1];
    if (!['licao', 'revisao', 'diagnostico'].includes(tela)) rota();
  };
  // Chegou progresso da conta ou de outra aba: a tela não é refeita por baixo de quem está respondendo, escrevendo ou navegando nela.
  let quem = usuario()?.id;
  const semAtrapalhar = () => {
    const trocou = quem !== usuario()?.id, foco = document.activeElement, campos = 'input, textarea, select, [contenteditable="true"]';
    quem = usuario()?.id;
    const ocupada = raiz.contains(foco) && (trocou ? foco.matches(campos) : foco !== raiz && !foco.matches('h1'));
    if (ocupada || (!trocou && (!telaDeConsulta() || raiz.querySelector('input[type="text"], textarea, [contenteditable="true"]')))) { montarTopo(); return; }
    const y = scrollY; aoMudarConta(); if (!trocou) scrollTo(0, y);
  };
  E.quandoVierDeFora(() => { aplicarAjustes(); semAtrapalhar(); });
  iniciarConta(semAtrapalhar);
}
iniciar();
