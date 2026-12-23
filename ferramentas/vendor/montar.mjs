// Monta js/vendor/ e conteudo/tipos/ a partir das versões fixas do package.json.
//   cd ferramentas/vendor && npm ci && npm run montar
import { build } from 'esbuild';
import ts from 'typescript';
import fs from 'node:fs';
import path from 'node:path';

const RAIZ = path.resolve(import.meta.dirname, '../..'), NM = path.join(import.meta.dirname, 'node_modules');
const le = p => fs.readFileSync(path.join(NM, p), 'utf8');
const V = p => JSON.parse(le(`${p}/package.json`)).version;

// o compilador, só minificado
await build({ entryPoints: [path.join(NM, 'typescript/lib/typescript.js')], minify: true, outfile: `${RAIZ}/js/vendor/typescript.js`, banner: { js: `/* TypeScript ${V('typescript')} · Microsoft · Apache-2.0 */` }, logLevel: 'error' });
// React em modo de desenvolvimento: é ele que avisa de chave repetida, estado trocado durante o desenho e afins
await build({ entryPoints: ['entrada-react.js'], bundle: true, minify: true, format: 'iife', target: 'es2022', define: { 'process.env.NODE_ENV': '"development"', 'process.env.RTL_SKIP_AUTO_CLEANUP': '"true"', 'process.env': '{}' }, outfile: `${RAIZ}/js/vendor/oficina-react.js`, legalComments: 'none',
  banner: { js: `/* React ${V('react')}, Testing Library (react ${V('@testing-library/react')}, user-event ${V('@testing-library/user-event')}, jest-dom ${V('@testing-library/jest-dom')}) · MIT */` }, logLevel: 'error' });
fs.copyFileSync(path.join(NM, 'axe-core/axe.min.js'), `${RAIZ}/js/vendor/axe.js`);

// as declarações de tipo que o compilador lê no navegador
const semComentario = (nome, t) => ts.createPrinter({ removeComments: true }).printFile(ts.createSourceFile(nome, t, ts.ScriptTarget.Latest)).replace(/^ +/gm, m => ' '.repeat(m.length / 4));
const refs = /\/\/\/\s*<reference lib="([^"]+)"\s*\/>/g;
const libs = {};
const junta = n => { const f = `lib.${n}.d.ts`; if (libs[f]) return; const t = le(`typescript/lib/${f}`); libs[f] = '.'; for (const [, r] of t.matchAll(refs)) junta(r); libs[f] = [...t.matchAll(refs)].map(m => m[0]).join('\n') + '\n' + (n.startsWith('dom') ? semComentario(f, t) : t.replace(/^\/\*!?[\s\S]*?\*\/\s*/, '').replace(refs, '')); };
junta('es2023'); junta('dom');
if (fs.existsSync(path.join(NM, 'typescript/lib/lib.dom.iterable.d.ts'))) junta('dom.iterable');
fs.mkdirSync(`${RAIZ}/conteudo/tipos`, { recursive: true });
const grava = (n, o) => fs.writeFileSync(`${RAIZ}/conteudo/tipos/${n}.json`, JSON.stringify(o) + '\n');
grava('base', { ...Object.fromEntries(Object.entries(libs).map(([k, v]) => [`/lib/${k}`, v])), '/testes.d.ts': fs.readFileSync('testes.d.ts', 'utf8') });
const T = {};
const pt = (de, para) => { T[`/node_modules/${para}`] = le(de); };
pt('@types/react/index.d.ts', 'react/index.d.ts'); pt('@types/react/global.d.ts', 'react/global.d.ts'); pt('@types/react/jsx-runtime.d.ts', 'react/jsx-runtime.d.ts');
pt('@types/react-dom/index.d.ts', 'react-dom/index.d.ts'); pt('@types/react-dom/client.d.ts', 'react-dom/client.d.ts');
T['/node_modules/csstype/index.d.ts'] = semComentario('c.d.ts', le('csstype/index.d.ts'));
grava('react', T);
// as mensagens do compilador em português, da própria Microsoft
const pc = JSON.parse(le('typescript/lib/pt-br/diagnosticMessages.generated.json')), cod = {};
for (const [k, v] of Object.entries(pc)) { const m = k.match(/_(\d+)$/); if (m && Number(m[1]) < 8000) cod[m[1]] = v; }
grava('mensagens-pt', cod);
console.log('js/vendor e conteudo/tipos prontos');
