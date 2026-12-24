// Armadillo.ts: o compilador do TypeScript, fora da página. Recebe os arquivos da missão e devolve os diagnósticos
// (com a mensagem original e a tradução da própria Microsoft), o que foi forçado (any, as, !) e o JavaScript de cada arquivo.
// Nada do que a pessoa escreve sai do aparelho.
importScripts('../vendor/typescript.js');

const fonte = new Map(), versao = new Map();
let pt = {}, servico = null, opcoes = {}, raizes = [], comReact = false;
const TIPOS = new URL('../../conteudo/tipos/', self.location.href);
const pega = async n => { const r = await fetch(new URL(`${n}.json`, TIPOS)); if (!r.ok) throw new Error(`${n}.json: ${r.status}`); return r.json(); };
const PROVA = `type Igual<A, B> = (<T>() => T extends A ? 1 : 2) extends (<T>() => T extends B ? 1 : 2) ? true : false;
type Vale<T extends true> = T;
type EhAny<T> = 0 extends 1 & T ? true : false;
declare const _saida: string[]; declare const _codigo: string; declare function _prova(n: number, fn: () => unknown): void;
declare function _espera(ms: number): Promise<void>; declare function _axe(el?: Element): Promise<string[]>;`;

const guardar = (nome, txt) => { if (fonte.get(nome) !== txt) { fonte.set(nome, txt); versao.set(nome, (versao.get(nome) || 0) + 1); } };

let base = null, react = null;
async function preparar(querReact) {
  base ||= Promise.all([pega('base'), pega('mensagens-pt')]).then(([b, m]) => { Object.entries(b).forEach(([k, v]) => guardar(k, v)); pt = m; guardar('/_prova.d.ts', PROVA); });
  if (querReact) react ||= pega('react').then(r => { Object.entries(r).forEach(([k, v]) => guardar(k, v)); });
  try { await base; if (querReact) await react; } catch (e) { base = react = null; throw e; }
  comReact = !!react;
}

const PADRAO = {
  target: ts.ScriptTarget.ES2023, module: ts.ModuleKind.ESNext, moduleResolution: ts.ModuleResolutionKind.Bundler, moduleDetection: ts.ModuleDetectionKind.Force,
  lib: ['lib.es2023.d.ts', 'lib.dom.d.ts'], strict: true, noEmit: true, skipLibCheck: true, jsx: ts.JsxEmit.ReactJSX, types: [], esModuleInterop: true, allowImportingTsExtensions: true,
};
const resolver = (nome, de) => {
  const tenta = c => { const b = c.replace(/\/+$/, ''); return [b, `${b}.ts`, `${b}.tsx`, `${b}.d.ts`, `${b}/index.d.ts`].find(f => fonte.has(f) && /\.tsx?$/.test(f)); };
  const pasta = de.slice(0, de.lastIndexOf('/') + 1);
  return nome.startsWith('.') ? tenta(new URL(nome, `file://${pasta}`).pathname) : tenta(`/node_modules/${nome}`);
};
const host = {
  getScriptFileNames: () => raizes, getScriptVersion: f => String(versao.get(f) || 0),
  getScriptSnapshot: f => (fonte.has(f) ? ts.ScriptSnapshot.fromString(fonte.get(f)) : undefined),
  getCurrentDirectory: () => '/', getCompilationSettings: () => ({ ...PADRAO, ...opcoes }), getDefaultLibFileName: () => '/lib/lib.es2023.d.ts',
  fileExists: f => fonte.has(f), readFile: f => fonte.get(f), directoryExists: d => [...fonte.keys()].some(k => k.startsWith(d.replace(/\/?$/, '/'))), getDirectories: () => [],
  resolveModuleNameLiterals: (lits, de) => lits.map(l => { const f = resolver(l.text, de); return { resolvedModule: f ? { resolvedFileName: f, extension: f.endsWith('.d.ts') ? '.d.ts' : f.endsWith('.tsx') ? '.tsx' : '.ts', isExternalLibraryImport: f.startsWith('/node_modules') } : undefined }; }),
};
servico = ts.createLanguageService(host, ts.createDocumentRegistry());

function montarProjeto(arquivos, op) {
  opcoes = op || {};
  for (const f of [...fonte.keys()]) if (!/^\/(lib|node_modules)\/|\.d\.ts$/.test(f) && !(f in arquivos)) fonte.delete(f);
  Object.entries(arquivos).forEach(([f, t]) => guardar(f, t));
  raizes = [...Object.keys(arquivos), '/_prova.d.ts', '/testes.d.ts'];
}

// ---------- mensagens ----------
const modelos = {};
Object.values(ts.Diagnostics || {}).forEach(d => { if (d && d.code) modelos[d.code] = d.message; });
function traduzir(cod, msg) {
  const m = modelos[cod], alvo = pt[cod];
  if (!m || !alvo) return null;
  const ordem = [], re = new RegExp('^' + m.split(/(\{\d\})/).map(p => (/^\{\d\}$/.test(p) ? (ordem.push(p), '([\\s\\S]*?)') : p.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'))).join('') + '$');
  const r = msg.match(re);
  return r ? alvo.replace(/\{\d\}/g, x => r[ordem.indexOf(x) + 1] ?? x) : null;
}
function linhas(m, cod, n = 0) {
  if (typeof m === 'string') return [{ n, en: m, pt: traduzir(cod, m) }];
  return [{ n, en: m.messageText, pt: traduzir(m.code, m.messageText) }, ...(m.next || []).flatMap(x => linhas(x, x.code, n + 1))];
}
function diagnostico(d) {
  const a = d.file ? ts.getLineAndCharacterOfPosition(d.file, d.start) : { line: 0, character: 0 };
  return { arquivo: d.file?.fileName, ini: d.start, fim: d.start + d.length, linha: a.line + 1, col: a.character + 1, cod: d.code, msg: linhas(d.messageText, d.code) };
}
const diagsDe = f => [...servico.getSyntacticDiagnostics(f), ...servico.getSemanticDiagnostics(f)].filter(d => d.category === ts.DiagnosticCategory.Error).map(diagnostico).sort((a, b) => a.ini - b.ini);

// ---------- o que cala o compilador em vez de resolver ----------
function forcados(f) {
  const sf = servico.getProgram().getSourceFile(f), r = [];
  const linha = p => sf.getLineAndCharacterOfPosition(p).line + 1;
  const ve = no => {
    if (no.kind === ts.SyntaxKind.AnyKeyword) r.push({ que: 'any', linha: linha(no.getStart()) });
    else if (ts.isAsExpression(no) && !(ts.isTypeReferenceNode(no.type) && no.type.getText() === 'const')) r.push({ que: 'as', linha: linha(no.getStart()) });
    else if (ts.isTypeAssertionExpression(no)) r.push({ que: 'as', linha: linha(no.getStart()) });
    else if (ts.isNonNullExpression(no)) r.push({ que: '!', linha: linha(no.getStart()) });
    ts.forEachChild(no, ve);
  };
  ve(sf);
  for (const m of sf.text.matchAll(/@ts-(ignore|expect-error|nocheck)/g)) r.push({ que: 'ts-ignore', linha: linha(m.index) });
  return r.map(x => ({ ...x, arquivo: f }));
}

// ---------- JavaScript para rodar: sem os tipos, e com um contador nos laços para nenhum travar a tela ----------
const guardaLacos = ctx => sf => {
  const F = ctx.factory;
  const ve = no => {
    no = ts.visitEachChild(no, ve, ctx);
    if (!ts.isIterationStatement(no, false)) return no;
    const lin = no.pos >= 0 ? sf.getLineAndCharacterOfPosition(no.getStart ? no.getStart(sf) : no.pos).line + 1 : 0;
    const conta = F.createExpressionStatement(F.createCallExpression(F.createIdentifier('__volta'), undefined, [F.createNumericLiteral(lin)]));
    const corpo = F.createBlock([conta, ...(ts.isBlock(no.statement) ? no.statement.statements : [no.statement])], true);
    if (ts.isForStatement(no)) return F.updateForStatement(no, no.initializer, no.condition, no.incrementor, corpo);
    if (ts.isForOfStatement(no)) return F.updateForOfStatement(no, no.awaitModifier, no.initializer, no.expression, corpo);
    if (ts.isForInStatement(no)) return F.updateForInStatement(no, no.initializer, no.expression, corpo);
    if (ts.isWhileStatement(no)) return F.updateWhileStatement(no, no.expression, corpo);
    if (ts.isDoStatement(no)) return F.updateDoStatement(no, corpo, no.expression);
    return no;
  };
  return ts.visitNode(sf, ve);
};
const emitir = (f, t) => ts.transpileModule(t, { fileName: f, compilerOptions: { target: ts.ScriptTarget.ES2022, module: ts.ModuleKind.CommonJS, jsx: ts.JsxEmit.ReactJSX, esModuleInterop: true }, transformers: { before: [guardaLacos] } }).outputText;

// provas: [{ tipo: 'tipo' | 'roda' | 'teste', codigo }]. Vão para o fim do arquivo principal (enxergam tudo o que a pessoa criou),
// ou para um arquivo próprio quando a missão tem vários arquivos (pedido.provaImporta diz o que ele importa).
function compilar(p) {
  montarProjeto(p.arquivos, p.opcoes);
  const editaveis = p.editaveis || Object.keys(p.arquivos);
  const erros = Object.keys(p.arquivos).flatMap(diagsDe);
  const r = { erros, forcados: editaveis.flatMap(forcados), js: {}, provasTipo: {} };
  const sintaxe = Object.keys(p.arquivos).some(f => servico.getSyntacticDiagnostics(f).length);
  if (sintaxe) return { ...r, sintaxe: true };
  const provas = p.provas || [];
  if (provas.length && !erros.length) {
    const alvo = p.provaImporta != null ? '/_provas.tsx' : p.principal, pos = [];
    let t = p.provaImporta != null ? p.provaImporta + '\n' : p.arquivos[p.principal] + '\n;\n';
    let roda = t; // as provas de tipo só existem para o compilador: não vão para o JavaScript
    provas.forEach((x, i) => {
      const ini = t.length;
      t += x.tipo === 'tipo' ? `namespace _tipo${i} {\n${x.codigo}\n}\n` : x.tipo === 'roda' ? `_prova(${i}, async () => (${x.codigo}));\n` : x.tipo === 'teste' ? `_prova(${i}, async () => {\n${x.codigo}\n});\n` : '';
      if (x.tipo !== 'tipo') roda += t.slice(ini);
      pos.push([ini, t.length]);
    });
    const arquivos = { ...p.arquivos, [alvo]: t };
    montarProjeto(arquivos, p.opcoes);
    const ds = diagsDe(alvo);
    provas.forEach((x, i) => { if (x.tipo === 'tipo') { const d = ds.find(e => e.ini >= pos[i][0] && e.ini < pos[i][1]); r.provasTipo[i] = d ? d.msg[0].en : true; } });
    r.alvo = alvo;
    for (const [f, txt] of Object.entries(arquivos)) r.js[f] = emitir(f, f === alvo ? roda : txt);
  } else for (const [f, txt] of Object.entries(p.arquivos)) r.js[f] = emitir(f, txt);
  for (const [i, m] of (p.mutantes || []).entries()) (r.mutantes ||= []).push({ [m.arquivo]: emitir(m.arquivo, m.codigo) });
  if (p.mostra) r.mostra = p.mostra;
  return r;
}

// ---------- o tipo debaixo do cursor ----------
function tipoEm(p) {
  montarProjeto(p.arquivos, p.opcoes);
  const q = servico.getQuickInfoAtPosition(p.arquivo, p.pos);
  if (!q) return null;
  return { txt: ts.displayPartsToString(q.displayParts), de: q.textSpan.start, ate: q.textSpan.start + q.textSpan.length };
}

self.onmessage = async e => {
  const { id, tipo, pedido } = e.data;
  try {
    await preparar(pedido?.react);
    if (tipo === 'preparar') { compilar({ arquivos: { '/main.ts': 'export {};' } }); self.postMessage({ id, r: {} }); return; }
    self.postMessage({ id, r: tipo === 'tipo' ? tipoEm(pedido) : compilar(pedido) });
  } catch (err) { self.postMessage({ id, falha: String(err?.stack || err).slice(0, 600) }); }
};
