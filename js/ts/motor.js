// Armadillo.ts: roda o JavaScript da missão, no worker (código sem tela) ou dentro da prévia (React).
// Traz o console, um recorte do Vitest (test, expect, vi.fn) e a conferência das provas. Script comum, sem módulo.
(() => {
  const g = globalThis;
  // ---------- console ----------
  const saida = [];
  const mostra = (v, f = 0, vistos = []) => {
    if (typeof v === 'string') return f ? JSON.stringify(v).replace(/^"|"$/g, "'").replace(/\\"/g, '"') : v;
    if (typeof v === 'bigint') return `${v}n`;
    if (typeof v === 'function') return `[Function: ${v.name || 'anonymous'}]`;
    if (v === null || typeof v !== 'object') return Object.is(v, -0) ? '-0' : String(v);
    if (vistos.includes(v)) return '[Circular]';
    if (v instanceof Error) return `${v.name}: ${v.message}`;
    if (v instanceof Date) return isNaN(v) ? 'Invalid Date' : v.toISOString();
    if (g.Element && v instanceof Element) return `<${v.tagName.toLowerCase()}>`;
    const d = [...vistos, v], x = y => mostra(y, f + 1, d);
    let ps, a = '{ ', b = ' }';
    if (Array.isArray(v)) { ps = v.map(x); a = '[ '; b = ' ]'; }
    else if (v instanceof Map) { ps = [...v].map(([k, y]) => `${x(k)} => ${x(y)}`); a = `Map(${v.size}) { `; }
    else if (v instanceof Set) { ps = [...v].map(x); a = `Set(${v.size}) { `; }
    else { ps = Object.entries(v).map(([k, y]) => `${/^[\w$]+$/.test(k) ? k : `'${k}'`}: ${x(y)}`); const n = v.constructor?.name; if (n && n !== 'Object') a = `${n} { `; }
    if (!ps.length) return (a + b).replace(/\s+/g, '');
    const uma = a + ps.join(', ') + b;
    return uma.length <= 72 ? uma : `${a.trim()}\n${ps.map(p => '  ' + p.replace(/\n/g, '\n  ')).join(',\n')}\n${b.trim()}`;
  };
  const avisos = [];
  const linha = (...a) => { if (saida.length < 400) saida.push(a.map(v => mostra(v)).join(' ')); };
  const orig = g.console;
  // os avisos do React chegam como modelo (%s): vão para a lista de avisos, não para a saída
  const doReact = (...a) => { let i = 1; const t = String(a[0]).replace(/%[sdo]/g, () => mostra(a[i++])); avisos.push(t.split('\n')[0].trim()); };
  g.console = { ...orig, log: linha, info: linha, debug: linha, table: linha, warn: linha, error: (...a) => (typeof a[0] === 'string' && (/%s/.test(a[0]) || /React|act\(|key.*prop|hydrat|component/i.test(a[0])) ? doReact(...a) : linha(...a)) };

  // ---------- laços ----------
  let voltas = 0;
  g.__volta = l => { if (++voltas > 2e6) { voltas = 0; const e = new Error(`${l}`); e.name = 'LoopSemFim'; throw e; } };

  // ---------- expect ----------
  const igual = (a, b, est) => {
    if (Object.is(a, b)) return true;
    if (b && b.__casa) return b.__casa(a);
    if (typeof a !== 'object' || typeof b !== 'object' || !a || !b) return false;
    if (est && Object.getPrototypeOf(a) !== Object.getPrototypeOf(b)) return false;
    if (Array.isArray(a) !== Array.isArray(b)) return false;
    if (a instanceof Date) return b instanceof Date && +a === +b;
    if (a instanceof Error) return b instanceof Error && a.message === b.message;
    if (a instanceof Map) return b instanceof Map && a.size === b.size && [...a].every(([k, v]) => b.has(k) && igual(v, b.get(k), est));
    if (a instanceof Set) return b instanceof Set && a.size === b.size && [...a].every(v => [...b].some(w => igual(v, w, est)));
    const k = o => Object.keys(o).filter(x => est || o[x] !== undefined), ka = k(a), kb = k(b);
    return ka.length === kb.length && ka.every(x => Object.hasOwn(b, x) && igual(a[x], b[x], est));
  };
  const parte = (a, b) => (b && typeof b === 'object' && !b.__casa && a && typeof a === 'object' ? (Array.isArray(b) ? Array.isArray(a) && a.length === b.length : true) && Object.keys(b).every(k => parte(a[k], b[k])) : igual(a, b));
  const m = (v, n) => mostra(v, 1);
  const lancou = (f, e) => { let err; if (typeof f === 'function') { try { f(); return [false, 'não lançou erro / did not throw']; } catch (x) { err = x; } } else err = f; const t = String(err?.message ?? err); return [e == null || (typeof e === 'function' ? err instanceof e : e instanceof RegExp ? e.test(t) : t.includes(e)), `lançou / threw: ${t}`]; };
  const casa = {
    toBe: (a, b) => Object.is(a, b), toEqual: (a, b) => igual(a, b), toStrictEqual: (a, b) => igual(a, b, true), toMatchObject: parte,
    toBeTruthy: a => !!a, toBeFalsy: a => !a, toBeNull: a => a === null, toBeUndefined: a => a === undefined, toBeDefined: a => a !== undefined, toBeNaN: a => Number.isNaN(a),
    toBeGreaterThan: (a, b) => a > b, toBeGreaterThanOrEqual: (a, b) => a >= b, toBeLessThan: (a, b) => a < b, toBeLessThanOrEqual: (a, b) => a <= b, toBeCloseTo: (a, b, d = 2) => Math.abs(a - b) < 10 ** -d / 2,
    toContain: (a, b) => (typeof a === 'string' ? a.includes(b) : [...a].includes(b)), toContainEqual: (a, b) => [...a].some(x => igual(x, b)), toHaveLength: (a, n) => a?.length === n,
    toHaveProperty: (a, p, ...v) => { const x = p.split('.').reduce((o, k) => o?.[k], a); return v.length ? igual(x, v[0]) : x !== undefined; }, toMatch: (a, r) => (typeof r === 'string' ? a.includes(r) : r.test(a)), toBeInstanceOf: (a, c) => a instanceof c,
    toThrow: lancou, toHaveBeenCalled: a => a.mock.calls.length > 0, toHaveBeenCalledTimes: (a, n) => a.mock.calls.length === n,
    toHaveBeenCalledWith: (a, ...x) => a.mock.calls.some(c => igual(c, x)), toHaveBeenLastCalledWith: (a, ...x) => igual(a.mock.calls.at(-1), x),
  };
  const dom = g.OFICINA_REACT?.jestDom || {};
  const utils = { matcherHint: n => n, printReceived: v => m(v), printExpected: v => m(v), stringify: v => m(v), RECEIVED_COLOR: x => x, EXPECTED_COLOR: x => x, BOLD_WEIGHT: x => x, diff: () => '', matcherErrorMessage: (a, b, c) => `${a} ${b} ${c}` };
  let conferidas = 0;
  function expect(valor, nega = false) {
    const alvo = {};
    for (const nome of new Set([...Object.keys(casa), ...Object.keys(dom)])) {
      alvo[nome] = (...x) => {
        conferidas++;
        let ok, msg;
        if (casa[nome]) { const r = casa[nome](valor, ...x); [ok, msg] = Array.isArray(r) ? r : [r, `recebido / received: ${m(nome.startsWith('toHaveBeen') ? valor.mock.calls : valor)}`]; }
        else { const r = dom[nome].call({ isNot: nega, equals: igual, utils, promise: '' }, valor, ...x); ok = r.pass; msg = String(r.message()).replace(/\s*\n\s*/g, ' ').slice(0, 220); }
        if (ok === nega) { const e = new Error(`expect(...)${nega ? '.not' : ''}.${nome}(${x.map(y => m(y)).join(', ')}) · ${msg}`); e.name = 'AssertionError'; throw e; }
      };
    }
    Object.defineProperty(alvo, 'not', { get: () => expect(valor, !nega) });
    const espera = q => new Proxy({}, { get: (_, n) => (n === 'not' ? new Proxy({}, { get: (__, k) => async (...x) => expect(await q(), true)[k](...x) }) : async (...x) => expect(await q(), nega)[n](...x)) });
    Object.defineProperty(alvo, 'resolves', { get: () => espera(async () => valor) });
    Object.defineProperty(alvo, 'rejects', { get: () => espera(async () => { let v; try { v = await (typeof valor === 'function' ? valor() : valor); } catch (e) { return e; } throw new Error(`a promessa não falhou / the promise did not reject: ${m(v)}`); }) });
    return alvo;
  }
  const vi = { fn(impl) {
    let atual = impl; const calls = [];
    const f = (...a) => { calls.push(a); return atual?.(...a); };
    return Object.assign(f, { mock: { calls }, mockImplementation(x) { atual = x; return f; }, mockReturnValue(v) { atual = () => v; return f; }, mockResolvedValue(v) { atual = async () => v; return f; }, mockRejectedValue(e) { atual = async () => { throw e; }; return f; } });
  } };

  // ---------- test, describe ----------
  let lista = [], trilha = [], antes = [], depois = [];
  const test = (nome, fn) => lista.push({ nome: [...trilha.map(t => t.nome), nome].join(' › '), fn, antes: [...antes], depois: [...depois] });
  test.each = casos => (nome, fn) => casos.forEach(c => test(nome.replace(/\$(\w+)/g, (_, k) => m(c?.[k])).replace(/%s/, () => mostra(c)), () => fn(c)));
  const describe = (nome, fn) => { const a = [antes, depois]; antes = [...antes]; depois = [...depois]; trilha.push({ nome }); try { fn(); } finally { trilha.pop(); [antes, depois] = a; } };
  const vitest = { test, it: test, describe, expect, vi, beforeEach: f => antes.push(f), afterEach: f => depois.push(f) };

  // ---------- módulos ----------
  const espera = ms => new Promise(r => setTimeout(r, ms));
  const comPrazo = (p, ms, txt) => Promise.race([p, espera(ms).then(() => { throw Object.assign(new Error(txt), { name: 'Tempo' }); })]);
  const erroDe = e => ({ nome: e?.name || 'Error', msg: String(e?.message ?? e).slice(0, 600) });
  function resolver(js, nome, de) {
    if (!nome.startsWith('.')) return nome;
    const b = new URL(nome, `file://${de}`).pathname;
    return [b, `${b}.ts`, `${b}.tsx`].find(f => f in js);
  }
  // carrega(caminho, codigo) devolve a função do módulo; cada ambiente tem o seu jeito
  async function abrir(js, entrada, carrega) {
    const feitos = {}, fns = {};
    for (const [f, c] of Object.entries(js)) fns[f] = await carrega(f, c);
    const exige = de => nome => {
      if (nome === 'vitest') return vitest;
      const lib = g.OFICINA_REACT?.modulos[nome];
      if (lib) return lib;
      const f = resolver(js, nome, de);
      if (!f) throw new Error(`Cannot find module '${nome}'`);
      if (!feitos[f]) { const mod = feitos[f] = { exports: {} }; fns[f](exige(f), mod, mod.exports); }
      return feitos[f].exports;
    };
    return exige('/')('.' + entrada);
  }
  const limpa = () => g.OFICINA_REACT?.modulos['@testing-library/react'].cleanup();
  async function rodarTestes() {
    const r = [];
    for (const t of lista) {
      conferidas = 0; voltas = 0;
      try { await comPrazo((async () => { for (const f of t.antes) await f(); await t.fn(); for (const f of t.depois) await f(); })(), 4000, '4 s'); r.push({ nome: t.nome, ok: true, conferiu: conferidas > 0 }); }
      catch (e) { r.push({ nome: t.nome, ok: false, erro: erroDe(e) }); }
      await limpa();
    }
    return r;
  }
  const zerar = () => { lista = []; trilha = []; antes = []; depois = []; };

  // pedido: { js, entrada, alvo, aguarda, testes: [arquivos], mutantes: [{ arquivo: js }] }
  async function rodar(p, carrega) {
    const provas = {}, fila = [];
    g._saida = saida; g._codigo = p.codigo || ''; g._espera = espera; g.expect ||= expect;
    g._prova = (n, fn) => fila.push([n, fn]);
    Object.assign(g, { vi, ...(g.OFICINA_REACT ? { screen: g.OFICINA_REACT.modulos['@testing-library/react'].screen, within: g.OFICINA_REACT.modulos['@testing-library/react'].within, render: g.OFICINA_REACT.modulos['@testing-library/react'].render, waitFor: g.OFICINA_REACT.modulos['@testing-library/react'].waitFor, renderHook: g.OFICINA_REACT.modulos['@testing-library/react'].renderHook, act: g.OFICINA_REACT.modulos['@testing-library/react'].act, user: g.OFICINA_REACT.modulos['@testing-library/user-event'].userEvent } : {}) });
    const r = { saida, avisos, provas, testes: null, mutantes: null, erro: null };
    try {
      zerar();
      const mods = p.alvo && p.alvo !== p.entrada ? [p.entrada, p.alvo] : [p.alvo || p.entrada];
      for (const f of mods) await abrir(p.js, f, carrega);
      if (p.aguarda) await espera(p.aguarda); else await espera(0);
    } catch (e) { r.erro = erroDe(e); return r; }
    const nSaida = saida.length; r.saida = saida.slice(0, nSaida);
    for (const [n, fn] of fila) {
      voltas = 0;
      try { const v = await comPrazo(fn(), 4000, '4 s'); provas[n] = v === false ? 'false' : true; } catch (e) { provas[n] = `${erroDe(e).nome}: ${erroDe(e).msg}`; }
      await limpa();
    }
    if (p.testes?.length) {
      const bateria = async js => { zerar(); for (const f of p.testes) await abrir(js, f, carrega); return rodarTestes(); };
      try { r.testes = await bateria(p.js); } catch (e) { r.erro = erroDe(e); return r; }
      if (r.testes.length && r.testes.every(t => t.ok)) { r.mutantes = []; for (const mu of p.mutantes || []) { try { r.mutantes.push((await bateria({ ...p.js, ...mu })).some(t => !t.ok)); } catch { r.mutantes.push(true); } } }
    }
    return r;
  }
  g.OFICINA = { rodar, abrir, mostra, erroDe };
})();
