// Armadillo.ts: o projeto final (mundo 10), "A janela viva". Nota por critério e o projeto inteiro para levar embora, pronto
// para abrir com `npm install` e `npm run dev`.
import { L } from './i18n.js';
import { h, icone } from './ui.js';

// Pesos da rubrica do GDD. Quem resolve sozinho, mesmo depois de tentar várias vezes, leva o critério inteiro; quem precisou
// da resposta pronta leva 60%. Com 75 o projeto conta, e dá para refazer quantas vezes quiser.
export const RUBRICA = { dados: 25, componentes: 30, validacao: 25, clareza: 20 };
export const MINIMO = 75;
const NOMES = {
  dados: ['Modelagem de dados e contratos', 'Data modelling and contracts'],
  componentes: ['Componentes e comportamento', 'Components and behaviour'],
  validacao: ['Validação, estados de erro e testes', 'Validation, error states and tests'],
  clareza: ['Acessibilidade, documentação e clareza', 'Accessibility, documentation and clarity'],
};
export const pontos = notas => Object.entries(RUBRICA).reduce((s, [k, p]) => s + Math.round(p * (notas[k] ?? 0)), 0);

export function tabelaRubrica(notas) {
  const n = pontos(notas);
  return h('table', { class: 'rubrica' }, h('caption', {}, n >= MINIMO ? L(`Seu projeto: ${n} de 100`, `Your project: ${n} out of 100`) : L(`Seu projeto: ${n} de 100. O mínimo é ${MINIMO}.`, `Your project: ${n} out of 100. The minimum is ${MINIMO}.`)),
    h('tbody', {}, Object.entries(RUBRICA).map(([k, p]) => h('tr', {}, h('th', { scope: 'row' }, L(...NOMES[k])), h('td', {}, `${Math.round(p * (notas[k] ?? 0))}/${p}`)))));
}

// ---------- um .zip simples, sem compressão ----------
const TAB = Array.from({ length: 256 }, (_, n) => { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; return c >>> 0; });
const crc = b => { let c = 0xFFFFFFFF; for (const x of b) c = TAB[(c ^ x) & 255] ^ (c >>> 8); return (c ^ 0xFFFFFFFF) >>> 0; };
export function zip(arquivos) {
  const enc = new TextEncoder(), partes = [], centro = []; let pos = 0;
  const cab = (sig, campos) => { const v = new DataView(new ArrayBuffer(campos.reduce((s, [t]) => s + t, 4))); v.setUint32(0, sig, true); let i = 4; for (const [t, x] of campos) { if (t === 2) v.setUint16(i, x, true); else v.setUint32(i, x, true); i += t; } return new Uint8Array(v.buffer); };
  for (const [nome, txt] of Object.entries(arquivos)) {
    const n = enc.encode(nome), d = enc.encode(txt), comum = [[2, 20], [2, 0x0800], [2, 0], [2, 0], [2, 0x5A21], [4, crc(d)], [4, d.length], [4, d.length], [2, n.length], [2, 0]];
    const l = cab(0x04034b50, comum);
    partes.push(l, n, d);
    centro.push(cab(0x02014b50, [[2, 20], ...comum, [2, 0], [2, 0], [2, 0], [4, 0], [4, pos]]), n);
    pos += l.length + n.length + d.length;
  }
  const tam = centro.reduce((s, x) => s + x.length, 0), q = Object.keys(arquivos).length;
  return new Blob([...partes, ...centro, cab(0x06054b50, [[2, 0], [2, 0], [2, q], [2, q], [4, tam], [4, pos], [2, 0]])], { type: 'application/zip' });
}

// O que falta em volta do código para ele rodar fora daqui: Vite, TypeScript estrito, Vitest e a esteira de conferência
const EM_VOLTA = {
  'package.json': JSON.stringify({ name: 'janela-viva', private: true, version: '1.0.0', type: 'module', scripts: { dev: 'vite', typecheck: 'tsc --noEmit', test: 'vitest run', build: 'npm run typecheck && vite build' }, dependencies: { react: '^19.0.0', 'react-dom': '^19.0.0' }, devDependencies: { '@testing-library/jest-dom': '^6.0.0', '@testing-library/react': '^16.0.0', '@testing-library/user-event': '^14.0.0', '@types/react': '^19.0.0', '@types/react-dom': '^19.0.0', '@vitejs/plugin-react': 'latest', jsdom: 'latest', typescript: 'latest', vite: 'latest', vitest: 'latest' } }, null, 2) + '\n',
  'tsconfig.json': JSON.stringify({ compilerOptions: { target: 'es2023', lib: ['es2023', 'dom', 'dom.iterable'], module: 'esnext', moduleResolution: 'bundler', jsx: 'react-jsx', strict: true, noUncheckedIndexedAccess: true, noEmit: true, skipLibCheck: true, types: ['vitest/globals', '@testing-library/jest-dom'] }, include: ['src'] }, null, 2) + '\n',
  'vite.config.ts': "import { defineConfig } from 'vitest/config';\nimport react from '@vitejs/plugin-react';\n\nexport default defineConfig({\n  plugins: [react()],\n  test: { environment: 'jsdom', globals: true, setupFiles: './src/preparar-testes.ts' },\n});\n",
  'src/preparar-testes.ts': "import '@testing-library/jest-dom/vitest';\n",
  '.github/workflows/ci.yml': 'name: ci\non: [push, pull_request]\njobs:\n  conferir:\n    runs-on: ubuntu-latest\n    steps:\n      - uses: actions/checkout@v4\n      - uses: actions/setup-node@v4\n        with: { node-version: 22 }\n      - run: npm install\n      - run: npm run typecheck\n      - run: npm test\n      - run: npm run build\n',
  '.gitignore': 'node_modules\ndist\n',
};
export function montarProjeto(obra) {
  const lang = L('pt-BR', 'en'), src = Object.fromEntries(Object.entries(obra).map(([k, v]) => [/\.tsx?$/.test(k) ? `src${k}` : k.slice(1), v]));
  return { ...EM_VOLTA, ...src,
    'index.html': `<!doctype html>\n<html lang="${lang}">\n  <head>\n    <meta charset="utf-8">\n    <meta name="viewport" content="width=device-width, initial-scale=1">\n    <title>${L('A janela viva', 'The living window')}</title>\n  </head>\n  <body>\n    <div id="root"></div>\n    <script type="module" src="/src/main.tsx"></script>\n  </body>\n</html>\n`,
    'src/main.tsx': "import { StrictMode } from 'react';\nimport { createRoot } from 'react-dom/client';\nimport { App } from './App';\n\nconst raiz = document.getElementById('root');\nif (!raiz) throw new Error('#root');\ncreateRoot(raiz).render(\n  <StrictMode>\n    <App />\n  </StrictMode>,\n);\n" };
}

export function botoesProjeto(obra) {
  const levar = () => {
    const a = h('a', { href: URL.createObjectURL(zip(montarProjeto(obra))), download: L('janela-viva.zip', 'living-window.zip') });
    document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000);
  };
  return h('div', { class: 'obra-arquivos', role: 'group', 'aria-label': L('Baixar o projeto', 'Download the project') },
    h('button', { class: 'btn alt mini', type: 'button', onclick: levar }, icone('baixar'), L('Baixar o projeto (.zip)', 'Download the project (.zip)')),
    h('p', { class: 'small' }, L('Vem com Vite, TypeScript estrito, Vitest e a conferência automática do GitHub. Abra a pasta e rode npm install e npm run dev.', 'It comes with Vite, strict TypeScript, Vitest and a GitHub check. Open the folder and run npm install and npm run dev.')));
}
