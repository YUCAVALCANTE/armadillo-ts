// Armadillo.ts: a prévia. Roda num quadro isolado (sandbox, sem a origem do jogo): o código da pessoa não alcança a página,
// o progresso nem a rede. Primeiro as provas, num palco coberto; depois o componente aparece.
(() => {
  const pai = window.parent, RTL = OFICINA_REACT.modulos['@testing-library/react'];
  const { createRoot } = OFICINA_REACT.modulos['react-dom/client'], React = OFICINA_REACT.modulos.react;
  let n = 0;
  const carrega = (nome, js) => new Promise((ok, ruim) => {
    const chave = `__m${++n}`, s = document.createElement('script');
    s.src = URL.createObjectURL(new Blob([`window.${chave} = function (require, module, exports) {${js}\n};\n//# sourceURL=${nome}`], { type: 'text/javascript' }));
    s.onload = () => { URL.revokeObjectURL(s.src); s.remove(); ok(window[chave]); };
    s.onerror = () => ruim(new Error(`não carregou ${nome}`));
    document.head.append(s);
  });
  let axe = null;
  globalThis._axe = async el => {
    axe ||= new Promise((ok, ruim) => { const s = document.createElement('script'); s.src = 'js/vendor/axe.js'; s.onload = () => ok(window.axe); s.onerror = ruim; document.head.append(s); });
    const r = await (await axe).run(el || document.body, { preload: false, runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'], rules: { 'color-contrast': { enabled: false }, 'document-title': { enabled: false }, 'html-has-lang': { enabled: false } } });
    return r.violations.map(v => `${v.id}: ${v.nodes[0]?.html?.slice(0, 80)}`);
  };
  // Com a janela do navegador fora de uso, focus() muda o elemento ativo mas não dispara os eventos de foco. Sem eles, o que o
  // teste digita não chega ao React, e um código certo seria reprovado. Durante as provas, os eventos que faltarem saem daqui.
  let provando = false;
  const avisa = (el, tipo, outro) => el.dispatchEvent(new FocusEvent(tipo, { bubbles: tipo.startsWith('focusi') || tipo.startsWith('focuso'), composed: true, relatedTarget: outro }));
  for (const nome of ['focus', 'blur']) {
    const nativo = HTMLElement.prototype[nome];
    HTMLElement.prototype[nome] = function (...a) {
      const antes = document.activeElement; let veio = false;
      const ouve = () => { veio = true; };
      addEventListener(nome, ouve, true); nativo.apply(this, a); removeEventListener(nome, ouve, true);
      const agora = document.activeElement;
      if (!provando || veio || antes === agora) return;
      const saiu = antes && antes !== document.body && antes.isConnected ? antes : null, entrou = agora && agora !== document.body ? agora : null;
      if (saiu) { avisa(saiu, 'blur', entrou); avisa(saiu, 'focusout', entrou); }
      if (entrou) { avisa(entrou, 'focus', saiu); avisa(entrou, 'focusin', saiu); }
    };
  }
  const erros = [];
  addEventListener('error', e => { e.preventDefault(); erros.push(OFICINA.erroDe(e.error || e.message)); });
  addEventListener('unhandledrejection', e => { e.preventDefault(); erros.push(OFICINA.erroDe(e.reason)); });
  const altura = () => pai.postMessage({ oficina: 'altura', h: Math.ceil(document.getElementById('palco').getBoundingClientRect().height) + 24 }, '*');

  addEventListener('message', async e => {
    if (e.source !== pai || !e.data?.js) return;
    const p = e.data;
    document.documentElement.lang = p.idioma || 'pt-BR';
    globalThis.IS_REACT_ACT_ENVIRONMENT = true;
    document.body.classList.add('provando'); provando = true;
    RTL.configure({ asyncUtilTimeout: 1500, getElementError: t => { const x = new Error(String(t).split('\n')[0]); x.name = 'TestingLibraryElementError'; return x; } });
    const r = await OFICINA.rodar(p, carrega);
    document.body.classList.remove('provando'); provando = false;
    globalThis.IS_REACT_ACT_ENVIRONMENT = false;
    if (!r.erro && p.mostra) {
      try {
        const m = await OFICINA.abrir({ ...p.js }, p.entrada, carrega);
        const Mostra = m.Mostra || m.Demo || m.App || m.default;
        class Rede extends React.Component { state = { e: null }; static getDerivedStateFromError(x) { return { e: x }; } render() { return this.state.e ? React.createElement('p', { className: 'quebrou', role: 'alert' }, String(this.state.e?.message || this.state.e)) : this.props.children; } }
        if (Mostra) {
          createRoot(document.getElementById('palco'), { onCaughtError: x => erros.push(OFICINA.erroDe(x)) }).render(React.createElement(Rede, null, React.createElement(Mostra)));
          const palco = document.getElementById('palco');
          for (let i = 0; i < 40 && !palco.firstChild; i++) await new Promise(ok => setTimeout(ok, 50)); // o React desenha quando pode: espera de verdade, sem confiar num tempo fixo
          await new Promise(ok => setTimeout(ok, 60));
          new ResizeObserver(altura).observe(document.getElementById('palco')); altura();
          r.vazia = !palco.firstChild;
          if (erros.length && r.vazia) r.erro = erros[0];
        }
      } catch (x) { r.erro = OFICINA.erroDe(x); }
    }
    r.soltos = erros;
    r.avisos = [...new Set(r.avisos)];
    // só dados simples atravessam
    pai.postMessage({ oficina: 'pronto', r: JSON.parse(JSON.stringify(r)) }, '*');
  });
  pai.postMessage({ oficina: 'aberta' }, '*');
})();
