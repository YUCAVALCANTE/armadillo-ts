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

// O que falta em volta do código para ele rodar fora daqui: Vite, TypeScript estrito, ESLint, Vitest e a esteira de conferência.
// Versões conferidas em dezembro de 2026. O TypeScript fica no 6 porque o typescript-eslint ainda não aceita o 7.
const EM_VOLTA = {
  'package.json': JSON.stringify({
    name: 'janela-viva', private: true, version: '1.0.0', type: 'module', engines: { node: '>=22.12' },
    scripts: { dev: 'vite', typecheck: 'tsc -b', lint: 'eslint .', test: 'vitest run', build: 'npm run typecheck && vite build' },
    dependencies: { react: '^19.3.1', 'react-dom': '^19.3.1' },
    devDependencies: {
      '@testing-library/dom': '^10.4.1', '@testing-library/jest-dom': '^8.0.0', '@testing-library/react': '^16.3.3', '@testing-library/user-event': '^14.6.15',
      '@types/react': '^19.3.4', '@types/react-dom': '^19.3.0', '@vitejs/plugin-react': '^6.4.0', eslint: '^10.17.0', 'eslint-plugin-react-hooks': '^7.1.1',
      jsdom: '^31.3.0', typescript: '~6.0.3', 'typescript-eslint': '^8.77.0', vite: '^8.4.5', vitest: '^5.1.2',
    },
  }, null, 2) + '\n',
  'tsconfig.json': JSON.stringify({ compilerOptions: { target: 'es2023', lib: ['es2023', 'dom', 'dom.iterable'], module: 'esnext', moduleResolution: 'bundler', jsx: 'react-jsx', strict: true, noUncheckedIndexedAccess: true, noEmit: true, skipLibCheck: true, types: ['vite/client', '@testing-library/jest-dom'] }, include: ['src'] }, null, 2) + '\n',
  'eslint.config.js': "import reactHooks from 'eslint-plugin-react-hooks';\nimport { defineConfig, globalIgnores } from 'eslint/config';\nimport tseslint from 'typescript-eslint';\n\nexport default defineConfig([\n  globalIgnores(['dist']),\n  { files: ['src/**/*.{ts,tsx}'], extends: [tseslint.configs.recommended, reactHooks.configs.flat.recommended] },\n]);\n",
  'vite.config.ts': "import react from '@vitejs/plugin-react';\nimport { defineConfig } from 'vitest/config';\n\nexport default defineConfig({\n  plugins: [react()],\n  test: { environment: 'jsdom', globals: true, setupFiles: './src/setup-tests.ts' },\n});\n",
  'src/setup-tests.ts': "import '@testing-library/jest-dom/vitest';\n",
  '.github/workflows/ci.yml': 'name: ci\non:\n  push:\n    branches: [main]\n  pull_request:\npermissions:\n  contents: read\njobs:\n  check:\n    runs-on: ubuntu-latest\n    steps:\n      - uses: actions/checkout@v7\n      - uses: actions/setup-node@v7\n        with: { node-version: 24, cache: npm }\n      - run: npm ci # npm install creates package-lock.json: commit it\n      - run: npm run typecheck\n      - run: npm run lint\n      - run: npm test\n      - run: npx vite build\n',
  '.gitignore': 'node_modules\ndist\n*.tsbuildinfo\n',
};
export function montarProjeto(obra) {
  const lang = L('pt-BR', 'en'), src = Object.fromEntries(Object.entries(obra).map(([k, v]) => [/\.tsx?$/.test(k) ? `src${k}` : k.slice(1), v.endsWith('\n') ? v : `${v}\n`]));
  const barreira = L('Barreira', 'Boundary'), quebrou = L('quebrou', 'broke');
  return { ...EM_VOLTA, ...src,
    'package.json': EM_VOLTA['package.json'].replace('janela-viva', L('janela-viva', 'living-window')),
    'index.html': `<!doctype html>\n<html lang="${lang}">\n  <head>\n    <meta charset="utf-8">\n    <meta name="viewport" content="width=device-width, initial-scale=1">\n    <title>${L('A janela viva', 'The living window')}</title>\n  </head>\n  <body>\n    <div id="root"></div>\n    <script type="module" src="/src/main.tsx"></script>\n  </body>\n</html>\n`,
    [`src/${barreira}.tsx`]: `import { Component, type ReactNode } from 'react';\n\nexport class ${barreira} extends Component<{ children: ReactNode }, { ${quebrou}: boolean }> {\n  state = { ${quebrou}: false };\n\n  static getDerivedStateFromError() {\n    return { ${quebrou}: true };\n  }\n\n  render() {\n    if (!this.state.${quebrou}) return this.props.children;\n    return (\n      <div role="alert">\n        <p>${L('A janela não abriu.', 'The window did not open.')}</p>\n        <button type="button" onClick={() => this.setState({ ${quebrou}: false })}>${L('Tentar de novo', 'Try again')}</button>\n      </div>\n    );\n  }\n}\n`,
    'src/main.tsx': `import { StrictMode } from 'react';\nimport { createRoot } from 'react-dom/client';\nimport { App } from './App';\nimport { ${barreira} } from './${barreira}';\n\nconst root = document.getElementById('root');\nif (!root) throw new Error('${L('Falta o #root no index.html', '#root is missing from index.html')}');\n\ncreateRoot(root).render(\n  <StrictMode>\n    <${barreira}>\n      <App />\n    </${barreira}>\n  </StrictMode>,\n);\n` };
}

export function botoesProjeto(obra) {
  const levar = () => {
    const a = h('a', { href: URL.createObjectURL(zip(montarProjeto(obra))), download: L('janela-viva.zip', 'living-window.zip') });
    document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000);
  };
  return h('div', { class: 'obra-arquivos', role: 'group', 'aria-label': L('Baixar o projeto', 'Download the project') },
    h('button', { class: 'btn alt mini', type: 'button', onclick: levar }, icone('baixar'), L('Baixar o projeto (.zip)', 'Download the project (.zip)')),
    h('p', { class: 'small' }, L('Vem com Vite, TypeScript estrito, ESLint, Vitest e a conferência automática do GitHub. Abra a pasta e rode npm install e npm run dev. O npm install cria o package-lock.json: envie-o junto com o código.', 'It comes with Vite, strict TypeScript, ESLint, Vitest and a GitHub check. Open the folder and run npm install and npm run dev. npm install creates package-lock.json: commit it with the code.')));
}
