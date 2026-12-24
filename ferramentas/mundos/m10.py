"""Mundo 10 · Cathedral: a planta, o contexto, os testes, a esteira e o projeto final, A janela viva."""
from base import P, T, banca, classificar, codigo, encaixe, escolha, glossario, ideia, licao, linha, op, ordenar

glossario({"mudar": "change", "parte": "part", "encomenda": "job", "encomendas": "jobs", "situacao": "stage", "situacoes": "stages", "aberta": "open", "emObra": "inProgress", "entregue": "delivered", "prazo": "deadline", "filtro": "filter", "filtros": "filters", "filtrar": "filterJobs", "avancar": "advance", "aoAvancar": "onAdvance", "aoMudar": "onChange", "aoGuardar": "onSave", "lerEncomendas": "readJobs", "nova": "newJob",
           "fonte": "source", "buscar": "load", "guardar": "save", "sinal": "signal", "invalidos": "invalid", "todas": "all", "busca": "query", "nomes": "names", "atrasada": "late", "estaAtrasada": "isLate", "hoje": "today", "ambiente": "env", "lerAmbiente": "readEnv", "limite": "limit", "endereco": "address", "medidas": "measures", "mediana": "median", "alturas": "heights", "tema": "theme", "claro": "light", "escuro": "dark", "alternar": "toggle",
           "formulario": "jobForm", "leitura": "reading", "bruto": "raw", "motivo": "reason", "campo": "field", "campos": "fields", "mensagem": "message", "tentar": "retry", "tentativa": "attempt", "controle": "controller", "carregando": "loading", "falhou": "failed", "pronto": "ready", "tela": "screenState", "tipo": "kind", "simulada": "simulated", "fonteSimulada": "simulatedSource", "proxima": "next", "rascunho": "draft", "erro": "error", "enviando": "pending", "certo": "ok", "id": "id", "ehTexto": "isText", "dataReal": "realDate", "meio": "middle", "ordenadas": "sorted", "agora": "now", "useEncomendas": "useJobs", "aviso": "notice", "mover": "move", "recuar": "stepBack", "falhas": "failures", "acesa": "lit", "aoTocar": "onTouch", "painel": "panel", "recado": "note", "linha": "row", "mapa": "map", "barreira": "boundary", "quebrou": "broke", "aberto": "opened"})

MUNDO = {"numero": "10", "nome": "Cathedral", "lugar": "m10",
         "titulo": P("Catedral", "Cathedral"),
         "abertura": P("As peças que você cortou em nove mundos viram uma obra só. Agora ela precisa ficar de pé sozinha, na mão de outras pessoas.", "The pieces you cut in nine worlds become a single work. Now it must stand on its own, in other people's hands."),
         "competencia": P("Organizar um aplicativo React tipado em camadas, compartilhar o que é global, escolher os testes certos e entregar com conferência automática e instruções", "Organise a typed React app in layers, share what is global, choose the right tests and ship with automatic checks and instructions")}

LICOES = [
    licao(("A planta antes da pedra", "The plan before the stone"), 12, [
        ideia(("Três camadas", "Three layers"), [
            ("Você já separou sem dar nome. O **domínio** são os tipos e as regras puras (`lerPedido`, `reduzir`). A **borda** fala com o mundo: rede, disco, relógio. A **tela** desenha e avisa o que aconteceu.",
             "You have already split things without naming them. The **domain** is the types and pure rules (`readOrder`, `reducer`). The **edge** talks to the world: network, disk, clock. The **screen** draws and says what happened."),
            ("A regra que importa é a direção: tela e borda importam o domínio; o domínio não importa ninguém. Assim ele se testa em milissegundos e sobrevive à troca do React.",
             "The rule that matters is direction: screen and edge import the domain; the domain imports nobody. So it can be tested in milliseconds and outlives a change of React.")],
            termo=(("Domínio", "Domain"), ("Os tipos e as regras do assunto, sem tela, rede nem framework.", "The subject's types and rules, with no screen, network or framework."))),
        ideia(("Apertar o parafuso", "Tightening the screw"), [
            ("`strict` já vem ligado desde o TypeScript 6. Falta uma opção que muita equipe adota: `noUncheckedIndexedAccess`. Sem ela, `lista[99]` tem tipo `Peca`, e a mentira quebra na tela. Com ela, o tipo é `Peca | undefined`.",
             "`strict` has been on by default since TypeScript 6. One option many teams adopt is still off: `noUncheckedIndexedAccess`. Without it, `list[99]` has type `Piece`, and the lie breaks on screen. With it, the type is `Piece | undefined`."),
            ("Ligue no começo do projeto. Num projeto antigo, ligue por partes: são muitos avisos, e vários são defeitos de verdade.",
             "Turn it on at the start of a project. In an old one, do it in stages: there are many warnings, and several are real defects.")],
            quem="lumen", **T("""
const alturas = [25, 80];
const a = alturas[5];     // number | undefined
a.toFixed(1);             // erro, com razão || an error, and rightly so
for (const x of alturas) x.toFixed(1); // for...of não precisa de prova || for...of needs no proof
""", erra=[18048], opcoes={"noUncheckedIndexedAccess": True})),
    ], [
        classificar(("Onde mora cada arquivo do painel de encomendas?", "Where does each file of the jobs panel live?"),
                    [("dominio", "Domínio", "Domain"), ("borda", "Borda", "Edge"), ("tela", "Tela", "Screen")], [
            ("`avancar(encomendas, id)`: aberta vira em obra", "`advance(jobs, id)`: open becomes in progress", "dominio", "Regra pura, sem React nem rede.", "A pure rule, with no React and no network."),
            ("A função que chama `fetch` com o `AbortSignal`", "The function calling `fetch` with the `AbortSignal`", "borda", "Fala com o servidor.", "It talks to the server."),
            ("`<Filtros filtro={filtro} aoMudar={...} />`", "`<Filters filter={filter} onChange={...} />`", "tela", "Desenha e avisa.", "It draws and reports."),
            ("O tipo `Encomenda`, com as situações possíveis", "The `Job` type, with its possible stages", "dominio", "O vocabulário que os outros usam.", "The vocabulary the others use."),
            ("`lerEncomendas(texto)`, que prova o JSON recebido", "`readJobs(text)`, which proves the JSON received", "dominio", "Texto entra, tipo sai: pura. Quem busca o texto é a borda.", "Text in, type out: pure. The edge is who fetches the text."),
            ("Gravar o rascunho no `localStorage`", "Storing the draft in `localStorage`", "borda", "Disco também é mundo de fora.", "Disk is the outside world too.")],
                    [("Dá para testar sem navegador e sem rede?", "Can it be tested with no browser and no network?"), ("Se só recebe valores e devolve valores, é domínio.", "If it only takes values and returns values, it is domain."), ("São borda: o `fetch` e o `localStorage`. É tela: só os `Filtros`.", "The `fetch` and `localStorage` are edge. Only `Filters` is screen.")],
                    ("Não precisa de pasta com nome bonito. Precisa que a seta dos `import` aponte para dentro.", "You do not need folders with fancy names. You need the `import` arrows to point inwards.")),
        codigo(("O projeto ligou `noUncheckedIndexedAccess`, e `mediana` não compila mais. O aviso tem razão: com lista vazia, ela devolvia `NaN`. Conserte **sem** `!`: lista vazia devolve `undefined`, e a lista recebida não muda de ordem.",
                "The project turned on `noUncheckedIndexedAccess`, and `median` no longer compiles. The warning is right: with an empty list it returned `NaN`. Fix it **without** `!`: an empty list returns `undefined`, and the list received does not change order."), """
export function mediana(alturas: number[]): number {
  alturas.sort();
  const meio = Math.floor(alturas.length / 2);
  return alturas.length % 2 === 1 ? alturas[meio] : (alturas[meio - 1] + alturas[meio]) / 2;
}

console.log(mediana([80, 9, 25]), mediana([10, 20]), mediana([]));
""", """
export function mediana(alturas: readonly number[]): number | undefined {
  const ordenadas = [...alturas].sort((a, b) => a - b);
  const meio = Math.floor(ordenadas.length / 2);
  const alto = ordenadas[meio];
  if (alto === undefined) return undefined;
  if (ordenadas.length % 2 === 1) return alto;
  const baixo = ordenadas[meio - 1] ?? alto;
  return (baixo + alto) / 2;
}

console.log(mediana([80, 9, 25]), mediana([10, 20]), mediana([]));
""".replace("alto", "«alto|upper»").replace("baixo", "«baixo|lower»"), [
            ("teste", "expect(mediana([])).toBeUndefined();", "Lista vazia não tem mediana: devolva `undefined`.", "An empty list has no median: return `undefined`."),
            ("teste", "expect(mediana([80, 9, 25])).toBe(25); expect(mediana([100, 9, 25])).toBe(25);", "De 80, 9 e 25 a mediana é 25. O `sort()` sem função compara como texto, e `'9'` vai para o fim.", "Of 80, 9 and 25 the median is 25. `sort()` with no function compares as text, and `'9'` goes last."),
            ("teste", "expect(mediana([10, 20])).toBe(15); expect(mediana([0, 0])).toBe(0); expect(mediana([7])).toBe(7);", "Com quantidade par, é a média das duas do meio: 10 e 20 dão 15.", "With an even count it is the mean of the middle two: 10 and 20 give 15."),
            ("teste", "const l = [3, 1, 2]; mediana(l); expect(l).toEqual([3, 1, 2]);", "A lista recebida foi reordenada. Copie antes.", "The list received was reordered. Copy it first.")],
               [("Em que caso `alturas[meio]` não existe?", "When does `heights[middle]` not exist?"), ("Guarde o valor numa `const` e teste `=== undefined`: o compilador também estreita `lista[i]` quando `i` é `const`, mas não `lista[meio - 1]`, que é uma conta.", "Store the value in a `const` and test `=== undefined`: the compiler also narrows `list[i]` when `i` is a `const`, but not `list[middle - 1]`, which is a calculation."), ("`const m = ordenadas[meio]; if (m === undefined) return undefined;`, com `[...alturas].sort((a, b) => a - b)`.", "`const m = sorted[middle]; if (m === undefined) return undefined;`, with `[...heights].sort((a, b) => a - b)`.")],
               ("Uma opção do `tsconfig` achou um defeito, a lista vazia, e olhar com calma achou mais dois: a ordem de texto e a lista alheia mexida.", "One `tsconfig` option found one defect, the empty list, and a calm look found two more: text order and someone else's list altered."), pecas=["number | undefined", "[...alturas].sort((a, b) => a - b)", "=== undefined", "??"], opcoes={"noUncheckedIndexedAccess": True}),
        escolha(("`encomendas.ts` importou `useEffect` para “já buscar os dados”. O que a equipe perde primeiro?", "`jobs.ts` imported `useEffect` to “fetch the data while at it”. What does the team lose first?"), [
            op("As regras deixam de rodar e de ser testadas sem montar uma tela", "The rules can no longer run or be tested without mounting a screen", "Isso. E um servidor em Node, que usaria as mesmas regras, passa a carregar o React.", "Yes. And a Node server that could use the same rules now loads React.", ok=True),
            op("O TypeScript para de conferir os tipos do arquivo com hooks", "TypeScript stops checking the types in the file with hooks", "Ele confere igual, com ou sem React.", "It checks the same, with or without React."),
            op("O pacote final fica maior, porque o React entra duas vezes nele", "The final bundle gets bigger, because React goes in twice", "O empacotador junta: o React entra uma vez.", "The bundler merges: React goes in once."),
            op("Os componentes que usam o arquivo desenham o dobro de vezes", "Components using the file render twice as often", "Um `import` não desenha nada.", "An `import` draws nothing.")],
                [("Para onde aponta essa seta de `import`?", "Which way does that `import` arrow point?"), ("Do domínio para a tela. Quem mais usa o domínio?", "From the domain to the screen. Who else uses the domain?"), ("Os testes, e talvez um servidor. Todos agora dependem do React.", "The tests, and perhaps a server. They all now depend on React.")],
                ("Um arquivo de regras que só importa outros arquivos de regras: eis o teste rápido de arquitetura.", "A rules file that imports only other rules files: there is your quick architecture test."), quem="lumen"),
    ], ("As regras no centro, sem importar ninguém. Tela e rede em volta, apontando para dentro.", "Rules at the centre, importing nobody. Screen and network around them, pointing inwards."), quem="lumen"),

    licao(("O que a catedral toda precisa saber", "What the whole cathedral must know"), 12, [
        ideia(("Contexto", "Context"), [
            ("Tema, idioma, pessoa conectada: muita gente lê, em muitos níveis. O **contexto** entrega um valor a toda a árvore de baixo, sem passar de mão em mão.",
             "Theme, language, signed-in person: many read it, at many levels. **Context** delivers a value to the whole tree below, with no hand-to-hand passing."),
            ("O valor padrão é a armadilha de tipo. `createContext({} as Tema)` compila, e quem esquecer o provedor recebe `undefined` disfarçado. Use `createContext<Tema | null>(null)` e um hook que falha com uma frase clara.",
             "The default value is the type trap. `createContext({} as Theme)` compiles, and whoever forgets the provider gets `undefined` in disguise. Use `createContext<Theme | null>(null)` and a hook that fails with a clear sentence.")],
            termo=(("Contexto", "Context"), ("Um valor que um componente oferece a todos os que estão abaixo dele.", "A value a component offers to everything below it."))),
        ideia(("O preço do contexto", "The price of context"), [
            ("Quando o valor muda, **todos** os que o leem são desenhados de novo. Para o tema, que muda uma vez por dia, ótimo. Para o texto de uma busca, que muda a cada letra, não.",
             "When the value changes, **everyone** reading it is drawn again. For the theme, which changes once a day, great. For the text of a search, which changes at each letter, no."),
            ("Antes dele, tente: deixar o estado perto de quem usa, passar por `children` (mundo 6) ou pôr no endereço da página. Um filtro no endereço sobrevive ao F5 e pode ser enviado a outra pessoa.",
             "Before it, try: keeping state near whoever uses it, passing through `children` (world 6) or putting it in the page address. A filter in the address survives a reload and can be sent to someone else.")],
            quem="rosa"),
        ideia(("Quem desenhou de novo, e por quê", "Who drew again, and why"), [
            ("Quando um componente desenha, **todos os filhos** desenham junto, mesmo com as mesmas props. Quase sempre isso custa pouco: calcular é barato, e o React só mexe no que mudou na página. Antes de otimizar, **meça**: a aba Profiler do React DevTools mostra quem desenhou, quanto demorou e por quê.",
             "When a component draws, **all its children** draw too, even with the same props. This is nearly always cheap: computing is cheap, and React only touches what changed on the page. Before optimising, **measure**: the Profiler tab of React DevTools shows who drew, how long it took and why."),
            ("Se doeu, primeiro mude o lugar: desça o estado para quem o usa, ou passe o pedaço caro como `children`. Só depois, `memo(Componente)`, que pula o desenho se as props forem iguais pelo `Object.is`. Ele não serve de nada se você cria uma função, um objeto ou uma lista nova a cada render: é para isso que existem `useCallback` e `useMemo`.",
             "If it hurts, first change the place: move the state down to whoever uses it, or pass the costly part as `children`. Only then, `memo(Component)`, which skips drawing if the props are equal by `Object.is`. It is useless if you create a new function, object or list on every render: that is what `useCallback` and `useMemo` are for."),
            ("O **React Compiler**, estável desde o fim de 2025, põe essas três coisas sozinho na hora de montar. Com ele, você quase não as escreve. Mas ele não conserta estado no lugar errado, e em código sem ele você precisa ler o que elas fazem.",
             "The **React Compiler**, stable since late 2025, adds these three by itself at build time. With it, you hardly write them. But it does not fix state in the wrong place, and in code without it you need to read what they do.")],
            quem="lumen", termo=(("Memorizar", "Memoise"), ("Guardar o resultado e devolvê-lo enquanto as entradas forem as mesmas.", "Keep the result and return it while the inputs are the same.")), **T("""
import { memo, useCallback, useState } from 'react';

const Item = memo(function Item({ nome, aoTocar }: { nome: string; aoTocar: (nome: string) => void }) {
  return <li><button type="button" onClick={() => aoTocar(nome)}>{nome}</button></li>;
});

export function Lista() {
  const [ultimo, setUltimo] = useState('');
  const tocar = useCallback((nome: string) => setUltimo(nome), []); // a mesma função em todo render || the same function on every render
  return <><p>{ultimo}</p><ul><Item nome="«Lua|Moon»" aoTocar={tocar} /><Item nome="«Sol|Sun»" aoTocar={tocar} /></ul></>;
}
""".replace("Lista", "«Lista|List»").replace("ultimo", "«ultimo|last»").replace("setUltimo", "«setUltimo|setLast»").replace("tocar }", "«tocar|touch» }").replace("tocar =", "«tocar|touch» =").replace("{tocar}", "{«tocar|touch»}"), react=True)),
        ideia(("O filtro no endereço", "The filter in the address"), [
            ("`new URLSearchParams(location.search)` lê o que vem depois do `?`, e `history.replaceState` escreve sem recarregar e sem criar histórico: bom para um filtro. Para o botão voltar funcionar, use `pushState` e escute `popstate`; o roteador faz isso por você. São textos que qualquer pessoa pode editar: prove na entrada, como sempre.",
             "`new URLSearchParams(location.search)` reads what comes after the `?`, and `history.replaceState` writes without reloading and without adding history: good for a filter. For the back button to work, use `pushState` and listen for `popstate`; a router does this for you. They are texts anyone can edit: prove them on entry, as always."),
            ("Com mais de uma tela, use um **roteador**: React Router ou TanStack Router ligam cada endereço a um componente e já trazem um hook para os parâmetros. O princípio é este.",
             "With more than one screen, use a **router**: React Router or TanStack Router link each address to a component and ship a hook for the parameters. The principle is this one.")],
            quem="rosa"),
    ], [
        classificar(("Onde guardar cada estado?", "Where should each piece of state live?"),
                    [("local", "No próprio componente", "In the component itself"), ("contexto", "Em contexto", "In context"), ("url", "No endereço da página", "In the page address")], [
            ("Se um menu está aberto", "Whether a menu is open", "local", "Só ele se importa.", "Only it cares."),
            ("O idioma escolhido, lido por 40 componentes", "The chosen language, read by 40 components", "contexto", "Muda pouco e é lido em toda parte.", "It changes rarely and is read everywhere."),
            ("O filtro “só em obra”, que alguém quer mandar por mensagem", "The “in progress only” filter, which someone wants to send in a message", "url", "`?situacao=emObra` leva a outra pessoa à mesma tela.", "`?stage=inProgress` takes the other person to the same screen."),
            ("O que está digitado num campo antes de enviar", "What is typed in a field before submitting", "local", "Rascunho mora no formulário.", "A draft lives in the form."),
            ("Quem está conectado, para mostrar o nome e liberar botões", "Who is signed in, to show the name and enable buttons", "contexto", "Lido no topo, no menu e nas ações.", "Read in the header, the menu and the actions."),
            ("A página atual de uma lista com 30 páginas", "The current page of a 30-page list", "url", "Com `pushState`, ou com um roteador, o botão voltar do navegador passa a funcionar.", "With `pushState`, or a router, the browser's back button starts working.")],
                    [("Quantos lugares leem? Com que frequência muda?", "How many places read it? How often does it change?"), ("Se recarregar a página devia manter, pense no endereço.", "If reloading the page should keep it, think of the address."), ("Contexto: idioma e pessoa. Endereço: filtro e página.", "Context: language and person. Address: filter and page.")],
                    ("Dados do servidor são um quinto caso: um cache, como o do TanStack Query, não um contexto feito à mão.", "Server data is a fifth case: a cache, like TanStack Query's, not a handmade context.")),
        codigo(("Escreva o contexto de tema sem mentira: `ProvedorTema` guarda `'claro'` ou `'escuro'`, `useTema()` devolve `{ tema, alternar }` e, **fora** do provedor, lança um erro que cite `ProvedorTema`. Tire o `as`.",
                "Write the theme context without lying: `ThemeProvider` holds `'light'` or `'dark'`, `useTheme()` returns `{ theme, toggle }` and, **outside** the provider, throws an error that mentions `ThemeProvider`. Remove the `as`."), """
import { createContext, useContext, useState, type ReactNode } from 'react';

type Tema = 'claro' | 'escuro';
type Valor = { tema: Tema; alternar: () => void };

const TemaContexto = createContext({} as Valor);

export function ProvedorTema({ children }: { children: ReactNode }) {
  return children;
}

export function useTema() {
  return useContext(TemaContexto);
}

export function Botao() {
  const { tema, alternar } = useTema();
  return <button type="button" onClick={alternar}>«Tema|Theme»: {tema}</button>;
}

export const Mostra = () => <ProvedorTema><Botao /></ProvedorTema>;
""".replace("ProvedorTema", "«ProvedorTema|ThemeProvider»").replace("TemaContexto", "«TemaContexto|ThemeContext»").replace("Botao", "«Botao|Button»"), """
import { createContext, useContext, useState, type ReactNode } from 'react';

type Tema = 'claro' | 'escuro';
type Valor = { tema: Tema; alternar: () => void };

const TemaContexto = createContext<Valor | null>(null);

export function ProvedorTema({ children }: { children: ReactNode }) {
  const [tema, setTema] = useState<Tema>('claro');
  const alternar = () => setTema((t) => (t === 'claro' ? 'escuro' : 'claro'));
  return <TemaContexto value={{ tema, alternar }}>{children}</TemaContexto>;
}

export function useTema(): Valor {
  const valor = useContext(TemaContexto);
  if (valor === null) throw new Error('«useTema precisa estar dentro de ProvedorTema|useTheme must be used inside ThemeProvider»');
  return valor;
}

export function Botao() {
  const { tema, alternar } = useTema();
  return <button type="button" onClick={alternar}>«Tema|Theme»: {tema}</button>;
}

export const Mostra = () => <ProvedorTema><Botao /></ProvedorTema>;
""".replace("«useTema precisa", "@1").replace("ProvedorTema|useTheme must be used inside ThemeProvider»", "@2").replace("ProvedorTema", "«ProvedorTema|ThemeProvider»").replace("@1", "«useTema precisa").replace("@2", "ProvedorTema|useTheme must be used inside ThemeProvider»").replace("TemaContexto", "«TemaContexto|ThemeContext»").replace("Botao", "«Botao|Button»"), [
            ("tipo", "type _a = Vale<Igual<ReturnType<typeof useTema>, { tema: 'claro' | 'escuro'; alternar: () => void }>>;", "`useTema` precisa devolver o valor sem `null`: quem chama não deve testar de novo.", "`useTheme` must return the value without `null`: the caller should not test again."),
            ("teste", "render(<Mostra />); const b = screen.getByRole('button'); expect(b).toHaveTextContent('claro'); await user.click(b); expect(b).toHaveTextContent('escuro'); await user.click(b); expect(b).toHaveTextContent('claro');", "Começa em `claro`, e cada clique alterna.", "It starts in `light`, and each click toggles."),
            ("teste", "render(<PROV><BOT /><BOT /></PROV>); const [a, b] = screen.getAllByRole('button'); await user.click(a); expect(b).toHaveTextContent('escuro');".replace("PROV", "«ProvedorTema|ThemeProvider»").replace("BOT", "«Botao|Button»"), "Dois botões no mesmo provedor precisam mudar juntos.", "Two buttons in the same provider must change together."),
            ("teste", "let m = ''; try { renderHook(() => useTema()); } catch (e) { m = String(e); } expect(m).toMatch(/«ProvedorTema|ThemeProvider»/);", "Fora do provedor, lance um erro que diga o que falta: cite `ProvedorTema`.", "Outside the provider, throw an error saying what is missing: mention `ThemeProvider`.")],
               [("Qual é o valor honesto quando não há provedor?", "What is the honest value when there is no provider?"), ("`createContext<Valor | null>(null)`, e o teste de `null` num lugar só: dentro de `useTema`.", "`createContext<Value | null>(null)`, and the `null` test in a single place: inside `useTheme`."), ("`const v = useContext(TemaContexto); if (v === null) throw new Error('... ProvedorTema'); return v;`", "`const v = useContext(ThemeContext); if (v === null) throw new Error('... ThemeProvider'); return v;`")],
               ("Quem esquecer o provedor lê uma frase com a solução, no lugar de “undefined is not a function”. Um detalhe: `value={{ tema, alternar }}` é um objeto novo sempre que o **provedor** desenha, e avisa todo mundo. Aqui ele só desenha quando o tema muda; se tivesse outro estado, valeria um `useMemo`.", "Whoever forgets the provider reads a sentence with the solution, instead of “undefined is not a function”. One detail: `value={{ theme, toggle }}` is a new object whenever the **provider** draws, and tells everyone. Here it only draws when the theme changes; with another state in it, a `useMemo` would pay off."), pecas=["createContext<Valor | null>(null)", "value={{ tema, alternar }}", "=== null", "throw new Error("], react=True),
        codigo(("Cada letra digitada no recado desenha a lista inteira de novo, e com 500 peças o campo engasga. Faça digitar não desenhar **nenhuma** linha, e tocar numa peça desenhar só as linhas que mudaram. O que a tela faz continua igual.",
                "Each letter typed in the note draws the whole list again, and with 500 pieces the field stutters. Make typing draw **no** row at all, and touching a piece draw only the rows that changed. What the screen does stays the same."), """
import { useState } from 'react';

export type Peca = { id: string; nome: string };

function Linha({ peca, acesa, aoTocar }: { peca: Peca; acesa: boolean; aoTocar: (id: string) => void }) {
  return <li><button type="button" aria-pressed={acesa} onClick={() => aoTocar(peca.id)}>{peca.nome}</button></li>;
}

export function Painel({ pecas }: { pecas: readonly Peca[] }) {
  const [recado, setRecado] = useState('');
  const [acesa, setAcesa] = useState<string | null>(null);
  return (
    <section>
      <label>«Recado|Note» <input value={recado} onChange={(e) => setRecado(e.target.value)} /></label>
      <ul>
        {pecas.map((p) => <Linha key={p.id} peca={p} acesa={p.id === acesa} aoTocar={(id) => setAcesa(id)} />)}
      </ul>
    </section>
  );
}

const PECAS = [{ id: 'a', nome: '«Lua|Moon»' }, { id: 'b', nome: '«Sol|Sun»' }, { id: 'c', nome: '«Mar|Sea»' }];
export const Mostra = () => <Painel pecas={PECAS} />;
""".replace("PECAS", "«PECAS|PIECES»"), """
import { memo, useState } from 'react';

export type Peca = { id: string; nome: string };

const Linha = memo(function Linha({ peca, acesa, aoTocar }: { peca: Peca; acesa: boolean; aoTocar: (id: string) => void }) {
  return <li><button type="button" aria-pressed={acesa} onClick={() => aoTocar(peca.id)}>{peca.nome}</button></li>;
});

function Recado() {
  const [recado, setRecado] = useState('');
  return <label>«Recado|Note» <input value={recado} onChange={(e) => setRecado(e.target.value)} /></label>;
}

export function Painel({ pecas }: { pecas: readonly Peca[] }) {
  const [acesa, setAcesa] = useState<string | null>(null);
  return (
    <section>
      <Recado />
      <ul>
        {pecas.map((p) => <Linha key={p.id} peca={p} acesa={p.id === acesa} aoTocar={setAcesa} />)}
      </ul>
    </section>
  );
}

const PECAS = [{ id: 'a', nome: '«Lua|Moon»' }, { id: 'b', nome: '«Sol|Sun»' }, { id: 'c', nome: '«Mar|Sea»' }];
export const Mostra = () => <Painel pecas={PECAS} />;
""".replace("PECAS", "«PECAS|PIECES»"), [
            ("teste", "const l = [{ id: 'a', nome: 'x' }, { id: 'b', nome: 'y' }]; render(<Painel pecas={l} />); const c = screen.getByLabelText('«Recado|Note»'); await user.type(c, 'oi'); expect(c).toHaveValue('oi'); const [a, b] = screen.getAllByRole('button'); await user.click(a); expect(a).toHaveAttribute('aria-pressed', 'true'); await user.click(b); expect(a).toHaveAttribute('aria-pressed', 'false'); expect(b).toHaveAttribute('aria-pressed', 'true');", "O comportamento não pode mudar: o campo recebe o texto, e só a última peça tocada fica acesa.", "The behaviour must not change: the field takes the text, and only the last piece touched is lit."),
            ("teste", "let n = 0; const l = ['a', 'b', 'c', 'd'].map(id => ({ id, get nome() { n++; return id; } })); render(<Painel pecas={l} />); n = 0; await user.type(screen.getByLabelText('«Recado|Note»'), 'ola'); expect(n).toBe(0);", "Digitei três letras, e as linhas foram desenhadas de novo. Leve o estado do recado para um componente só dele, ou use `memo` com uma função estável.", "I typed three letters, and the rows were drawn again. Move the note's state to a component of its own, or use `memo` with a stable function."),
            ("teste", "const v: string[] = []; const l = ['a', 'b', 'c', 'd'].map(id => ({ id, get nome() { v.push(id); return id; } })); render(<Painel pecas={l} />); await user.click(screen.getAllByRole('button')[0]); v.length = 0; await user.click(screen.getAllByRole('button')[1]); expect([...new Set(v)].sort()).toEqual(['a', 'b']);", "Toquei em `b`, e linhas que não mudaram foram desenhadas. `memo(Linha)` só pula se `aoTocar` for a **mesma** função: passe `setAcesa` direto.", "I touched `b`, and rows that did not change were drawn. `memo(Row)` only skips if `onTouch` is the **same** function: pass `setLit` directly.")],
               [("São duas causas: um estado que mora alto demais, e uma função nova a cada render.", "There are two causes: a state that lives too high up, and a new function on every render."), ("O recado não interessa à lista. Faça um componente com o campo **e** o estado dele.", "The note is no business of the list. Make a component with the field **and** its state."), ("`const Linha = memo(function Linha(...) { ... })`, e `aoTocar={setAcesa}`: a função que o `useState` devolve é sempre a mesma.", "`const Row = memo(function Row(...) { ... })`, and `onTouch={setLit}`: the function `useState` returns is always the same.")],
               ("Descer o estado resolveu a digitação sem memorizar nada. O `memo` ficou só onde faz diferença: uma lista longa em que uma linha muda.", "Moving the state down solved typing without memoising anything. `memo` stayed only where it matters: a long list where one row changes."), pecas=["memo(function Linha(", "function Recado() {", "aoTocar={setAcesa}"], react=True, quem="lumen"),
        codigo(("Leve o filtro para o endereço. `lerFiltro('?busca=lua&situacao=aberta')` devolve o filtro; situação que não existe vira `'todas'`, e o que faltar tem o valor padrão. `escreverFiltro(filtro)` faz a volta, **sem** o que está no padrão: filtro vazio dá `''`.",
                "Take the filter to the address. `readFilter('?query=moon&stage=open')` returns the filter; a stage that does not exist becomes `'all'`, and whatever is missing gets the default. `writeFilter(filter)` goes the other way, **without** whatever is at its default: an empty filter gives `''`."), """
export const SITUACOES = ['aberta', 'emObra', 'entregue'] as const;
export type Filtro = { busca: string; situacao: (typeof SITUACOES)[number] | 'todas' };

export function lerFiltro(endereco: string): Filtro {
  const [busca, situacao] = endereco.split('&');
  return { busca, situacao } as Filtro;
}

export function escreverFiltro(filtro: Filtro): string {
  return `?busca=${filtro.busca}&situacao=${filtro.situacao}`;
}

console.log(lerFiltro('?busca=lua&situacao=aberta'), escreverFiltro({ busca: 'a&b', situacao: 'todas' }));
""".replace("SITUACOES", "«SITUACOES|STAGES»").replace("lerFiltro", "«lerFiltro|readFilter»").replace("escreverFiltro", "«escreverFiltro|writeFilter»").replace("?busca=lua&situacao=aberta", "«?busca=lua&situacao=aberta|?query=moon&stage=open»").replace("?busca=$", "«?busca|?query»=$").replace("&situacao=$", "&«situacao|stage»=$"), """
export const SITUACOES = ['aberta', 'emObra', 'entregue'] as const;
export type Filtro = { busca: string; situacao: (typeof SITUACOES)[number] | 'todas' };

export function lerFiltro(endereco: string): Filtro {
  const p = new URLSearchParams(endereco);
  const situacao = SITUACOES.find((s) => s === p.get('situacao')) ?? 'todas';
  return { busca: p.get('busca') ?? '', situacao };
}

export function escreverFiltro(filtro: Filtro): string {
  const p = new URLSearchParams();
  if (filtro.busca !== '') p.set('busca', filtro.busca);
  if (filtro.situacao !== 'todas') p.set('situacao', filtro.situacao);
  return p.size > 0 ? `?${p}` : '';
}

console.log(lerFiltro('?busca=lua&situacao=aberta'), escreverFiltro({ busca: 'a&b', situacao: 'todas' }));
""".replace("SITUACOES", "«SITUACOES|STAGES»").replace("lerFiltro", "«lerFiltro|readFilter»").replace("escreverFiltro", "«escreverFiltro|writeFilter»").replace("?busca=lua&situacao=aberta", "«?busca=lua&situacao=aberta|?query=moon&stage=open»").replace("p.get('situacao')", "p.get('«situacao|stage»')").replace("p.get('busca')", "p.get('«busca|query»')").replace("p.set('situacao'", "p.set('«situacao|stage»'").replace("p.set('busca'", "p.set('«busca|query»'"), [
            ("teste", "expect(LER('«?busca=lua&situacao=aberta|?query=moon&stage=open»')).toEqual({ busca: '«lua|moon»', situacao: 'aberta' }); expect(LER('')).toEqual({ busca: '', situacao: 'todas' });".replace("LER", "«lerFiltro|readFilter»"), "Leia os dois parâmetros pelo nome, e use o padrão no que faltar. `new URLSearchParams(texto)` cuida do `?`.", "Read both parameters by name, and use the default for whatever is missing. `new URLSearchParams(text)` handles the `?`."),
            ("teste", "for (const s of ['abacate', 'ABERTA', '', 'toString']) expect(LER('?«situacao|stage»=' + s).situacao).toBe('todas');".replace("LER", "«lerFiltro|readFilter»").replace("abacate", "«abacate|avocado»"), "Alguém digitou `abacate` na situação. Procure o texto em `SITUACOES`, e o que não estiver lá vira `'todas'`.", "Someone typed `avocado` as the stage. Look the text up in `STAGES`, and whatever is not there becomes `'all'`."),
            ("teste", "expect(ESC({ busca: '', situacao: 'todas' })).toBe(''); expect(ESC({ busca: '', situacao: 'emObra' })).toBe('«?situacao=emObra|?stage=inProgress»');".replace("ESC", "«escreverFiltro|writeFilter»"), "O que está no padrão fica fora do endereço, e sem nada não sobra nem o `?`.", "Whatever is at its default stays out of the address, and with nothing left not even the `?` remains."),
            ("teste", "for (const b of ['a&b=c', 'ação & réplica', '100%', '+1', ' x ']) expect(LER(ESC({ busca: b, situacao: 'entregue' }))).toEqual({ busca: b, situacao: 'entregue' });".replace("LER", "«lerFiltro|readFilter»").replace("ESC", "«escreverFiltro|writeFilter»"), "Escrever e ler de volta precisa dar o mesmo filtro, até com `&`, `%`, `+` e acento. Deixe o `URLSearchParams` codificar.", "Writing and reading back must give the same filter, even with `&`, `%`, `+` and accents. Let `URLSearchParams` do the encoding.")],
               [("O navegador já tem quem lê e escreve essa parte do endereço.", "The browser already has something that reads and writes this part of the address."), ("`p.get('situacao')` devolve `string | null`. Prove com `SITUACOES.find(s => s === ...) ?? 'todas'`.", "`p.get('stage')` returns `string | null`. Prove it with `STAGES.find(s => s === ...) ?? 'all'`."), ("Na escrita: `if (filtro.busca !== '') p.set('busca', filtro.busca)`, e no fim `` p.size > 0 ? `?${p}` : '' ``.", "When writing: `if (filter.query !== '') p.set('query', filter.query)`, and at the end `` p.size > 0 ? `?${p}` : '' ``.")],
               ("Na tela: `useState(() => lerFiltro(location.search))` e, a cada mudança, `history.replaceState(null, '', escreverFiltro(novo) || location.pathname)`. Agora dá para mandar o link do que você está vendo.", "On screen: `useState(() => readFilter(location.search))` and, on each change, `history.replaceState(null, '', writeFilter(next) || location.pathname)`. Now you can send the link to what you are seeing."), pecas=["new URLSearchParams(", "?? 'todas'", "p.set(", "p.size > 0"], quem="rosa"),
        escolha(("Um `AppContext` guarda tema, pessoa, carrinho e o texto da busca. Digitar ficou lento. Qual mudança ataca a causa?", "An `AppContext` holds theme, person, basket and the search text. Typing became slow. Which change tackles the cause?"), [
            op("Tirar a busca do contexto e deixá-la na tela que a usa", "Take the search out of the context and keep it on the screen that uses it", "Isso. Cada letra criava um valor novo, e todo leitor do contexto era desenhado de novo.", "Yes. Each letter made a new value, and every reader of the context was drawn again.", ok=True),
            op("Envolver todos os componentes que leem o contexto em `memo`", "Wrap every component that reads the context in `memo`", "`memo` compara props. Quem lê o contexto desenha do mesmo jeito.", "`memo` compares props. Whoever reads the context draws anyway."),
            op("Trocar os quatro `useState` por um `useReducer` no provedor", "Swap the four `useState`s for a `useReducer` in the provider", "O valor continua sendo novo a cada letra.", "The value is still new at each letter."),
            op("Aumentar o intervalo entre as letras com um atraso no campo", "Lengthen the gap between letters with a delay on the field", "Disfarça, e quem digita sente o campo atrasado.", "It masks it, and whoever types feels the field lag.")],
                [("O que muda a cada letra digitada?", "What changes at each letter typed?"), ("O valor inteiro do contexto. Quem o lê?", "The context's whole value. Who reads it?"), ("Todos. Tire de lá o que muda rápido.", "Everyone. Take out what changes fast.")],
                ("Contexto não é um armário para guardar tudo. É um aviso para o prédio inteiro.", "Context is not a cupboard for everything. It is an announcement to the whole building."), quem="rosa"),
    ], ("Contexto é para o que muda pouco e muitos leem. Comece com `null` e um hook que explica o erro.", "Context is for what changes rarely and many read. Start with `null` and a hook that explains the error.")),

    licao(("Onde testar", "Where to test"), 12, [
        ideia(("Muito barato embaixo, pouco caro em cima", "Many cheap below, few costly above"), [
            ("**Tipos** pegam nomes e formas erradas, de graça. **Testes de regra** cobrem os casos do domínio, em milissegundos. **Testes de componente** provam que a tela liga tudo. **Ponta a ponta**, no navegador com o site montado, provam os dois ou três caminhos que não podem quebrar.",
             "**Types** catch wrong names and shapes, for free. **Rule tests** cover the domain's cases, in milliseconds. **Component tests** prove the screen connects it all. **End-to-end** tests, in the browser against the built site, prove the two or three paths that must not break."),
            ("Um estudo de 2026 com 633 defeitos de 16 projetos TypeScript achou mais problemas de configuração (28%) e de uso errado de API (14%) do que de tipos (12%). Por isso o build de verdade também precisa de teste.",
             "A 2026 study of 633 bugs in 16 TypeScript projects found more trouble with configuration (28%) and misused APIs (14%) than with types (12%). That is why the real build needs testing too.")],
            termo=(("Ponta a ponta (e2e)", "End to end (e2e)"), ("Um teste que usa o site montado, num navegador, como uma pessoa.", "A test that uses the built site, in a browser, like a person."))),
        ideia(("O que faz um teste falhar às vezes", "What makes a test fail sometimes"), [
            ("Relógio, fuso, sorteio, rede e ordem. Um teste que depende deles passa hoje e falha na virada do mês. A saída é **receber de fora**: `estaAtrasada(prazo, hoje)`, `Catalogo({ buscar })`. No teste, você escolhe o dia.",
             "Clock, time zone, randomness, network and order. A test depending on them passes today and fails at month's end. The way out is to **take them from outside**: `isLate(deadline, today)`, `Catalogue({ load })`. In the test, you pick the day.")],
            quem="lumen"),
    ], [
        classificar(("Qual é o lugar mais barato para pegar cada defeito?", "What is the cheapest place to catch each defect?"),
                    [("tipo", "Nos tipos", "In the types"), ("regra", "Teste de regra", "Rule test"), ("tela", "Teste de componente", "Component test"), ("e2e", "Ponta a ponta", "End to end")], [
            ("`situacao: 'entregeu'`, com a letra trocada", "`stage: 'delivred'`, misspelt", "tipo", "Uma união de literais nem deixa compilar.", "A union of literals will not even compile."),
            ("O desconto vale para 11 peças, e devia valer para 10", "The discount applies at 11 pieces, and should at 10", "regra", "Os dois são números: só um teste nos limites vê.", "Both are numbers: only a test at the limits sees it."),
            ("O erro do campo não é lido pelo leitor de tela", "The field's error is not read by the screen reader", "tela", "`toHaveAccessibleDescription` confere a ligação.", "`toHaveAccessibleDescription` checks the link."),
            ("O site publicado abre em branco por causa do caminho base", "The published site opens blank because of the base path", "e2e", "Só aparece com o site montado e servido.", "It only shows with the site built and served."),
            ("Um caso novo da união que uma tela esqueceu", "A new union case one screen forgot", "tipo", "O alarme de `never`.", "The `never` alarm."),
            ("Depois de enviar, o formulário não limpa os campos", "After submitting, the form does not clear its fields", "tela", "É o comportamento da tela, com cliques e texto.", "It is the screen's behaviour, with clicks and text.")],
                    [("Desça até o andar mais baixo que ainda enxerga o problema.", "Go down to the lowest floor that can still see the problem."), ("Os tipos veem nomes e casos; não veem contas.", "Types see names and cases; they do not see calculations."), ("Só o caminho base precisa do site montado.", "Only the base path needs the built site.")],
                    ("Dá para pegar todos no navegador. Demora minutos, e a mensagem não diz onde está o erro.", "You could catch them all in the browser. It takes minutes, and the message does not say where the error is.")),
        codigo(("`estaAtrasada` usa o relógio por dentro e erra o dia: `new Date('2026-05-10')` é meia-noite em **UTC**, quando em São Paulo ainda são 21h do dia 9. Refaça: receba `hoje` como `'2026-05-10'`. A encomenda está atrasada se o prazo já **passou** e ela não foi entregue. Escreva também `diaLocal(data)`, que dá o dia de um `Date` no fuso da pessoa.",
                "`isLate` uses the clock inside and gets the day wrong: `new Date('2026-05-10')` is midnight in **UTC**, when in São Paulo it is still 9 pm on the 9th. Redo it: take `today` as `'2026-05-10'`. A job is late if its deadline has already **passed** and it was not delivered. Also write `localDay(date)`, which gives a `Date`'s day in the person's time zone."), """
type Encomenda = { prazo: string; situacao: 'aberta' | 'emObra' | 'entregue' };

export function estaAtrasada(encomenda: Encomenda): boolean {
  return new Date(encomenda.prazo) < new Date();
}

export function diaLocal(data: Date): string {
  return data.toISOString().slice(0, 10);
}
""".replace("diaLocal", "«diaLocal|localDay»").replace("data", "«data|date»"), """
type Encomenda = { prazo: string; situacao: 'aberta' | 'emObra' | 'entregue' };

export function estaAtrasada(encomenda: Encomenda, hoje: string): boolean {
  return encomenda.situacao !== 'entregue' && encomenda.prazo < hoje;
}

export function diaLocal(data: Date): string {
  const dois = (n: number) => String(n).padStart(2, '0');
  return `${data.getFullYear()}-${dois(data.getMonth() + 1)}-${dois(data.getDate())}`;
}
""".replace("diaLocal", "«diaLocal|localDay»").replace("dois", "«dois|two»").replace("data", "«data|date»"), [
            ("tipo", "type _a = Vale<Igual<Parameters<typeof estaAtrasada>[1], string>>;", "Receba `hoje: string` como segundo parâmetro, em vez de ler o relógio.", "Take `today: string` as the second parameter instead of reading the clock."),
            ("teste", "expect(estaAtrasada({ prazo: '2026-05-10', situacao: 'aberta' }, '2026-05-11')).toBe(true); expect(estaAtrasada({ prazo: '2026-05-10', situacao: 'aberta' }, '2026-05-10')).toBe(false); expect(estaAtrasada({ prazo: '2026-12-31', situacao: 'emObra' }, '2027-01-01')).toBe(true);", "No dia do prazo ainda está em dia; no seguinte, atrasou. Datas `aaaa-mm-dd` se comparam como texto.", "On the deadline day it is still on time; the next day, late. `yyyy-mm-dd` dates compare as text."),
            ("teste", "expect(estaAtrasada({ prazo: '2026-05-10', situacao: 'entregue' }, '2026-06-01')).toBe(false);", "Encomenda entregue não está atrasada.", "A delivered job is not late."),
            ("teste", "expect(«diaLocal|localDay»(new Date(2026, 4, 9, 23, 30))).toBe('2026-05-09'); expect(«diaLocal|localDay»(new Date(2026, 0, 1, 0, 5))).toBe('2026-01-01');", "Às 23h30 do dia 9 ainda é dia 9, e aos 5 minutos do dia 1º já é dia 1º: use `getFullYear`, `getMonth` (que começa em 0) e `getDate`.", "At 11:30 pm on the 9th it is still the 9th, and five minutes into the 1st it is already the 1st: use `getFullYear`, `getMonth` (which starts at 0) and `getDate`."),
            ("!texto", r"toISOString", "`toISOString` dá o dia em UTC, não o da pessoa.", "`toISOString` gives the day in UTC, not the person's.")],
               [("O prazo é um **dia**, não um instante. Precisa de `Date` para comparar dias?", "The deadline is a **day**, not an instant. Do you need `Date` to compare days?"), ("No formato `aaaa-mm-dd`, `'2026-05-10' < '2026-05-11'` já dá a ordem certa.", "In `yyyy-mm-dd`, `'2026-05-10' < '2026-05-11'` already gives the right order."), ("`encomenda.situacao !== 'entregue' && encomenda.prazo < hoje`; e no dia local, `String(n).padStart(2, '0')`.", "`job.stage !== 'delivered' && job.deadline < today`; and in the local day, `String(n).padStart(2, '0')`.")],
               ("O teste agora vale em qualquer dia e em qualquer fuso. `new Date()` aparece uma vez só, na borda.", "The test now holds on any day and in any time zone. `new Date()` appears only once, at the edge."), pecas=["hoje: string", "encomenda.prazo < hoje", ".padStart(2, '0')", ".getMonth() + 1"]),
        escolha(("Um teste de componente falha uma vez a cada vinte, só no servidor de integração. Alguém pôs `retry: 3` e a cor voltou a ser verde. O que você faz?", "A component test fails once in twenty, only on the integration server. Someone added `retry: 3` and it went green again. What do you do?"), [
            op("Achar o que varia, tempo, ordem ou rede, e passar a controlá-lo no teste", "Find what varies, time, order or network, and control it in the test", "Isso. Às vezes o que varia é uma corrida de verdade, e as pessoas a encontram antes de você.", "Yes. Sometimes what varies is a real race, and people run into it before you do.", ok=True),
            op("Deixar: passar em três tentativas prova que o código funciona", "Leave it: passing within three tries proves the code works", "Prova que às vezes funciona. Já sabíamos.", "It proves it sometimes works. We knew that."),
            op("Aumentar todos os tempos de espera até o teste parar de falhar", "Raise every timeout until the test stops failing", "Pode ser parte do conserto, se a máquina é lenta. Sem saber a causa, é outro disfarce.", "It may be part of the fix, if the machine is slow. Without knowing the cause, it is another disguise."),
            op("Apagar o teste, porque um teste instável é pior do que nenhum", "Delete the test, because a flaky test is worse than none", "Instável é ruim, mas ele está apontando para algum lugar. Olhe antes.", "Flaky is bad, but it is pointing somewhere. Look first.")],
                [("O que é diferente entre a sua máquina e o servidor?", "What differs between your machine and the server?"), ("Velocidade, fuso, ordem dos testes, rede.", "Speed, time zone, test order, network."), ("Controle essas coisas: relógio recebido, fonte falsa, `findBy` no lugar de esperar um tempo fixo.", "Control those things: an injected clock, a fake source, `findBy` instead of a fixed wait.")],
                ("Repetir ajuda a não parar a equipe hoje. O conserto é outro trabalho, e precisa de dono.", "Retrying helps the team keep moving today. The fix is separate work, and needs an owner."), quem="lumen"),
    ], ("Pegue cada defeito no andar mais barato, e receba de fora o que varia: relógio, rede, sorte.", "Catch each defect on the cheapest floor, and take from outside whatever varies: clock, network, chance."), quem="lumen"),

    licao(("Da bancada para a rua", "From the bench to the street"), 12, [
        ideia(("Quem confere o quê", "Who checks what"), [
            ("O **Vite** monta o site e é muito rápido porque **não confere tipos**: só os apaga. Um projeto com erro de tipo sobe assim mesmo. Quem confere é o `tsc`, e ele precisa estar na esteira. Cuidado: no molde do Vite o `tsconfig.json` da raiz só aponta para outros dois, e lá `tsc --noEmit` passa **sem olhar nada**. O comando certo é `tsc -b`.",
             "**Vite** builds the site and is very fast because it **does not check types**: it only strips them. A project with a type error ships all the same. The checker is `tsc`, and it needs to be in the pipeline. Beware: in the Vite template the root `tsconfig.json` only points to two others, and there `tsc --noEmit` passes **without looking at anything**. The right command is `tsc -b`."),
            ("Desde julho de 2026 há o TypeScript 7, com o compilador reescrito em Go, várias vezes mais rápido. As regras de tipo são as mesmas. O que mudou foi configuração antiga: `target: es5`, `baseUrl` e `moduleResolution: node` saíram. Um porém: ferramentas que usam o compilador por dentro, como o `typescript-eslint`, ainda pedem o TypeScript 6. Enquanto isso, o projeto fica no 6, ou instala os dois.",
             "Since July 2026 there is TypeScript 7, with the compiler rewritten in Go, several times faster. The type rules are the same. What changed is old configuration: `target: es5`, `baseUrl` and `moduleResolution: node` are gone. One catch: tools that use the compiler from the inside, such as `typescript-eslint`, still need TypeScript 6. For now, a project stays on 6, or installs both.")],
            termo=(("Esteira (CI)", "Pipeline (CI)"), ("As conferências que rodam sozinhas a cada envio de código.", "The checks that run by themselves on every code push."))),
        ideia(("Só o que a tela usa", "Only what the screen uses"), [
            ("Um pacote de 2 MB faz quem tem celular simples esperar por telas que talvez nem abra. `lazy(() => import('./Mapa'))` separa aquele componente num arquivo que só é baixado quando ele for desenhado. Enquanto não chega, o `<Suspense fallback={...}>` mais próximo mostra a espera. E se não chegar, isso é um erro de render: quem segura é a barreira.",
             "A 2 MB bundle makes people on basic phones wait for screens they may never open. `lazy(() => import('./Map'))` splits that component into a file downloaded only when it is drawn. Until it arrives, the nearest `<Suspense fallback={...}>` shows the wait. And if it does not arrive, that is a render error: the boundary catches it."),
            ("O `Suspense` também espera dados: `use(promessa)` suspende o componente até ela terminar. A promessa precisa vir de fora, guardada por um cache ou pelo framework: criada dentro do render, ela seria nova a cada vez. Para trocar de tela sem piscar a espera, embrulhe a troca em `startTransition`.",
             "`Suspense` waits for data too: `use(promise)` suspends the component until it settles. The promise must come from outside, kept by a cache or the framework: created while rendering, it would be new each time. To switch screens without flashing the wait, wrap the switch in `startTransition`."),
            ("Este curso é todo **no navegador**. Em frameworks como o Next.js há também os Server Components, que rodam só no servidor e nem entram no pacote. Os tipos, as props e a união de estados que você aprendeu valem lá do mesmo jeito.",
             "This course is all **in the browser**. Frameworks such as Next.js also have Server Components, which run only on the server and never enter the bundle. The types, props and state unions you learned work there just the same.")],
            quem="rosa", termo=(("Divisão de código", "Code splitting"), ("Partir o pacote em arquivos baixados só quando são necessários.", "Splitting the bundle into files downloaded only when needed.")), **T("""
import { lazy, Suspense } from 'react';

// fora do componente: uma vez só || outside the component: only once
const Relatorio = lazy(async () => ({ default: () => <p>«Relatório|Report»</p> }));

export const Pagina = () => (
  <Suspense fallback={<p role="status">«Abrindo...|Opening...»</p>}>
    <Relatorio />
  </Suspense>
);
""".replace("Relatorio", "«Relatorio|Report»").replace("Pagina", "«Pagina|Page»"), react=True)),
        ideia(("Nada é segredo no navegador", "Nothing is secret in the browser"), [
            ("Tudo o que vai no pacote pode ser lido por qualquer pessoa. No Vite, `VITE_ALGO` é **copiado** para dentro do JavaScript. Endereço de API, tudo bem; chave secreta, nunca: ela mora num servidor.",
             "Everything in the bundle can be read by anyone. In Vite, `VITE_SOMETHING` is **copied** into the JavaScript. An API address, fine; a secret key, never: it lives on a server."),
            ("E uma variável de ambiente é texto que veio de fora. Prove na entrada, uma vez, e falhe cedo com uma frase boa.",
             "And an environment variable is text from outside. Prove it on entry, once, and fail early with a good sentence.")],
            quem="lumen"),
    ], [
        ordenar(("Monte a esteira de um pedido de mudança. O mais rápido e mais básico vem primeiro.", "Build the pipeline for a change request. The fastest and most basic comes first."), [
            ("Instalar com `npm ci`, a partir do arquivo de trava", "Install with `npm ci`, from the lock file", "Todos usam exatamente as mesmas versões.", "Everyone uses exactly the same versions."),
            ("`tsc -b` e o ESLint", "`tsc -b` and ESLint", "Segundos, e pega o que nem faz sentido testar.", "Seconds, and it catches what is not even worth testing."),
            ("Testes de regra e de componente com o Vitest", "Rule and component tests with Vitest", "Provam o comportamento, ainda sem montar o site.", "They prove behaviour, still without building the site."),
            ("Montar o site com `vite build`", "Build the site with `vite build`", "Só vale montar o que passou.", "Only worth building what passed."),
            ("Dois caminhos de ponta a ponta sobre o site montado", "Two end-to-end paths on the built site", "O mais lento e o mais parecido com a vida real.", "The slowest and the closest to real life.")],
                [("Que passo depende de qual?", "Which step depends on which?"), ("Ponta a ponta precisa do site montado; tudo precisa da instalação.", "End to end needs the built site; everything needs the install."), ("Instalar, tipos, testes, montar, ponta a ponta.", "Install, types, tests, build, end to end.")],
                ("O projeto que você vai baixar daqui a pouco já vem com uma esteira assim, menos a ponta a ponta. O arquivo de trava nasce no seu primeiro `npm install`: envie o `package-lock.json` junto.", "The project you are about to download comes with a pipeline like this, minus the end-to-end tests. The lock file is born on your first `npm install`: commit `package-lock.json` too."), embaralho=[3, 1, 4, 0, 2]),
        codigo(("Escreva `lerAmbiente(env)`. `VITE_FONTE` é obrigatória e precisa ser um endereço `https://`. `VITE_LIMITE` é opcional: inteiro de 1 a 100, padrão 20. Se algo estiver errado, lance **um** erro que cite **todas** as variáveis com problema. Devolva `{ fonte, limite }` com os tipos certos.",
                "Write `readEnv(env)`. `VITE_SOURCE` is required and must be an `https://` address. `VITE_LIMIT` is optional: a whole number from 1 to 100, defaulting to 20. If anything is wrong, throw **one** error naming **all** the variables with problems. Return `{ source, limit }` with the right types."), """
type Ambiente = { fonte: string; limite: number };

export function lerAmbiente(env: Record<string, string | undefined>): Ambiente {
  return { fonte: env.VITE_FONTE!, limite: Number(env.VITE_LIMITE) || 20 };
}
""", """
type Ambiente = { fonte: string; limite: number };

export function lerAmbiente(env: Record<string, string | undefined>): Ambiente {
  const problemas: string[] = [];
  const fonte = env.VITE_FONTE ?? '';
  if (!URL.canParse(fonte) || new URL(fonte).protocol !== 'https:') problemas.push('«VITE_FONTE precisa ser um endereço https|VITE_SOURCE must be an https address»');
  const limite = env.VITE_LIMITE === undefined ? 20 : Number(env.VITE_LIMITE);
  if (!Number.isInteger(limite) || limite < 1 || limite > 100) problemas.push('«VITE_LIMITE precisa ser um inteiro de 1 a 100|VITE_LIMIT must be a whole number from 1 to 100»');
  if (problemas.length > 0) throw new Error(problemas.join('; '));
  return { fonte, limite };
}
""".replace("problemas", "«problemas|problems»"), [
            ("teste", "expect(lerAmbiente({ VITE_FONTE: 'https://a.com/x', VITE_LIMITE: '5' })).toEqual({ fonte: 'https://a.com/x', limite: 5 }); expect(lerAmbiente({ VITE_FONTE: 'https://a.com' }).limite).toBe(20);", "Com tudo certo, `limite` vira número; sem ele, vale 20.", "With everything right, `limit` becomes a number; without it, it is 20."),
            ("teste", "for (const l of ['0', '101', 'x', '2.5', '']) expect(() => lerAmbiente({ VITE_FONTE: 'https://a.com', VITE_LIMITE: l })).toThrow('VITE_LIMITE');", "0, 101, texto, 2.5 e vazio são limites inválidos: lance citando `VITE_LIMITE`. Usar 20 calado esconderia o engano.", "0, 101, text, 2.5 and empty are invalid limits: throw naming `VITE_LIMIT`. Silently using 20 would hide the mistake."),
            ("teste", "for (const f of [undefined, '', 'a.com', 'http://a.com', 'https://']) expect(() => lerAmbiente({ VITE_FONTE: f })).toThrow('VITE_FONTE');", "Sem a fonte, sem `https` ou com endereço quebrado: lance citando `VITE_FONTE`. `URL.canParse` ajuda.", "With no source, no `https` or a broken address: throw naming `VITE_SOURCE`. `URL.canParse` helps."),
            ("teste", "let m = ''; try { lerAmbiente({ VITE_LIMITE: 'x' }); } catch (e) { m = String(e); } expect(m).toMatch(/VITE_FONTE/); expect(m).toMatch(/VITE_LIMITE/);", "Com dois problemas, o erro cita os dois. Ninguém quer descobrir um por deploy.", "With two problems, the error names both. Nobody wants to discover one per deploy.")],
               [("É a leitura do formulário do mundo 8, com outro nome.", "It is world 8's form reading under another name."), ("Junte os problemas numa lista e lance no fim, se houver algum.", "Gather the problems in a list and throw at the end, if any."), ("`URL.canParse(fonte) && new URL(fonte).protocol === 'https:'`; e `env.VITE_LIMITE === undefined ? 20 : Number(env.VITE_LIMITE)`.", "`URL.canParse(source) && new URL(source).protocol === 'https:'`; and `env.VITE_LIMIT === undefined ? 20 : Number(env.VITE_LIMIT)`.")],
               ("A configuração errada para no começo, com a lista completa do que falta.", "The wrong configuration stops at the start, with the full list of what is missing."), pecas=["URL.canParse(fonte)", ".protocol === 'https:'", "Number.isInteger(limite)", ".join('; ')"]),
        codigo(("O mapa pesa mais que o resto do aplicativo, e quase ninguém o abre. Carregue `Mapa` só quando a pessoa tocar em `Ver o mapa`. Enquanto o arquivo vem, um `role=\"status\"` diz `Abrindo o mapa...`; se a rede falhar, a `Barreira`, que já está pronta, precisa segurar a queda sem levar o título embora.",
                "The map weighs more than the rest of the application, and hardly anyone opens it. Load `Map` only when the person touches `See the map`. While the file is coming, a `role=\"status\"` says `Opening the map...`; if the network fails, the `Boundary`, which is ready, must hold the fall without taking the heading away."), {
        "/App.tsx": """
import { useState } from 'react';
import { Barreira } from './Barreira';
import Mapa from './Mapa';

export function App() {
  const [aberto, setAberto] = useState(false);
  return (
    <main>
      <h1>«Catedral|Cathedral»</h1>
      <button type="button" onClick={() => setAberto(true)}>«Ver o mapa|See the map»</button>
      {aberto && <Mapa />}
    </main>
  );
}
""".replace("Mapa", "«Mapa|Map»").replace("aberto", "«aberto|opened»").replace("setAberto", "«setAberto|setOpened»").replace("Barreira", "«Barreira|Boundary»"),
        "/Mapa.tsx": """
export default function Mapa() {
  return <ul aria-label="«Mapa|Map»"><li>«Nave|Nave»</li><li>«Coro|Choir»</li><li>«Torre|Tower»</li></ul>;
}
""".replace("function Mapa", "function «Mapa|Map»"),
        "/Barreira.tsx": """
import { Component, type ReactNode } from 'react';

export class Barreira extends Component<{ children: ReactNode }, { quebrou: boolean }> {
  state = { quebrou: false };
  static getDerivedStateFromError() {
    return { quebrou: true };
  }
  render() {
    return this.state.quebrou ? <p role="alert">«Este pedaço não abriu.|This part did not open.»</p> : this.props.children;
  }
}
""".replace("Barreira", "«Barreira|Boundary»")}, {"/App.tsx": """
import { lazy, Suspense, useState } from 'react';
import { Barreira } from './Barreira';

const Mapa = lazy(() => import('./Mapa'));

export function App() {
  const [aberto, setAberto] = useState(false);
  return (
    <main>
      <h1>«Catedral|Cathedral»</h1>
      <button type="button" onClick={() => setAberto(true)}>«Ver o mapa|See the map»</button>
      {aberto && (
        <Barreira>
          <Suspense fallback={<p role="status">«Abrindo o mapa...|Opening the map...»</p>}>
            <Mapa />
          </Suspense>
        </Barreira>
      )}
    </main>
  );
}
""".replace("Mapa", "«Mapa|Map»").replace("aberto", "«aberto|opened»").replace("setAberto", "«setAberto|setOpened»").replace("Barreira", "«Barreira|Boundary»")}, [
            ("!texto", (r"import\s+\w+\s+from\s+['\"]\./Mapa", r"import\s+\w+\s+from\s+['\"]\./Map"), "O `import` lá em cima põe o mapa no pacote principal. Troque por `lazy(() => import('./Mapa'))`.", "The `import` at the top puts the map in the main bundle. Swap it for `lazy(() => import('./Map'))`."),
            ("texto", (r"\n\s{0,1}(export )?const \w+ = lazy\(", r"\n\s{0,1}(export )?const \w+ = lazy\("), "Crie o componente com `lazy`, **fora** de `App`: dentro, ele seria outro componente a cada render e perderia o estado.", "Create the component with `lazy`, **outside** `App`: inside, it would be another component on every render and lose its state."),
            ("texto", (r"<Suspense\s+fallback=.*Abrindo o mapa.*<Mapa\s*/>.*</Suspense>", r"<Suspense\s+fallback=.*Opening the map.*<Map\s*/>.*</Suspense>"), "Falta o `<Suspense fallback={...}>` em volta de `<Mapa />`, com `Abrindo o mapa...`.", "There is no `<Suspense fallback={...}>` around `<Map />`, with `Opening the map...`."),
            ("texto", (r"<Barreira>.*<Mapa\s*/>.*</Barreira>", r"<Boundary>.*<Map\s*/>.*</Boundary>"), "Se o arquivo não chegar, o `lazy` lança um erro. Ponha a `Barreira` por fora do `Suspense`.", "If the file does not arrive, `lazy` throws. Put the `Boundary` outside the `Suspense`."),
            ("teste", "render(<App />); expect(screen.queryByRole('list')).toBeNull(); await user.click(screen.getByRole('button', { name: '«Ver o mapa|See the map»' })); expect(await screen.findByRole('list', { name: '«Mapa|Map»' })).toBeInTheDocument(); expect(screen.getByRole('heading', { level: 1 })).toBeInTheDocument();", "Antes do toque, nada de mapa. Depois, ele aparece, com o título ainda no lugar.", "Before the touch, no map. After it, it appears, with the heading still in place.")],
               [("Três peças, de dentro para fora: o componente, a espera, a queda.", "Three parts, from the inside out: the component, the wait, the fall."), ("`lazy` recebe uma função que devolve `import('./Mapa')`, e o arquivo precisa ter um `export default`.", "`lazy` takes a function returning `import('./Map')`, and the file needs an `export default`."), ("`<Barreira><Suspense fallback={<p role=\"status\">Abrindo o mapa...</p>}><Mapa /></Suspense></Barreira>`", "`<Boundary><Suspense fallback={<p role=\"status\">Opening the map...</p>}><Map /></Suspense></Boundary>`")],
               ("Quem não abre o mapa não paga por ele. Divida por **tela** ou por peça pesada, como editor e gráfico; dividir cada botão só cria espera. Atenção: o `lazy` guarda a falha. Um `Tentar de novo` que só redesenha não baixa o arquivo outra vez: ofereça recarregar a página.", "Whoever does not open the map does not pay for it. Split by **screen** or by heavy part, such as an editor or a chart; splitting every button only creates waiting. Beware: `lazy` remembers the failure. A `Try again` that only draws again does not download the file again: offer to reload the page."), pecas=["lazy(() => import(", "<Suspense fallback={", "<«Barreira|Boundary»>"], react=True, editaveis=["/App.tsx"], principal="/App.tsx", quem="rosa"),
        escolha(("O deploy ficou verde e a tela quebrou: `peca.preço` no lugar de `peca.preco`, que o editor sublinhava em vermelho. A esteira roda `npm ci`, `vitest run` e `vite build`. O que faltou?", "The deploy was green and the screen broke: `piece.prce` instead of `piece.price`, which the editor underlined in red. The pipeline runs `npm ci`, `vitest run` and `vite build`. What was missing?"), [
            op("O passo `tsc -b`: nem o Vite nem o Vitest conferem tipos", "The `tsc -b` step: neither Vite nor Vitest checks types", "Isso. Os dois apagam os tipos e seguem. Só o `tsc` reclama.", "Yes. Both strip the types and move on. Only `tsc` complains.", ok=True),
            op("O modo `strict`, porque sem ele um campo inexistente é aceito", "The `strict` mode, because without it a missing field is accepted", "Campo que não existe é erro até sem `strict`. Mas alguém precisa rodar o `tsc`.", "A field that does not exist is an error even without `strict`. But someone has to run `tsc`."),
            op("Um teste de ponta a ponta para cada campo de cada tela", "An end-to-end test for each field of every screen", "Pegaria, a um custo enorme, o que o compilador vê em segundos.", "It would catch, at huge cost, what the compiler sees in seconds."),
            op("A opção `sourcemap`, para o build mostrar o nome certo do campo", "The `sourcemap` option, so the build shows the right field name", "Ela ajuda a investigar depois. Não impede de subir.", "It helps investigate afterwards. It does not stop the release.")],
                [("Quem sublinhou o erro no editor?", "Who underlined the error in the editor?"), ("O compilador do TypeScript. Ele roda na esteira?", "The TypeScript compiler. Does it run in the pipeline?"), ("Não. `vite build` só remove os tipos.", "No. `vite build` only strips the types.")],
                ("Mundo 1 dizia que os tipos somem antes de rodar. Aqui está a conta.", "World 1 said types vanish before running. Here is the bill."), quem="rosa"),
    ], ("O Vite monta, o `tsc` confere. E o que vai para o navegador, qualquer um lê.", "Vite builds, `tsc` checks. And whatever goes to the browser, anyone can read.")),
]

# ---------- o projeto final ----------
FONTE = """
// A fonte de dados simulada: demora, às vezes falha, e um dos registros vem com defeito. || The simulated data source: it takes time, sometimes fails, and one record is faulty.
export type Fonte = {
  buscar(sinal: AbortSignal): Promise<string>;
  guardar(nova: { cliente: string; peca: string; prazo: string }): Promise<{ id: string }>;
  avancar(id: string): Promise<void>;
};

const ITENS = [
  { id: 'e1', cliente: 'Rosa', peca: '«Rosácea norte|North rose window»', prazo: '2026-05-20', situacao: 'aberta' },
  { id: 'e2', cliente: 'Bento', peca: '«Porta do coro|Choir door»', prazo: '2026-05-02', situacao: 'emObra' },
  { id: 'e3', cliente: 'Clara', peca: '«Janela da torre|Tower window»', situacao: 'aberta' }, // sem prazo || no deadline
  { id: 'e4', cliente: 'Davi', peca: '«Vitral da entrada|Entrance glass»', prazo: '2026-04-11', situacao: 'entregue' },
];
const espera = (ms: number) => new Promise<void>((pronto) => setTimeout(pronto, ms));

export const fonteSimulada: Fonte = {
  async buscar() {
    await espera(600);
    return JSON.stringify({ encomendas: ITENS });
  },
  async guardar(nova) {
    await espera(500);
    if (nova.cliente.toLowerCase() === '«ninguém|nobody»') throw new Error('«Este cliente não tem conta.|This customer has no account.»');
    return { id: crypto.randomUUID() };
  },
  async avancar(id) {
    await espera(700);
    if (id === 'e2') throw new Error('409'); // a porta do coro ainda está no forno || the choir door is still in the kiln
  },
};
""".replace("espera", "«espera|wait»").replace("ITENS", "«ITENS|ITEMS»").replace("(pronto)", "(«pronto|done»)").replace("(pronto,", "(«pronto|done»,").replace("setTimeout(pronto", "setTimeout(«pronto|done»")

DOMINIO = r"""
export const SITUACOES = ['aberta', 'emObra', 'entregue'] as const;
export type Situacao = (typeof SITUACOES)[number];
export type Encomenda = { id: string; cliente: string; peca: string; prazo: string; situacao: Situacao };
export type Nova = Omit<Encomenda, 'id' | 'situacao'>;
export type Filtro = { busca: string; situacao: Situacao | 'todas' };

export const NOMES: Record<Situacao, string> = { aberta: '«Aberta|Open»', emObra: '«Em obra|In progress»', entregue: '«Entregue|Delivered»' };

// O dia de hoje no fuso da pessoa: você a escreveu na lição 3. || Today's day in the person's time zone: you wrote it in lesson 3.
export function diaLocal(d: Date): string {
  const dois = (n: number) => String(n).padStart(2, '0');
  return `${d.getFullYear()}-${dois(d.getMonth() + 1)}-${dois(d.getDate())}`;
}

const ehTexto = (x: unknown): x is string => typeof x === 'string' && x.trim() !== '';
const ehSituacao = (x: unknown): x is Situacao => SITUACOES.some((s) => s === x);

export function dataReal(texto: string): boolean {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(texto)) return false;
  const data = new Date(`${texto}T00:00:00Z`);
  return !Number.isNaN(data.getTime()) && data.toISOString().startsWith(texto);
}

function lerEncomenda(x: unknown): Encomenda | null {
  if (typeof x !== 'object' || x === null) return null;
  if (!('id' in x && ehTexto(x.id) && 'cliente' in x && ehTexto(x.cliente) && 'peca' in x && ehTexto(x.peca))) return null;
  if (!('prazo' in x && ehTexto(x.prazo) && dataReal(x.prazo) && 'situacao' in x && ehSituacao(x.situacao))) return null;
  return { id: x.id, cliente: x.cliente, peca: x.peca, prazo: x.prazo, situacao: x.situacao };
}

export function lerEncomendas(texto: string): { encomendas: Encomenda[]; invalidos: number[] } {
  let bruto: unknown;
  try {
    bruto = JSON.parse(texto);
  } catch {
    throw new Error('«A resposta não é um JSON.|The reply is not JSON.»');
  }
  if (typeof bruto !== 'object' || bruto === null || !('encomendas' in bruto) || !Array.isArray(bruto.encomendas)) throw new Error('«A resposta não traz as encomendas.|The reply has no jobs.»');
  const encomendas: Encomenda[] = [], invalidos: number[] = [];
  bruto.encomendas.forEach((x: unknown, i) => {
    const lida = lerEncomenda(x);
    if (lida) encomendas.push(lida);
    else invalidos.push(i + 1);
  });
  return { encomendas, invalidos };
}

export function filtrar(encomendas: readonly Encomenda[], filtro: Filtro): Encomenda[] {
  const busca = filtro.busca.trim().toLowerCase();
  return encomendas
    .filter((e) => filtro.situacao === 'todas' || e.situacao === filtro.situacao)
    .filter((e) => `${e.cliente} ${e.peca}`.toLowerCase().includes(busca))
    .sort((a, b) => a.prazo.localeCompare(b.prazo));
}

export function avancar(encomendas: readonly Encomenda[], id: string): Encomenda[] {
  return encomendas.map((e) => {
    if (e.id !== id) return e;
    const proxima = SITUACOES[SITUACOES.indexOf(e.situacao) + 1];
    return proxima ? { ...e, situacao: proxima } : e;
  });
}

export function estaAtrasada(encomenda: Encomenda, hoje: string): boolean {
  return encomenda.situacao !== 'entregue' && encomenda.prazo < hoje;
}
""".replace("diaLocal", "«diaLocal|localDay»").replace("dois", "«dois|two»").replace("ehSituacao", "«ehSituacao|isStage»").replace("lerEncomenda(", "«lerEncomenda|readJob»(").replace("lida", "«lida|parsed»").replace("const data ", "const «data|date» ").replace("(data.", "(«data|date».").replace(" data.", " «data|date».")

FILTROS = """
import { NOMES, SITUACOES, type Filtro } from './encomendas';

export function Filtros({ filtro, aoMudar }: { filtro: Filtro; aoMudar: (filtro: Filtro) => void }) {
  return (
    <div role="search">
      <label>
        «Buscar|Search» <input value={filtro.busca} onChange={(e) => aoMudar({ ...filtro, busca: e.target.value })} />
      </label>
      <label>
        «Situação|Stage»{' '}
        <select value={filtro.situacao} onChange={(e) => aoMudar({ ...filtro, situacao: SITUACOES.find((s) => s === e.target.value) ?? 'todas' })}>
          <option value="todas">«Todas|All»</option>
          {SITUACOES.map((s) => <option key={s} value={s}>{NOMES[s]}</option>)}
        </select>
      </label>
    </div>
  );
}
"""
LISTA = """
import { estaAtrasada, NOMES, type Encomenda } from './encomendas';

export type ListaProps = { encomendas: readonly Encomenda[]; hoje: string; aoAvancar: (id: string) => void };

export function Lista({ encomendas, hoje, aoAvancar }: ListaProps) {
  if (encomendas.length === 0) return <p>«Nenhuma encomenda com esse filtro.|No jobs match this filter.»</p>;
  return (
    <ul aria-label="«Encomendas|Jobs»">
      {encomendas.map((e) => (
        <li key={e.id}>
          <strong>{e.peca}</strong> «para|for» {e.cliente}, «prazo|deadline» <time dateTime={e.prazo}>{e.prazo}</time>: {NOMES[e.situacao]}
          {estaAtrasada(e, hoje) && <b>, «atrasada|late»</b>}{' '}
          {e.situacao !== 'entregue' && (
            <button type="button" onClick={() => aoAvancar(e.id)}>«Avançar|Advance» {e.peca}</button>
          )}
        </li>
      ))}
    </ul>
  );
}
"""
FORM = """
import { useId, useRef, useState, type ComponentProps, type SubmitEvent } from 'react';
import { dataReal, type Nova } from './encomendas';

const VAZIA: Nova = { cliente: '', peca: '', prazo: '' };
type Erros = { [K in keyof Nova]?: string };

function validar(nova: Nova): Erros {
  const erros: Erros = {};
  if (nova.cliente.trim() === '') erros.cliente = '«Escreva o nome de quem encomenda.|Enter the name of who is ordering.»';
  if (nova.peca.trim() === '') erros.peca = '«Diga qual é a peça.|Say which piece it is.»';
  if (!dataReal(nova.prazo)) erros.prazo = '«Use uma data que exista, como 2026-05-31.|Use a date that exists, such as 2026-05-31.»';
  return erros;
}

type CampoProps = Omit<ComponentProps<'input'>, 'id' | 'aria-invalid' | 'aria-describedby'> & { rotulo: string; erro?: string };

function Campo({ rotulo, erro, ...resto }: CampoProps) {
  const id = useId();
  return (
    <p>
      <label htmlFor={id}>{rotulo}</label>
      <input {...resto} id={id} aria-invalid={erro !== undefined} aria-describedby={erro ? `${id}-erro` : undefined} />
      {erro && <span id={`${id}-erro`} className="erro">{erro}</span>}
    </p>
  );
}

export function Formulario({ aoGuardar }: { aoGuardar: (nova: Nova) => Promise<void> }) {
  const [nova, setNova] = useState(VAZIA);
  const [tentou, setTentou] = useState(false);
  const [enviando, setEnviando] = useState(false);
  const [falha, setFalha] = useState<string | null>(null);
  const clienteRef = useRef<HTMLInputElement>(null);
  const pecaRef = useRef<HTMLInputElement>(null);
  const prazoRef = useRef<HTMLInputElement>(null);
  const todos = validar(nova);
  const erros = tentou ? todos : {};
  const mudar = (parte: Partial<Nova>) => setNova((n) => ({ ...n, ...parte }));

  async function enviar(e: SubmitEvent<HTMLFormElement>) {
    e.preventDefault();
    if (enviando) return;
    if (Object.keys(todos).length > 0) {
      setTentou(true);
      (todos.cliente ? clienteRef : todos.peca ? pecaRef : prazoRef).current?.focus();
      return;
    }
    setEnviando(true);
    setFalha(null);
    try {
      await aoGuardar({ cliente: nova.cliente.trim(), peca: nova.peca.trim(), prazo: nova.prazo });
      setNova(VAZIA);
      setTentou(false);
      clienteRef.current?.focus();
    } catch (x) {
      setFalha(x instanceof Error ? x.message : String(x));
      // desabilitar o botão largou o foco: devolva a um campo || disabling the button dropped focus: give it back to a field
      if (document.activeElement === document.body) clienteRef.current?.focus();
    } finally {
      setEnviando(false);
    }
  }

  return (
    <form onSubmit={enviar} noValidate aria-label="«Nova encomenda|New job»">
      <Campo ref={clienteRef} rotulo="«Cliente|Customer»" value={nova.cliente} erro={erros.cliente} onChange={(e) => mudar({ cliente: e.target.value })} />
      <Campo ref={pecaRef} rotulo="«Peça|Piece»" value={nova.peca} erro={erros.peca} onChange={(e) => mudar({ peca: e.target.value })} />
      <Campo ref={prazoRef} rotulo="«Prazo (aaaa-mm-dd)|Deadline (yyyy-mm-dd)»" value={nova.prazo} erro={erros.prazo} onChange={(e) => mudar({ prazo: e.target.value })} />
      <button type="submit" disabled={enviando}>{enviando ? '«Guardando...|Saving...»' : '«Encomendar|Order»'}</button>
      {falha && <p role="alert">{falha}</p>}
    </form>
  );
}
""".replace("validar", "«validar|validate»").replace("VAZIA", "«VAZIA|EMPTY»").replace("setTentou", "«setTentou|setTried»").replace("tentou", "«tentou|tried»").replace("setFalha", "«setFalha|setFailure»").replace("falha", "«falha|failure»").replace("todos", "«todos|allErrors»").replace("enviar", "«enviar|submit»").replace("rotulo", "«rotulo|label»").replace("resto", "«resto|rest»")

HOOK = """
import { useEffect, useState } from 'react';
import { avancar, lerEncomendas, SITUACOES, type Encomenda, type Nova } from './encomendas';
import type { Fonte } from './fonte';

export type Tela =
  | { tipo: 'carregando' }
  | { tipo: 'falhou' }
  | { tipo: 'pronto'; encomendas: readonly Encomenda[]; invalidos: readonly number[] };

function recuar(encomendas: readonly Encomenda[], id: string): Encomenda[] {
  return encomendas.map((e) => (e.id === id ? { ...e, situacao: SITUACOES[SITUACOES.indexOf(e.situacao) - 1] ?? e.situacao } : e));
}

export function useEncomendas(fonte: Fonte) {
  const [tela, setTela] = useState<Tela>({ tipo: 'carregando' });
  const [tentativa, setTentativa] = useState(0);
  const [aviso, setAviso] = useState<string | null>(null);

  useEffect(() => {
    const controle = new AbortController();
    fonte.buscar(controle.signal)
      .then((texto) => {
        const lidas = lerEncomendas(texto);
        if (!controle.signal.aborted) setTela({ tipo: 'pronto', ...lidas });
      })
      .catch((e: unknown) => {
        if (controle.signal.aborted) return;
        console.error(e);
        setTela({ tipo: 'falhou' });
      });
    return () => controle.abort();
  }, [fonte, tentativa]);

  const trocar = (fn: (e: readonly Encomenda[]) => readonly Encomenda[]) =>
    setTela((t) => (t.tipo === 'pronto' ? { ...t, encomendas: fn(t.encomendas) } : t));

  function tentar() {
    setTela({ tipo: 'carregando' });
    setTentativa((n) => n + 1);
  }

  async function guardar(nova: Nova) {
    const { id } = await fonte.guardar(nova);
    trocar((todas) => [...todas, { ...nova, id, situacao: 'aberta' }]);
  }

  async function mover(id: string) {
    setAviso(null);
    trocar((todas) => avancar(todas, id)); // já no clique || right at the click
    try {
      await fonte.avancar(id);
    } catch (e) {
      console.error(e);
      trocar((todas) => recuar(todas, id));
      setAviso('«A fonte recusou, e a encomenda voltou à situação anterior.|The source refused, and the job went back to its earlier stage.»');
    }
  }

  return { tela, aviso, tentar, guardar, mover };
}
""".replace("lidas", "«lidas|parsed»").replace("trocar", "«trocar|swap»")

APP = """
import { useRef, useState } from 'react';
import { diaLocal, filtrar, type Filtro } from './encomendas';
import { Filtros } from './Filtros';
import { fonteSimulada, type Fonte } from './fonte';
import { Formulario } from './Formulario';
import { Lista } from './Lista';
import { useEncomendas } from './useEncomendas';

export function App({ fonte = fonteSimulada, hoje = diaLocal(new Date()) }: { fonte?: Fonte; hoje?: string }) {
  const { tela, aviso, tentar, guardar, mover } = useEncomendas(fonte);
  const [filtro, setFiltro] = useState<Filtro>({ busca: '', situacao: 'todas' });
  const tituloRef = useRef<HTMLHeadingElement>(null);

  function corpo() {
    if (tela.tipo === 'carregando') return <p role="status">«Abrindo as encomendas...|Opening the jobs...»</p>;
    if (tela.tipo === 'falhou') {
      return (
        <div role="alert">
          <p>«Não conseguimos abrir as encomendas. Tente de novo em instantes.|We could not open the jobs. Try again in a moment.»</p>
          <button type="button" onClick={() => { tituloRef.current?.focus(); tentar(); }}>«Tentar de novo|Try again»</button>
        </div>
      );
    }
    const { encomendas, invalidos } = tela;
    const visiveis = filtrar(encomendas, filtro);
    function aoAvancar(id: string) {
      const some = filtro.situacao !== 'todas' || encomendas.find((e) => e.id === id)?.situacao === 'emObra';
      if (some) tituloRef.current?.focus(); // o botão com o foco vai sumir || the focused button is about to vanish
      void mover(id);
    }
    return (
      <>
        {invalidos.length > 0 && <p>«Registros com problema, fora da lista|Records with problems, left out»: {invalidos.join(', ')}</p>}
        {aviso && <p role="alert">{aviso}</p>}
        <Filtros filtro={filtro} aoMudar={setFiltro} />
        <p role="status">{visiveis.length} «de|of» {encomendas.length} «encomendas|jobs»</p>
        <Lista encomendas={visiveis} hoje={hoje} aoAvancar={aoAvancar} />
        <h2>«Nova encomenda|New job»</h2>
        <Formulario aoGuardar={guardar} />
      </>
    );
  }

  return (
    <main>
      <h1 ref={tituloRef} tabIndex={-1}>«Encomendas do ateliê|Workshop jobs»</h1>
      {corpo()}
    </main>
  );
}
""".replace("diaLocal", "«diaLocal|localDay»").replace("corpo", "«corpo|body»").replace("visiveis", "«visiveis|visible»").replace("const some ", "const «some|vanishes» ").replace("(some)", "(«some|vanishes»)")

TESTES = """
import { expect, test } from 'vitest';
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { App } from './App';
import type { Fonte } from './fonte';

const fonte = (encomendas: unknown[]): Fonte => ({
  buscar: async () => JSON.stringify({ encomendas }),
  guardar: async () => ({ id: 'n1' }),
  avancar: async () => {},
});
const LUA = { id: 'a', cliente: 'Rosa', peca: '«Lua|Moon»', prazo: '2026-05-20', situacao: 'aberta' };
const SOL = { id: 'b', cliente: 'Bento', peca: '«Sol|Sun»', prazo: '2026-05-02', situacao: 'emObra' };

test('«mostra as encomendas da fonte|shows the jobs from the source»', async () => {
  const f = fonte([LUA]);
  render(<App fonte={f} />);
  expect(await screen.findByRole('list', { name: '«Encomendas|Jobs»' })).toHaveTextContent('«Lua|Moon»');
});
""".replace("LUA", "«LUA|MOON»").replace("SOL", "«SOL|SUN»")
TESTES_OK = TESTES + """
test('«filtra pelo texto|filters by text»', async () => {
  const user = userEvent.setup();
  const f = fonte([LUA, SOL]);
  render(<App fonte={f} />);
  await user.type(await screen.findByLabelText('«Buscar|Search»'), 'bento');
  expect(screen.getAllByRole('listitem')).toHaveLength(1);
  expect(screen.getByRole('status')).toHaveTextContent('1 «de|of» 2');
});

test('«avança a situação|advances the stage»', async () => {
  const user = userEvent.setup();
  const f = fonte([LUA]);
  render(<App fonte={f} />);
  await user.click(await screen.findByRole('button', { name: '«Avançar Lua|Advance Moon»' }));
  expect(screen.getByRole('listitem')).toHaveTextContent('«Em obra|In progress»');
});

test('«avisa do registro sem prazo|reports the record with no deadline»', async () => {
  const f = fonte([LUA, { ...SOL, prazo: undefined }]);
  render(<App fonte={f} />);
  expect(await screen.findByText(/«Registros com problema|Records with problems».*2/)).toBeInTheDocument();
});

test('«se a fonte recusa, desfaz e avisa|if the source refuses, it undoes and says so»', async () => {
  const user = userEvent.setup();
  const f: Fonte = { ...fonte([LUA]), avancar: async () => { throw new Error('409'); } };
  render(<App fonte={f} />);
  await user.click(await screen.findByRole('button', { name: '«Avançar Lua|Advance Moon»' }));
  expect(await screen.findByRole('alert')).toBeInTheDocument();
  expect(screen.getByRole('listitem')).toHaveTextContent('«Aberta|Open»');
});

test('«a falha tem saída|failure has a way out»', async () => {
  const user = userEvent.setup();
  let ruim = true;
  const f: Fonte = { ...fonte([LUA]), buscar: async () => { if (ruim) throw new Error('x'); return JSON.stringify({ encomendas: [LUA] }); } };
  render(<App fonte={f} />);
  expect(await screen.findByRole('alert')).toBeInTheDocument();
  ruim = false;
  await user.click(screen.getByRole('button', { name: '«Tentar de novo|Try again»' }));
  expect(await screen.findByRole('list', { name: '«Encomendas|Jobs»' })).toBeInTheDocument();
});

test('«guarda uma encomenda nova|saves a new job»', async () => {
  const user = userEvent.setup();
  const f = fonte([LUA]);
  render(<App fonte={f} />);
  await user.type(await screen.findByLabelText('«Cliente|Customer»'), 'Clara');
  await user.type(screen.getByLabelText('«Peça|Piece»'), '«Mar|Sea»');
  await user.type(screen.getByLabelText(/«Prazo|Deadline»/), '2026-06-01');
  await user.click(screen.getByRole('button', { name: '«Encomendar|Order»' }));
  expect(await screen.findByText('«Mar|Sea»')).toBeInTheDocument();
});
""".replace("LUA", "«LUA|MOON»").replace("SOL", "«SOL|SUN»").replace("ruim", "«ruim|down»")

LEIAME = {"pt": """# A janela viva

Escreva uma ou duas frases: o que é e para quem.

## Como rodar

## O que ela faz

## Decisões

## Limites conhecidos
""", "en": """# The living window

Write one or two sentences: what it is and who it is for.

## How to run

## What it does

## Decisions

## Known limits
"""}
LEIAME_OK = {"pt": """# A janela viva

Painel de encomendas de um ateliê de vitrais: quem atende vê o que está aberto, avança cada peça e anota pedidos novos.

## Como rodar

Precisa do Node 22 ou mais novo.

```
npm install
npm run dev
```

Para conferir os tipos, `npm run typecheck`. Para os testes, `npm test`. Para montar o site, `npm run build`.

## O que ela faz

- Lista as encomendas por prazo, com busca e filtro por situação.
- Mostra espera, falha (com “Tentar de novo”), lista vazia e registros com problema.
- Recebe encomendas novas num formulário que funciona só com o teclado.

## Decisões

- As regras ficam em `src/encomendas.ts`, sem React, porque assim se testam sem tela.
- Um registro com problema é avisado em vez de corrigido em silêncio: um dado inventado parece verdadeiro.

## Limites conhecidos

- A fonte de dados é simulada (`src/fonte.ts`): ao recarregar a página, as encomendas novas somem.
- O filtro ainda não vai para o endereço da página.
""", "en": """# The living window

A jobs panel for a stained-glass workshop: whoever serves customers sees what is open, moves each piece forward and notes new orders.

## How to run

You need Node 22 or newer.

```
npm install
npm run dev
```

To check types, `npm run typecheck`. For the tests, `npm test`. To build the site, `npm run build`.

## What it does

- Lists jobs by deadline, with search and a stage filter.
- Shows waiting, failure (with “Try again”), an empty list and records with problems.
- Takes new jobs in a form that works with the keyboard alone.

## Decisions

- The rules live in `src/jobs.ts`, with no React, because that way they are tested without a screen.
- A record with a problem is reported instead of silently fixed: invented data looks true.

## Known limits

- The data source is simulated (`src/source.ts`): on reloading the page, new jobs disappear.
- The filter does not go into the page address yet.
"""}

_tarefa_filtros = """
import type { Filtro } from './encomendas';

export function Filtros({ filtro, aoMudar }: { filtro: Filtro; aoMudar: (filtro: Filtro) => void }) {
  return null;
}
"""
_tarefa_lista = """
import type { Encomenda } from './encomendas';

export type ListaProps = { encomendas: readonly Encomenda[]; hoje: string; aoAvancar: (id: string) => void };

export function Lista({ encomendas, hoje, aoAvancar }: ListaProps) {
  return null;
}
"""
_tarefa_form = """
import type { Nova } from './encomendas';

export function Formulario({ aoGuardar }: { aoGuardar: (nova: Nova) => Promise<void> }) {
  return <form aria-label="«Nova encomenda|New job»" />;
}
"""
_tarefa_app = """
import { fonteSimulada, type Fonte } from './fonte';

export function App({ fonte = fonteSimulada }: { fonte?: Fonte }) {
  return (
    <main>
      <h1>«Encomendas do ateliê|Workshop jobs»</h1>
    </main>
  );
}
"""
_tarefa_hook = """
import type { Encomenda, Nova } from './encomendas';
import type { Fonte } from './fonte';

export type Tela =
  | { tipo: 'carregando' }
  | { tipo: 'falhou' }
  | { tipo: 'pronto'; encomendas: readonly Encomenda[]; invalidos: readonly number[] };

type Gancho = {
  tela: Tela;
  aviso: string | null;
  tentar: () => void;
  guardar: (nova: Nova) => Promise<void>;
  mover: (id: string) => Promise<void>;
};

export function useEncomendas(fonte: Fonte): Gancho {
  return { tela: { tipo: 'carregando' }, aviso: null, tentar: () => {}, guardar: async () => {}, mover: async () => {} };
}
""".replace("Gancho", "«Gancho|JobsHook»")
_L = "[{ id: 'a', cliente: 'Rosa', peca: '«Lua|Moon»', prazo: '2026-05-20', situacao: 'aberta' }, { id: 'b', cliente: 'Bento', peca: '«Sol|Sun»', prazo: '2026-05-02', situacao: 'emObra' }, { id: 'c', cliente: 'Ana', peca: '«Mar|Sea»', prazo: '2026-04-11', situacao: 'entregue' }]"
_F = "(l: unknown[], g: any = async () => ({ id: 'n' }), a: any = async () => {}) => ({ buscar: async () => JSON.stringify({ encomendas: l }), guardar: g, avancar: a })"

DESAFIO = licao(("A janela viva", "The living window"), 60, [
    ideia(("A encomenda", "The commission"), [
        ("O ateliê quer um **painel de encomendas**: ver o que há para fazer, filtrar, avançar cada peça e anotar pedidos novos. São seis etapas, e cada uma continua com os arquivos que **você** escreveu na anterior. O projeto usa `noUncheckedIndexedAccess`, como a lição 1 recomendou.",
         "The workshop wants a **jobs panel**: see what there is to do, filter, move each piece forward and note new orders. There are six steps, and each one goes on with the files **you** wrote in the one before. The project uses `noUncheckedIndexedAccess`, as lesson 1 recommended."),
        ("A nota segue a rubrica: modelagem 25, componentes 30, validação e testes 25, acessibilidade e documentação 20. Tente quantas vezes quiser. No fim, baixe o projeto inteiro e rode no seu computador.",
         "The mark follows the rubric: modelling 25, components 30, validation and tests 25, accessibility and documentation 20. Try as many times as you like. At the end, download the whole project and run it on your computer.")],
        quem="lumen"),
], [
    codigo(("**Etapa 1, os dados.** Complete `encomendas.ts`: `Situacao` sai de `SITUACOES`; `Nova` é a encomenda sem `id` nem `situacao`; `lerEncomendas` recebe o texto `{ \"encomendas\": [...] }`, prova cada registro e devolve as boas e as **posições** das ruins, a partir de 1 (se o texto não tiver essa forma, lança um erro com uma frase clara); `filtrar` busca em cliente e peça, sem ligar para maiúsculas nem para espaços nas pontas, e ordena por prazo; `avancar` leva `aberta` a `emObra` e depois a `entregue`; `estaAtrasada` é a da lição 3.",
            "**Step 1, the data.** Complete `jobs.ts`: `Stage` comes from `STAGES`; `NewJob` is the job without `id` or `stage`; `readJobs` receives the text `{ \"jobs\": [...] }`, proves each record and returns the good ones and the **positions** of the bad ones, from 1 (if the text does not have that shape, it throws an error with a clear sentence); `filterJobs` searches customer and piece, ignoring case and spaces at the ends, and sorts by deadline; `advance` takes `open` to `inProgress` and then to `delivered`; `isLate` is the one from lesson 3."), {
        "/encomendas.ts": """
export const SITUACOES = ['aberta', 'emObra', 'entregue'] as const;
export type Situacao = string;
export type Encomenda = { id: string; cliente: string; peca: string; prazo: string; situacao: Situacao };
export type Nova = Encomenda;
export type Filtro = { busca: string; situacao: Situacao | 'todas' };

export const NOMES: Record<Situacao, string> = { aberta: '«Aberta|Open»', emObra: '«Em obra|In progress»', entregue: '«Entregue|Delivered»' };

// true só para um dia que existe, como 2026-05-31 || true only for a day that exists, such as 2026-05-31
export function dataReal(texto: string): boolean {
  return false;
}

export function lerEncomendas(texto: string): { encomendas: Encomenda[]; invalidos: number[] } {
  return { encomendas: [], invalidos: [] };
}

export function filtrar(encomendas: readonly Encomenda[], filtro: Filtro): Encomenda[] {
  return [];
}

export function avancar(encomendas: readonly Encomenda[], id: string): Encomenda[] {
  return [];
}

export function estaAtrasada(encomenda: Encomenda, hoje: string): boolean {
  return false;
}

// Já pronta: você a escreveu na lição 3. || Ready: you wrote it in lesson 3.
export function diaLocal(d: Date): string {
  const dois = (n: number) => String(n).padStart(2, '0');
  return `${d.getFullYear()}-${dois(d.getMonth() + 1)}-${dois(d.getDate())}`;
}
""".replace("diaLocal", "«diaLocal|localDay»").replace("dois", "«dois|two»")}, {"/encomendas.ts": DOMINIO}, [
        ("tipo", "type _a = Vale<Igual<Situacao, 'aberta' | 'emObra' | 'entregue'>>;\ntype _b = Vale<Igual<keyof Nova, 'cliente' | 'peca' | 'prazo'>>;", "Derive os tipos: `Situacao` de `(typeof SITUACOES)[number]`, e `Nova` com `Omit`.", "Derive the types: `Stage` from `(typeof STAGES)[number]`, and `NewJob` with `Omit`."),
        ("teste", "expect(['2026-05-31', '2028-02-29'].every(dataReal)).toBe(true); expect(['2026-02-31', '31/05/2026', '', '2026-13-01'].some(dataReal)).toBe(false);", "`dataReal`: 31 de fevereiro e `31/05/2026` não valem; 29 de fevereiro de 2028, sim. Você já escreveu esta no mundo 8.", "`realDate`: 31 February and `31/05/2026` do not count; 29 February 2028 does. You already wrote this one in world 8."),
        ("teste", f"const r = lerEncomendas(JSON.stringify({{ encomendas: {_L} }})); expect(r.encomendas).toHaveLength(3); expect(r.invalidos).toEqual([]);", "Três registros bons precisam passar.", "Three good records must pass."),
        ("teste", "const b = { id: 'a', cliente: 'R', peca: 'L', prazo: '2026-05-20', situacao: 'aberta' }; const r = lerEncomendas(JSON.stringify({ encomendas: [{ ...b, prazo: undefined }, b, { ...b, situacao: '«perdida|lost»' }, { ...b, cliente: '' }, null, { ...b, prazo: '2026-02-31' }] })); expect(r.encomendas).toHaveLength(1); expect(r.invalidos).toEqual([1, 3, 4, 5, 6]);", "Sem prazo, situação desconhecida, cliente vazio, `null` e data que não existe são inválidos: guarde as posições, a partir de 1.", "No deadline, an unknown stage, an empty customer, `null` and a date that does not exist are invalid: keep the positions, from 1."),
        ("teste", "for (const t of ['', '<html>', 'null', '[]', '{}']) expect(() => lerEncomendas(t)).toThrow();", "Resposta que não é JSON, ou sem a lista `encomendas`: lance um erro.", "A reply that is not JSON, or has no `jobs` list: throw an error."),
        ("teste", f"const l = {_L} as Encomenda[]; const ids = (f: Filtro) => filtrar(l, f).map(e => e.id); expect(ids({{ busca: '', situacao: 'todas' }})).toEqual(['c', 'b', 'a']); expect(ids({{ busca: ' ROSA ', situacao: 'todas' }})).toEqual(['a']); expect(ids({{ busca: '«sol|sun»', situacao: 'emObra' }})).toEqual(['b']); expect(ids({{ busca: '«sol|sun»', situacao: 'aberta' }})).toEqual([]); expect(l[0]?.id).toBe('a');", "`filtrar`: por prazo, do mais próximo ao mais distante, buscando em cliente e peça, sem ligar para maiúsculas nem para espaços nas pontas (`' ROSA '` acha Rosa), e sem mexer na lista.", "`filterJobs`: by deadline, soonest first, searching customer and piece, ignoring case and spaces at the ends (`' ROSA '` finds Rosa), and leaving the list alone."),
        ("teste", f"const l = {_L} as Encomenda[]; const s = (x: Encomenda[]) => x.map(e => e.situacao); expect(s(avancar(l, 'a'))).toEqual(['emObra', 'emObra', 'entregue']); expect(s(avancar(l, 'b'))).toEqual(['aberta', 'entregue', 'entregue']); expect(s(avancar(l, 'c'))).toEqual(['aberta', 'emObra', 'entregue']); expect(l[0]?.situacao).toBe('aberta');", "`avancar`: aberta, em obra, entregue, e dali não passa. A lista recebida não muda.", "`advance`: open, in progress, delivered, and no further. The list received does not change."),
        ("teste", f"const l = {_L} as Encomenda[]; expect(l.map(e => estaAtrasada(e, '2026-05-10'))).toEqual([false, true, false]); expect(estaAtrasada(l[0]!, '2026-05-20')).toBe(false); expect(estaAtrasada(l[0]!, '2026-05-21')).toBe(true);", "`estaAtrasada`: o prazo já passou e a peça não foi entregue. No próprio dia do prazo ainda está em dia.", "`isLate`: the deadline has passed and the piece was not delivered. On the deadline day itself it is still on time.")],
           [("Resolva uma função por vez, na ordem das provas. Tudo aqui você já fez nos mundos 3, 4, 7 e 9.", "Solve one function at a time, in the order of the checks. You have done all of this in worlds 3, 4, 7 and 9."), ("Para provar a situação sem `as`: `const ehSituacao = (x: unknown): x is Situacao => SITUACOES.some(s => s === x)`.", "To prove the stage without `as`: `const isStage = (x: unknown): x is Stage => STAGES.some(s => s === x)`."), ("`avancar`: `const proxima = SITUACOES[SITUACOES.indexOf(e.situacao) + 1]; return proxima ? { ...e, situacao: proxima } : e;`", "`advance`: `const next = STAGES[STAGES.indexOf(j.stage) + 1]; return next ? { ...j, stage: next } : j;`")],
           ("O coração do projeto está pronto, sem uma linha de React.", "The heart of the project is ready, without a line of React."), criterio="dados", opcoes={"noUncheckedIndexedAccess": True}, exporta=True, quem="lumen"),
    codigo(("**Etapa 2, os componentes.** `Filtros`: um campo `Buscar` e uma seleção `Situação` com `Todas` e os três nomes; cada mudança chama `aoMudar` com o filtro inteiro. `Lista`: uma lista chamada `Encomendas`, com peça, cliente, prazo do jeito que veio (`2026-05-20`) e situação, a palavra `atrasada` quando `estaAtrasada(e, hoje)`, e um botão `Avançar Lua` nas que não foram entregues. Vazia: `Nenhuma encomenda com esse filtro.`",
            "**Step 2, the components.** `Filters`: a `Search` field and a `Stage` select with `All` and the three names; each change calls `onChange` with the whole filter. `List`: a list named `Jobs`, with piece, customer, the deadline as it came (`2026-05-20`) and stage, the word `late` when `isLate(j, today)`, and an `Advance Moon` button on those not delivered. Empty: `No jobs match this filter.`"), {
        "/Filtros.tsx": _tarefa_filtros, "/Lista.tsx": _tarefa_lista, "/encomendas.ts": DOMINIO}, {"/Filtros.tsx": FILTROS, "/Lista.tsx": LISTA}, [
        ("teste", "const f = vi.fn(); render(<Filtros filtro={{ busca: '', situacao: 'aberta' }} aoMudar={f} />); await user.type(screen.getByLabelText('«Buscar|Search»'), 'x'); expect(f).toHaveBeenLastCalledWith({ busca: 'x', situacao: 'aberta' });", "Digitar em `Buscar` chama `aoMudar` com o filtro inteiro, guardando a situação.", "Typing in `Search` calls `onChange` with the whole filter, keeping the stage."),
        ("teste", "const f = vi.fn(); render(<Filtros filtro={{ busca: 'x', situacao: 'todas' }} aoMudar={f} />); const s = screen.getByRole('combobox', { name: '«Situação|Stage»' }); expect(within(s).getAllByRole('option').map(o => o.textContent)).toEqual(['«Todas|All»', '«Aberta|Open»', '«Em obra|In progress»', '«Entregue|Delivered»']); await user.selectOptions(s, '«Em obra|In progress»'); expect(f).toHaveBeenLastCalledWith({ busca: 'x', situacao: 'emObra' });", "`Situação` tem quatro opções, e escolher `Em obra` manda `'emObra'`.", "`Stage` has four options, and choosing `In progress` sends `'inProgress'`."),
        ("teste", f"render(<Lista encomendas={{{_L}}} hoje='2026-05-10' aoAvancar={{() => {{}}}} />); const l = screen.getByRole('list', {{ name: '«Encomendas|Jobs»' }}); const i = within(l).getAllByRole('listitem'); expect(i).toHaveLength(3); for (const t of ['«Lua|Moon»', 'Rosa', '2026-05-20', '«Aberta|Open»']) expect(i[0]).toHaveTextContent(t);", "A lista tem o nome `Encomendas`, e cada item mostra peça, cliente, prazo e situação pelo nome.", "The list is named `Jobs`, and each item shows piece, customer, deadline and the stage by name."),
        ("teste", f"const f = vi.fn(); render(<Lista encomendas={{{_L}}} hoje='2026-05-10' aoAvancar={{f}} />); await user.click(screen.getByRole('button', {{ name: '«Avançar Sol|Advance Sun»' }})); expect(f).toHaveBeenCalledWith('b'); expect(screen.queryByRole('button', {{ name: '«Avançar Mar|Advance Sea»' }})).toBeNull();", "`Avançar Sol` avisa com o `id`, e a entregue não tem botão.", "`Advance Sun` reports the `id`, and the delivered one has no button."),
        ("teste", f"const {{ rerender }} = render(<Lista encomendas={{{_L}}} hoje='2026-05-10' aoAvancar={{() => {{}}}} />); const t = () => screen.getAllByRole('listitem').map(x => /«atrasada|late»/i.test(x.textContent ?? '')); expect(t()).toEqual([false, true, false]); rerender(<Lista encomendas={{{_L}}} hoje='2026-06-30' aoAvancar={{() => {{}}}} />); expect(t()).toEqual([true, true, false]);", "Em 10 de maio, só o Sol está atrasado; em 30 de junho, a Lua também, e o Mar, entregue, nunca. Escreva `atrasada` em **texto**: só a cor não chega a todo mundo.", "On 10 May only the Sun is late; on 30 June the Moon is too, and the Sea, delivered, never. Write `late` as **text**: colour alone does not reach everyone."),
        ("teste", "render(<Lista encomendas={[]} hoje='2026-05-10' aoAvancar={() => {}} />); expect(screen.getByText('«Nenhuma encomenda com esse filtro.|No jobs match this filter.»')).toBeInTheDocument(); expect(screen.queryByRole('list')).toBeNull();", "Vazia: a frase, sem lista.", "Empty: the sentence, with no list."),
        ("teste", f"const {{ container }} = render(<main><Filtros filtro={{{{ busca: '', situacao: 'todas' }}}} aoMudar={{() => {{}}}} /><Lista encomendas={{{_L}}} hoje='2026-05-10' aoAvancar={{() => {{}}}} /></main>); expect(await _axe(container)).toEqual([]);", "A verificação de acessibilidade achou um problema.", "The accessibility check found a problem.")],
           [("Os dois são controlados: recebem tudo por props e não guardam estado.", "Both are controlled: they get everything through props and keep no state."), ("`e.target.value` do `<select>` é `string`. Prove: `SITUACOES.find(s => s === e.target.value) ?? 'todas'`.", "The `<select>`'s `e.target.value` is a `string`. Prove it: `STAGES.find(s => s === e.target.value) ?? 'all'`."), ("`aoMudar({ ...filtro, busca: e.target.value })`, e na lista `<ul aria-label=\"Encomendas\">` com `key={e.id}`.", "`onChange({ ...filter, query: e.target.value })`, and in the list `<ul aria-label=\"Jobs\">` with `key={j.id}`.")],
           ("Duas peças que não sabem de onde vêm os dados. Por isso servem em qualquer tela.", "Two pieces that do not know where the data comes from. That is why they fit any screen."), react=True, editaveis=["/Filtros.tsx", "/Lista.tsx"], principal="/Filtros.tsx", importa="import { Filtros } from './Filtros'; import { Lista } from './Lista';", criterio="componentes", opcoes={"noUncheckedIndexedAccess": True}, continua=True, exporta=True, mostra=False, quem="rosa"),
    codigo(("**Etapa 3, o formulário.** Campos `Cliente`, `Peça` e `Prazo (aaaa-mm-dd)`, e o botão `Encomendar`. Com erro: campo marcado, mensagem ligada a ele e foco no primeiro. Certo: chama `aoGuardar` com os textos sem espaço nas pontas; enquanto espera, o botão diz `Guardando...` e fica desabilitado. Deu certo, limpa os campos. Falhou, mostra o motivo num `role=\"alert\"` e **não** apaga nada.",
            "**Step 3, the form.** Fields `Customer`, `Piece` and `Deadline (yyyy-mm-dd)`, and the `Order` button. With errors: field marked, message linked to it and focus on the first. Right: calls `onSave` with the texts trimmed; while waiting, the button says `Saving...` and is disabled. It worked: clear the fields. It failed: show the reason in a `role=\"alert\"` and erase **nothing**."), {
        "/Formulario.tsx": _tarefa_form, "/encomendas.ts": DOMINIO}, {"/Formulario.tsx": FORM}, [
        ("teste", "const f = vi.fn(); render(<Formulario aoGuardar={f} />); await user.click(screen.getByRole('button', { name: '«Encomendar|Order»' })); const c = screen.getByLabelText('«Cliente|Customer»'); expect(c).toBeInvalid(); expect(c).toHaveFocus(); expect(c).toHaveAccessibleDescription(/\\w{4}/); expect(screen.getByLabelText(/^«Prazo|Deadline»/)).toBeInvalid(); expect(f).not.toHaveBeenCalled();", "Enviar vazio marca os campos, liga as mensagens com `aria-describedby` e leva o foco ao `Cliente`.", "Submitting empty marks the fields, links the messages with `aria-describedby` and moves focus to `Customer`."),
        ("teste", "render(<Formulario aoGuardar={async () => {}} />); await user.type(screen.getByLabelText('«Cliente|Customer»'), 'Rosa'); await user.type(screen.getByLabelText('«Peça|Piece»'), '«Lua|Moon»'); await user.type(screen.getByLabelText(/^«Prazo|Deadline»/), '2026-02-31{Enter}'); expect(screen.getByLabelText(/^«Prazo|Deadline»/)).toHaveFocus(); expect(screen.getByLabelText('«Cliente|Customer»')).not.toBeInvalid();", "31 de fevereiro não existe: só o prazo fica marcado, com o foco nele. Use `dataReal`.", "31 February does not exist: only the deadline is marked, with focus on it. Use `realDate`."),
        ("teste", "let ok = () => {}; const f = vi.fn((_n: unknown) => new Promise<void>(r => { ok = () => r(); })); render(<Formulario aoGuardar={f} />); await user.type(screen.getByLabelText('«Cliente|Customer»'), ' Rosa '); await user.type(screen.getByLabelText('«Peça|Piece»'), '«Lua|Moon»'); await user.type(screen.getByLabelText(/^«Prazo|Deadline»/), '2026-05-31{Enter}'); expect(f).toHaveBeenCalledWith({ cliente: 'Rosa', peca: '«Lua|Moon»', prazo: '2026-05-31' }); expect(screen.getByRole('button', { name: '«Guardando...|Saving...»' })).toBeDisabled(); await act(async () => ok()); await waitFor(() => expect(screen.getByLabelText('«Cliente|Customer»')).toHaveValue('')); expect(screen.getByRole('button', { name: '«Encomendar|Order»' })).toBeEnabled(); expect(screen.getByLabelText('«Cliente|Customer»')).not.toBeInvalid();", "Certo: guarda uma vez, mostra `Guardando...`, e no fim limpa os campos, sem erros à vista.", "Right: saves once, shows `Saving...`, and at the end clears the fields, with no errors in sight."),
        ("teste", "render(<Formulario aoGuardar={async () => { throw new Error('«sem conta|no account»'); }} />); await user.type(screen.getByLabelText('«Cliente|Customer»'), 'Rosa'); await user.type(screen.getByLabelText('«Peça|Piece»'), '«Lua|Moon»'); await user.type(screen.getByLabelText(/^«Prazo|Deadline»/), '2026-05-31{Enter}'); expect(await screen.findByRole('alert')).toHaveTextContent('«sem conta|no account»'); expect(screen.getByLabelText('«Cliente|Customer»')).toHaveValue('Rosa'); expect(screen.getByRole('button', { name: '«Encomendar|Order»' })).toBeEnabled();", "Falhou: o motivo num `role=\"alert\"`, o texto continua nos campos, e dá para tentar de novo.", "Failed: the reason in a `role=\"alert\"`, the text stays in the fields, and you can try again."),
        ("teste", "const { container } = render(<main><Formulario aoGuardar={async () => {}} /></main>); await user.click(screen.getByRole('button', { name: '«Encomendar|Order»' })); expect(await _axe(container)).toEqual([]);", "A verificação de acessibilidade achou um problema no formulário com erros.", "The accessibility check found a problem in the form with errors.")],
           [("São os mundos 8 e 9 juntos: rascunho, erros calculados, espera e falha.", "It is worlds 8 and 9 together: draft, computed errors, waiting and failure."), ("Três estados além do rascunho: `tentou`, `enviando` e `falha`. Ou um `useActionState`, se preferir.", "Three states besides the draft: `tried`, `pending` and `failure`. Or a `useActionState`, if you prefer."), ("`setEnviando(true); try { await aoGuardar(...); setNova(VAZIA); setTentou(false); } catch (x) { setFalha(...); } finally { setEnviando(false); }`", "`setPending(true); try { await onSave(...); setNewJob(EMPTY); setTried(false); } catch (x) { setFailure(...); } finally { setPending(false); }`")],
           ("Quem usa nunca perde o que digitou, e sempre sabe o que está acontecendo. Num produto, `<input type=\"date\">` abre o calendário do aparelho e entrega o mesmo `aaaa-mm-dd`, mas ainda vale provar: o valor pode vir vazio.", "Whoever uses it never loses what they typed, and always knows what is going on. In a product, `<input type=\"date\">` opens the device's calendar and hands over the same `yyyy-mm-dd`, but proving is still worth it: the value may come empty."), react=True, editaveis=["/Formulario.tsx"], principal="/Formulario.tsx", importa="import { Formulario } from './Formulario';", criterio="componentes", opcoes={"noUncheckedIndexedAccess": True}, continua=True, exporta=True, mostra=False, quem="rosa"),
    codigo(("**Etapa 4, a janela inteira.** Primeiro o gancho, em `useEncomendas.ts`: `useEncomendas(fonte)` busca, prova com `lerEncomendas` e devolve `{ tela, aviso, tentar, guardar, mover }`. `mover(id)` avança **já no clique** e chama `fonte.avancar(id)`; se ela recusar, desfaz e põe uma frase em `aviso`. Depois o `App`: `Abrindo as encomendas...` (`role=\"status\"`); falha (`role=\"alert\"`, com `Tentar de novo` e sem o erro cru); e pronto, com filtros, `1 de 3 encomendas` num `role=\"status\"`, lista, formulário e o `aviso` num `role=\"alert\"`. Registros ruins viram `Registros com problema, fora da lista: 3`. Guardar soma a encomenda, como aberta. Se o botão que tinha o foco sumir, leve o foco a algo que fica, como o título.",
            "**Step 4, the whole window.** First the hook, in `useJobs.ts`: `useJobs(source)` fetches, proves with `readJobs` and returns `{ screenState, notice, retry, save, move }`. `move(id)` advances **right at the click** and calls `source.advance(id)`; if it refuses, it undoes and puts a sentence in `notice`. Then `App`: `Opening the jobs...` (`role=\"status\"`); failure (`role=\"alert\"`, with `Try again` and without the raw error); and ready, with filters, `1 of 3 jobs` in a `role=\"status\"`, list, form and the `notice` in a `role=\"alert\"`. Bad records become `Records with problems, left out: 3`. Saving adds the job, as open. If the button that had focus vanishes, move focus to something that stays, such as the heading."), {
        "/useEncomendas.ts": _tarefa_hook, "/App.tsx": _tarefa_app, "/Filtros.tsx": FILTROS, "/Formulario.tsx": FORM, "/Lista.tsx": LISTA, "/encomendas.ts": DOMINIO, "/fonte.ts": FONTE}, {"/useEncomendas.ts": HOOK, "/App.tsx": APP}, [
        ("teste", f"const f = ({_F})([...{_L}, {{ id: 'd' }}]); const {{ result }} = renderHook(() => useEncomendas(f)); expect(result.current.tela).toEqual({{ tipo: 'carregando' }}); await waitFor(() => expect(result.current.tela.tipo).toBe('pronto')); if (result.current.tela.tipo === 'pronto') {{ expect(result.current.tela.encomendas).toHaveLength(3); expect(result.current.tela.invalidos).toEqual([4]); }}", "`useEncomendas(fonte)` começa em `carregando` e termina em `pronto`, com as três encomendas boas e a posição da ruim.", "`useJobs(source)` starts in `loading` and ends in `ready`, with the three good jobs and the position of the bad one."),
        ("teste", f"let no = () => {{}}; const f = ({_F})({_L}, undefined, () => new Promise<void>((_, r) => {{ no = () => r(new Error('409')); }})); const {{ result }} = renderHook(() => useEncomendas(f)); const s = () => result.current.tela.tipo === 'pronto' ? result.current.tela.encomendas.find(e => e.id === 'a')?.situacao : null; await waitFor(() => expect(s()).toBe('aberta')); act(() => {{ void result.current.mover('a'); }}); expect(s()).toBe('emObra'); await act(async () => no()); expect(s()).toBe('aberta'); expect(result.current.aviso).toMatch(/\\w{{4}}/); expect(result.current.aviso).not.toMatch(/409/);", "`mover('a')` precisa mudar a tela **antes** da resposta. Quando a fonte recusou, a encomenda não voltou a `aberta`, ou faltou uma frase em `aviso` (sem o erro cru).", "`move('a')` must change the screen **before** the reply. When the source refused, the job did not go back to `open`, or there was no sentence in `notice` (without the raw error)."),
        ("teste", "const f = { buscar: () => new Promise<string>(() => {}), guardar: async () => ({ id: 'n' }), avancar: async () => {} }; render(<App fonte={f} />); expect(screen.getByRole('status')).toHaveTextContent('«Abrindo as encomendas|Opening the jobs»'); expect(screen.getByRole('heading', { level: 1 })).toBeInTheDocument();", "Enquanto espera, o título e `Abrindo as encomendas...` num `role=\"status\"`.", "While waiting, the heading and `Opening the jobs...` in a `role=\"status\"`."),
        ("teste", f"const f = ({_F})({_L}); render(<App fonte={{f}} />); expect(await screen.findByRole('list', {{ name: '«Encomendas|Jobs»' }})).toBeInTheDocument(); expect(screen.getByRole('status')).toHaveTextContent('3 «de|of» 3'); await user.type(screen.getByLabelText('«Buscar|Search»'), 'rosa'); expect(screen.getAllByRole('listitem')).toHaveLength(1); expect(screen.getByRole('status')).toHaveTextContent('1 «de|of» 3');", "Com os dados, a lista aparece, e buscar `rosa` mostra `1 de 3 encomendas`.", "With the data, the list appears, and searching `rosa` shows `1 of 3 jobs`."),
        ("teste", f"const f = ({_F})({_L}); render(<App fonte={{f}} />); await user.click(await screen.findByRole('button', {{ name: '«Avançar Lua|Advance Moon»' }})); await user.click(screen.getByRole('button', {{ name: '«Avançar Lua|Advance Moon»' }})); expect(screen.queryByRole('button', {{ name: '«Avançar Lua|Advance Moon»' }})).toBeNull();", "Dois avanços levam a Lua de aberta a entregue.", "Two advances take the Moon from open to delivered."),
        ("teste", f"const f = ({_F})({_L}); render(<App fonte={{f}} />); const b = await screen.findByRole('button', {{ name: '«Avançar Sol|Advance Sun»' }}); await user.click(b); await waitFor(() => expect(screen.queryByRole('button', {{ name: '«Avançar Sol|Advance Sun»' }})).toBeNull()); expect(document.body).not.toHaveFocus(); await user.selectOptions(screen.getByLabelText('«Situação|Stage»'), '«Aberta|Open»'); await user.click(screen.getByRole('button', {{ name: '«Avançar Lua|Advance Moon»' }})); await waitFor(() => expect(screen.queryByRole('listitem')).toBeNull()); expect(document.body).not.toHaveFocus();", "O botão `Avançar` sumiu e levou o foco junto: quem usa teclado volta ao topo da página. Ponha `tabIndex={-1}` e um ref no título, e foque nele quando o botão for sumir (na última situação, ou com o filtro ligado).", "The `Advance` button vanished and took focus with it: keyboard users go back to the top of the page. Put `tabIndex={-1}` and a ref on the heading, and focus it when the button is about to vanish (at the last stage, or with the filter on)."),
        ("teste", f"const f = ({_F})({_L}, undefined, async () => {{ throw new Error('409'); }}); render(<App fonte={{f}} />); await user.click(await screen.findByRole('button', {{ name: '«Avançar Lua|Advance Moon»' }})); expect(await screen.findByRole('alert')).not.toHaveTextContent('409'); expect(screen.getAllByRole('listitem').find(x => x.textContent?.includes('«Lua|Moon»'))).toHaveTextContent('«Aberta|Open»');", "A fonte recusou o avanço: mostre o `aviso` num `role=\"alert\"`, e a Lua volta a `Aberta`.", "The source refused the advance: show the `notice` in a `role=\"alert\"`, and the Moon goes back to `Open`."),
        ("teste", f"const f = ({_F})([...{_L}, {{ id: 'd' }}]); render(<App fonte={{f}} />); expect(await screen.findByText(/«Registros com problema|Records with problems»/)).toHaveTextContent('4'); expect(screen.getAllByRole('listitem')).toHaveLength(3);", "O registro ruim vira um aviso com a posição, e as outras três continuam na lista.", "The bad record becomes a notice with its position, and the other three stay in the list."),
        ("teste", f"let n = 0; const f = {{ ...({_F})({_L}), buscar: async () => {{ if (n++ === 0) throw new Error('E_CRU'); return JSON.stringify({{ encomendas: {_L} }}); }} }}; render(<App fonte={{f}} />); expect(await screen.findByRole('alert')).not.toHaveTextContent('E_CRU'); await user.click(screen.getByRole('button', {{ name: '«Tentar de novo|Try again»' }})); expect(document.body).not.toHaveFocus(); expect(await screen.findByRole('list', {{ name: '«Encomendas|Jobs»' }})).toBeInTheDocument();", "Falhou: `role=\"alert\"` com uma frase para gente (o erro cru vai para o `console.error`), e `Tentar de novo` busca outra vez. O botão some ao ser clicado: foque o título antes de buscar.", "Failed: `role=\"alert\"` with a sentence for people (the raw error goes to `console.error`), and `Try again` fetches again. The button vanishes when clicked: focus the heading before fetching."),
        ("teste", f"const f = ({_F})({_L}); render(<App fonte={{f}} />); await user.type(await screen.findByLabelText('«Cliente|Customer»'), 'Clara'); await user.type(screen.getByLabelText('«Peça|Piece»'), '«Torre|Tower»'); await user.type(screen.getByLabelText(/^«Prazo|Deadline»/), '2026-06-01{{Enter}}'); expect(await screen.findByRole('button', {{ name: '«Avançar Torre|Advance Tower»' }})).toBeInTheDocument(); expect(screen.getByRole('status')).toHaveTextContent('4 «de|of» 4');", "Guardar chama `fonte.guardar`, usa o `id` que ela devolve e soma a encomenda como aberta: `4 de 4`.", "Saving calls `source.save`, uses the `id` it returns and adds the job as open: `4 of 4`."),
        ("teste", "let s: AbortSignal | null = null; const f = { buscar: (x: AbortSignal) => { s = x; return new Promise<string>(() => {}); }, guardar: async () => ({ id: 'n' }), avancar: async () => {} }; const { unmount } = render(<App fonte={f} />); unmount(); expect(s!.aborted).toBe(true);", "Quando a tela sai, a busca precisa ser cancelada.", "When the screen leaves, the fetch must be cancelled."),
        ("teste", f"const f = ({_F})({_L}); const {{ container }} = render(<App fonte={{f}} />); await screen.findByRole('list', {{ name: '«Encomendas|Jobs»' }}); expect(await _axe(container)).toEqual([]);", "A verificação de acessibilidade achou um problema na tela inteira.", "The accessibility check found a problem on the whole screen.")],
           [("Comece pelo gancho: a união `Tela`, o efeito da missão 9, e as três funções. Só depois a tela.", "Start with the hook: the `ScreenState` union, mission 9's effect, and the three functions. Only then the screen."), ("O que é estado: `tela`, `tentativa` e `aviso` no gancho, `filtro` no `App`. A lista visível é uma conta: `filtrar(tela.encomendas, filtro)`.", "What is state: `screenState`, `attempt` and `notice` in the hook, `filter` in `App`. The visible list is a calculation: `filterJobs(screenState.jobs, filter)`."), ("Para mudar a lista: `setTela(t => t.tipo === 'pronto' ? { ...t, encomendas: avancar(t.encomendas, id) } : t)`. No `catch` de `fonte.avancar`, a mesma coisa um passo para trás.", "To change the list: `setScreenState(t => t.kind === 'ready' ? { ...t, jobs: advance(t.jobs, id) } : t)`. In `source.advance`'s `catch`, the same thing one step back.")],
           ("A janela está viva: busca, prova, filtra, muda e recebe. Tente o cliente `ninguém` na prévia, para ver a recusa do servidor, e avance a `Porta do coro`, que ainda está no forno. Um passo a mais, por sua conta: leve o filtro ao endereço com o que fez na lição 2.", "The window is alive: it fetches, proves, filters, changes and receives. Try the customer `nobody` in the preview, to see the server refuse, and advance the `Choir door`, still in the kiln. One step further, on your own: take the filter to the address with what you did in lesson 2."), react=True, editaveis=["/useEncomendas.ts", "/App.tsx"], principal="/App.tsx", importa="import { App } from './App'; import { useEncomendas } from './useEncomendas';", criterio="validacao", opcoes={"noUncheckedIndexedAccess": True}, continua=True, exporta=True, quem="lumen"),
    codigo(("**Etapa 5, os testes.** Um teste para cada promessa do `App`, com a sua fonte falsa: **seis**, além do que já está lá. Seis versões quebradas esperam: o filtro que não filtra, o `Avançar` que não avança, a recusa que não desfaz, o registro ruim que some calado, a falha sem saída e a encomenda nova que se perde. Aja com `const user = userEvent.setup()`.",
            "**Step 5, the tests.** One test for each promise `App` makes, with your own fake source: **six**, besides the one already there. Six broken versions await: the filter that does not filter, the `Advance` that does not advance, the refusal that is not undone, the bad record that vanishes silently, the failure with no way out and the new job that gets lost. Act with `const user = userEvent.setup()`."), {
        "/App.test.tsx": TESTES, "/App.tsx": APP, "/useEncomendas.ts": HOOK, "/Filtros.tsx": FILTROS, "/Formulario.tsx": FORM, "/Lista.tsx": LISTA, "/encomendas.ts": DOMINIO, "/fonte.ts": FONTE}, {"/App.test.tsx": TESTES_OK}, [],
           [("Um teste por promessa da tela: filtrar, avançar, desfazer, avisar, recuperar, guardar.", "One test per promise the screen makes: filter, advance, undo, report, recover, save."), ("Crie a fonte **fora** do JSX: `const f = fonte([LUA]); render(<App fonte={f} />)`. Uma fonte nova a cada render recomeça a busca.", "Create the source **outside** the JSX: `const f = source([MOON]); render(<App source={f} />)`. A new source on each render restarts the fetch."), ("Falha: `{ ...fonte([LUA]), buscar: async () => { throw new Error('x'); } }`, e `await screen.findByRole('alert')`.", "Failure: `{ ...source([MOON]), load: async () => { throw new Error('x'); } }`, and `await screen.findByRole('alert')`.")],
           ("Todas as promessas com guarda. Agora dá para mudar o miolo sem medo.", "Every promise under guard. Now you can change the insides without fear."), react=True, editaveis=["/App.test.tsx"], principal="/App.test.tsx", testes=["/App.test.tsx"], minTestes=7, criterio="validacao", opcoes={"noUncheckedIndexedAccess": True}, continua=True, exporta=True, mostra=False, quem="lumen", mutantes=[
               ("/App.tsx", APP.replace("= filtrar(encomendas, filtro);", "= filtrar(encomendas, { busca: '', situacao: 'todas' });"), "O filtro não filtra mais, e os testes passaram. Digite em `Buscar` e conte os itens.", "The filter no longer filters, and the tests passed. Type in `Search` and count the items."),
               ("/App.tsx", APP.replace("void mover(id);", ""), "`Avançar` não faz nada, e nenhum teste viu. Clique e confira a situação.", "`Advance` does nothing, and no test saw it. Click it and check the stage."),
               ("/App.tsx", APP.replace("invalidos.length > 0 &&", "false &&"), "O aviso dos registros com problema sumiu. Use uma fonte com um registro sem prazo.", "The notice about bad records is gone. Use a source with a record that has no deadline."),
               ("/useEncomendas.ts", HOOK.replace("setTela({ tipo: 'falhou' });", ""), "A busca falha e a tela fica em “Abrindo” para sempre. Teste uma fonte que lança erro.", "The fetch fails and the screen says “Opening” forever. Test a source that throws."),
               ("/useEncomendas.ts", HOOK.replace("      «trocar|swap»((todas) => recuar(todas, id));\n", ""), "A fonte recusou o avanço, e a tela continuou dizendo que avançou. Teste uma fonte cujo `avancar` lança erro.", "The source refused the advance, and the screen went on saying it advanced. Test a source whose `advance` throws."),
               ("/useEncomendas.ts", HOOK.replace("    const { id } = await fonte.guardar(nova);\n", "    await fonte.guardar(nova);\n").replace("[...todas, { ...nova, id, situacao: 'aberta' }]", "todas"), "A encomenda nova foi guardada e não apareceu na lista. Preencha o formulário no teste.", "The new job was saved and never appeared in the list. Fill in the form in the test.")]),
    codigo(("**Etapa 6, a placa na porta.** Escreva o `README.md` para quem nunca viu o projeto: o que é e para quem, como instalar, rodar e testar (`npm install`, `npm run dev`, `npm test`), o que faz, **por que** você decidiu ao menos duas coisas, e o que ainda não funciona. Diga que os dados são simulados. A máquina confere só a estrutura, não lê o sentido: essa parte é com você.",
            "**Step 6, the sign on the door.** Write the `README.md` for someone who has never seen the project: what it is and who it is for, how to install, run and test (`npm install`, `npm run dev`, `npm test`), what it does, **why** you decided at least two things, and what does not work yet. Say that the data is simulated. The machine only checks the structure, it does not read the meaning: that part is up to you."), {
        "/README.md": LEIAME, "/App.tsx": APP, "/useEncomendas.ts": HOOK, "/Filtros.tsx": FILTROS, "/Formulario.tsx": FORM, "/Lista.tsx": LISTA, "/encomendas.ts": DOMINIO, "/fonte.ts": FONTE, "/App.test.tsx": TESTES_OK}, {"/README.md": LEIAME_OK}, [
        ("!texto", ("Escreva uma ou duas frases", "Write one or two sentences"), "A apresentação ainda é o texto do modelo. Troque por uma ou duas frases suas.", "The introduction is still the template's text. Replace it with a sentence or two of your own."),
        ("texto", r"npm install.*npm run dev", "Em “Como rodar”, ponha `npm install` e depois `npm run dev`.", "Under “How to run”, put `npm install` and then `npm run dev`."),
        ("texto", r"npm (run )?test\b", "Falta dizer como rodar os testes: `npm test`.", "How to run the tests is missing: `npm test`."),
        ("texto", r"\n[-*] [^\n]{10,}\n+[-*] [^\n]{10,}", "Liste o que a janela faz em ao menos dois itens, com `- `.", "List what the window does in at least two items, with `- `."),
        ("texto", (r"(\n## [^\n]+.*?){4}", r"(\n## [^\n]+.*?){4}"), "Mantenha as quatro seções do modelo, cada uma com o seu título `## `: quem procura “Como rodar” vai direto.", "Keep the template's four sections, each with its `## ` heading: whoever looks for “How to run” goes straight to it."),
        ("texto", (r"## Decis[^\n]*\n(?:(?!\n## ).)*?[-*] (?:(?!\n[-*] |\n## ).)*?\b(porque|por isso|para que|em vez de)\b(?:(?!\n## ).)*?\n[-*] (?:(?!\n[-*] |\n## ).)*?\b(porque|por isso|para que|em vez de)\b", r"## Decis[^\n]*\n(?:(?!\n## ).)*?[-*] (?:(?!\n[-*] |\n## ).)*?\b(because|so that|instead of|therefore)\b(?:(?!\n## ).)*?\n[-*] (?:(?!\n[-*] |\n## ).)*?\b(because|so that|instead of|therefore)\b"), "Em “Decisões”, dois itens com `- `, cada um com o motivo: `porque`, `por isso`, `para que` ou `em vez de`. O código mostra o quê; só você sabe o porquê.", "Under “Decisions”, two items with `- `, each with its reason: `because`, `so that`, `therefore` or `instead of`. The code shows what; only you know why."),
        ("texto", (r"## Limites[^\n]*\n(?:(?!\n## ).)*?[-*] [^\n]{10,}", r"## Known[^\n]*\n(?:(?!\n## ).)*?[-*] [^\n]{10,}"), "Em “Limites conhecidos”, ponha ao menos um item com `- `. Quem usa prefere saber antes.", "Under “Known limits”, put at least one item with `- `. People would rather know beforehand."),
        ("texto", ("simulad", "simulated"), "Diga em “Limites conhecidos” que a fonte de dados é simulada. Esconder isso engana quem lê.", "Say under “Known limits” that the data source is simulated. Hiding it misleads the reader."),
        ("texto", r"^(?=(.*?\w+){70})", "Está curto demais para quem nunca viu o projeto. Conte um pouco mais, em 70 palavras ou mais.", "It is too short for someone who has never seen the project. Say a little more, in 70 words or more.")],
           [("Imagine a pessoa com a pasta aberta e nenhuma explicação. Qual é a primeira pergunta dela?", "Picture someone with the folder open and no explanation. What is their first question?"), ("Um título, uma frase, e as seções do modelo, cada uma com duas ou três linhas.", "A heading, a sentence, and the template's sections, each with two or three lines."), ("Decisão com motivo: “As regras ficam em `encomendas.ts`, sem React, porque assim se testam sem tela.”", "A decision with a reason: “The rules live in `jobs.ts`, with no React, because that way they are tested without a screen.”")],
           ("Projeto pronto: compila, funciona, se explica e se defende sozinho. Baixe e rode no seu computador. Antes de mostrar a alguém, releia e pergunte: quem nunca viu entende a primeira frase? Os comandos funcionam numa pasta limpa? Os motivos são os seus de verdade? Falta algum limite que você conhece? Esta janela é sua.", "Project finished: it compiles, works, explains itself and defends itself. Download it and run it on your computer. Before showing it to anyone, read it again and ask: does a newcomer understand the first sentence? Do the commands work in a clean folder? Are the reasons really yours? Is there a limit you know and left out? This window is yours."), react=True, editaveis=["/README.md"], principal="/App.tsx", criterio="clareza", continua=True, exporta=True, quem="lumen"),
], ("Uma obra termina quando outra pessoa consegue abrir, entender e mudar.", "A work is finished when someone else can open it, understand it and change it."), quem="lumen")
DESAFIO["projeto"] = True
