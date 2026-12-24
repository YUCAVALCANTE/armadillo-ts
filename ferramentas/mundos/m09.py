"""Mundo 09 · Window: espera, erro, dado que ninguém garante e corridas. A janela dá para fora, e o tempo lá fora muda."""
from base import P, T, banca, classificar, codigo, encaixe, escolha, glossario, ideia, licao, linha, op, ordenar

glossario({"leitura": "reading", "lua": "moon", "rede": "network", "carregando": "loading", "pronto": "ready", "falhou": "failed", "vazio": "empty", "tela": "screenState", "mensagem": "message", "catalogo": "catalogue", "buscar": "load", "resposta": "reply", "sinal": "signal", "peca": "piece", "invalidos": "invalid", "invalido": "invalid", "motivo": "reason", "posicao": "position", "bruto": "raw", "lerPeca": "readPiece", "lerCatalogo": "readCatalogue",
           "tentar": "retry", "termo": "term", "atual": "current", "consulta": "query", "situacao": "stage", "carregar": "fetchAll", "tipo": "kind", "recarregar": "reload", "tentativa": "attempt", "fonte": "source", "usarDados": "useData", "ler": "read", "protecao": "guard", "problema": "problem", "problemas": "problems", "certo": "ok", "id": "id", "aviso": "notice", "cancelado": "cancelled", "ignorar": "ignore", "controle": "controller", "baixar": "download", "barreira": "boundary", "quebrou": "broke", "atrasado": "delayed", "chegou": "arrived", "guardado": "kept", "de": "from", "mostrar": "show", "espera": "wait"})

MUNDO = {"numero": "09", "nome": "Window", "lugar": "m09",
         "titulo": P("Janela", "Window"),
         "abertura": P("Aqui a catedral se abre para fora. Dados demoram, faltam, chegam trocados. A tela precisa contar a verdade em cada caso.", "Here the cathedral opens to the outside. Data is late, missing or mixed up. The screen must tell the truth in every case."),
         "competencia": P("Modelar carregamento, vazio, falha e sucesso, validar dados externos com `unknown`, evitar respostas fora de ordem e isolar a busca num hook tipado", "Model loading, empty, failure and success, validate outside data with `unknown`, avoid out-of-order replies and isolate fetching in a typed hook")}

TELA = """
type Peca = { id: string; nome: string };
type Tela =
  | { tipo: 'carregando' }
  | { tipo: 'falhou'; mensagem: string }
  | { tipo: 'pronto'; pecas: readonly Peca[] };
"""

LICOES = [
    licao(("Enquanto não chega", "Until it arrives"), 11, [
        ideia(("A espera também é um estado", "Waiting is a state too"), [
            ("Uma busca passa por **carregando** e termina em **pronto** ou **falhou**. Com três `useState` soltos (`carregando`, `erro`, `dados`), dá para mostrar o giro e o erro ao mesmo tempo. Com a união do mundo 4, não dá.",
             "A fetch goes through **loading** and ends in **ready** or **failed**. With three loose `useState`s (`loading`, `error`, `data`), you can show the spinner and the error at once. With world 4's union, you cannot."),
            ("E há um quarto caso que quase todo mundo esquece: **pronto e vazio**. “Nenhuma peça” é uma resposta. Uma tela em branco parece defeito.",
             "And there is a fourth case almost everyone forgets: **ready and empty**. “No pieces” is an answer. A blank screen looks like a defect.")],
            termo=(("Estado assíncrono", "Async state"), ("Os momentos de uma busca: esperando, falhou, chegou.", "The moments of a fetch: waiting, failed, arrived.")), **T(TELA)),
        ideia(("Quem não vê também espera", "Those who cannot see wait too"), [
            ("O giro é só visual. Um `role=\"status\"` anuncia a mudança com calma; `role=\"alert\"` interrompe, e fica para a falha. E a falha precisa dizer o que **fazer**: tentar de novo é um botão, não um conselho.",
             "A spinner is purely visual. A `role=\"status\"` announces the change politely; `role=\"alert\"` interrupts, and is for failure. And a failure must say what to **do**: trying again is a button, not advice."),
            ("“Error 500” é para o registro da equipe. Para a pessoa: “Não conseguimos abrir o catálogo. Tente de novo.”",
             "“Error 500” is for the team's log. For the person: “We could not open the catalogue. Try again.”")],
            quem="rosa"),
    ], [
        encaixe(("Quais telas podem existir?", "Which screens can exist?"), TELA, [
            ("{ tipo: 'carregando' }", True, "Esperando: não há mais nada a dizer.", "Waiting: there is nothing else to say."),
            ("{ tipo: 'pronto', pecas: [] }", True, "Chegou, e não havia nada. É diferente de ainda não ter chegado.", "It arrived, and there was nothing. That differs from not having arrived yet."),
            ("{ tipo: 'falhou', mensagem: '«Sem conexão|No connection»', pecas: [] }", False, "Falhou e trouxe peças? Contradição: `pecas` não existe nesse caso.", "It failed and brought pieces? A contradiction: `pieces` does not exist in that case."),
            ("{ tipo: 'pronto' }", False, "Pronto com quê? As peças são obrigatórias aqui.", "Ready with what? The pieces are required here."),
            ("{ tipo: 'falhou', mensagem: '«Sem conexão|No connection»' }", True, "A falha com o que dizer sobre ela.", "The failure, with something to say about it."),
            ("{ tipo: 'carregando', pecas: [{ id: 'a', nome: '«Lua|Moon»' }] }", False, "Este tipo não prevê “atualizando, com as peças antigas à vista”. Se a tela precisar, crie o caso.", "This type does not foresee “refreshing, with the old pieces on view”. If the screen needs it, create the case.")],
                [("Leia o `tipo` e confira só os campos daquele caso.", "Read the `kind` and check only that case's fields."), ("Vazio é uma lista `[]`, não a falta dela.", "Empty is a `[]` list, not its absence."), ("Cabem três: carregando, pronto com `[]` e falhou com mensagem.", "Three fit: loading, ready with `[]` and failed with a message.")],
                ("O último é um caso real: `{ tipo: 'pronto'; pecas; atualizando: boolean }` seria uma boa saída.", "The last is a real case: `{ kind: 'ready'; pieces; refreshing: boolean }` would be a good way out.")),
        codigo(("Escreva `Catalogo`, que recebe a `tela` e desenha cada caso: carregando, um `role=\"status\"` com `Abrindo o catálogo...`; falhou, um `role=\"alert\"` com a mensagem e um botão `Tentar de novo`; vazio, `Nenhuma peça por aqui.`; com peças, a lista.",
                "Write `Catalogue`, which takes the `screenState` and draws each case: loading, a `role=\"status\"` with `Opening the catalogue...`; failed, a `role=\"alert\"` with the message and a `Try again` button; empty, `No pieces here.`; with pieces, the list."), TELA.replace("type ", "export type ") + """
export function Catalogo({ tela, tentar }: { tela: Tela; tentar: () => void }) {
  if (tela.tipo === 'pronto') return <ul>{tela.pecas.map((p) => <li key={p.id}>{p.nome}</li>)}</ul>;
  return null;
}

export const Mostra = () => (
  <>
    <Catalogo tela={{ tipo: 'carregando' }} tentar={() => {}} />
    <Catalogo tela={{ tipo: 'falhou', mensagem: '«Não conseguimos abrir o catálogo.|We could not open the catalogue.»' }} tentar={() => {}} />
    <Catalogo tela={{ tipo: 'pronto', pecas: [{ id: 'a', nome: '«Lua|Moon»' }] }} tentar={() => {}} />
  </>
);
""", TELA.replace("type ", "export type ") + """
export function Catalogo({ tela, tentar }: { tela: Tela; tentar: () => void }) {
  return (
    <section>
      <p role="status">{tela.tipo === 'carregando' && '«Abrindo o catálogo...|Opening the catalogue...»'}</p>
      {tela.tipo === 'falhou' && (
        <div role="alert">
          <p>{tela.mensagem}</p>
          <button type="button" onClick={tentar}>«Tentar de novo|Try again»</button>
        </div>
      )}
      {tela.tipo === 'pronto' && tela.pecas.length === 0 && <p>«Nenhuma peça por aqui.|No pieces here.»</p>}
      {tela.tipo === 'pronto' && tela.pecas.length > 0 && <ul>{tela.pecas.map((p) => <li key={p.id}>{p.nome}</li>)}</ul>}
    </section>
  );
}

export const Mostra = () => (
  <>
    <Catalogo tela={{ tipo: 'carregando' }} tentar={() => {}} />
    <Catalogo tela={{ tipo: 'falhou', mensagem: '«Não conseguimos abrir o catálogo.|We could not open the catalogue.»' }} tentar={() => {}} />
    <Catalogo tela={{ tipo: 'pronto', pecas: [{ id: 'a', nome: '«Lua|Moon»' }] }} tentar={() => {}} />
  </>
);
""", [("teste", "render(<Catalogo tela={{ tipo: 'carregando' }} tentar={() => {}} />); expect(screen.getByRole('status')).toHaveTextContent('«Abrindo o catálogo|Opening the catalogue»'); expect(screen.queryByRole('list')).toBeNull();", "Carregando: um `role=\"status\"` com `Abrindo o catálogo...`, e nenhuma lista.", "Loading: a `role=\"status\"` with `Opening the catalogue...`, and no list."),
      ("teste", "const f = vi.fn(); render(<Catalogo tela={{ tipo: 'falhou', mensagem: 'xyz' }} tentar={f} />); expect(screen.getByRole('alert')).toHaveTextContent('xyz'); await user.click(screen.getByRole('button', { name: '«Tentar de novo|Try again»' })); expect(f).toHaveBeenCalledTimes(1);", "Falhou: um `role=\"alert\"` com a mensagem recebida, e o botão `Tentar de novo` chama `tentar`.", "Failed: a `role=\"alert\"` with the given message, and the `Try again` button calls `retry`."),
      ("teste", "const { container } = render(<Catalogo tela={{ tipo: 'pronto', pecas: [] }} tentar={() => {}} />); expect(container).toHaveTextContent('«Nenhuma peça por aqui.|No pieces here.»'); expect(screen.queryByRole('list')).toBeNull();", "Vazio: diga `Nenhuma peça por aqui.`, sem lista vazia.", "Empty: say `No pieces here.`, with no empty list."),
      ("teste", "render(<Catalogo tela={{ tipo: 'pronto', pecas: [{ id: 'a', nome: 'x' }, { id: 'b', nome: 'y' }] }} tentar={() => {}} />); expect(screen.getAllByRole('listitem')).toHaveLength(2); expect(screen.queryByRole('status')?.textContent ?? '').toBe(''); expect(screen.queryByRole('alert')).toBeNull();", "Com duas peças: dois itens, sem aviso de espera nem de erro.", "With two pieces: two items, with no waiting or error notice.")],
               [("Quantas telas diferentes há? Conte o vazio.", "How many different screens are there? Count the empty one."), ("Deixe o `role=\"status\"` sempre na tela e mude só o texto dele: uma região que nasce já com texto nem sempre é lida. Depois, um pedaço para cada `tela.tipo`.", "Keep the `role=\"status\"` always on screen and change only its text: a region born with text is not always read out. Then, one part for each `screenState.kind`."), ("`<div role=\"alert\"><p>{tela.mensagem}</p><button type=\"button\" onClick={tentar}>Tentar de novo</button></div>`", "`<div role=\"alert\"><p>{screenState.message}</p><button type=\"button\" onClick={retry}>Try again</button></div>`")],
               ("Quatro telas honestas, e nenhuma em branco. O componente nem sabe de onde os dados vêm, e por isso é tão fácil de testar.", "Four honest screens, none of them blank. The component does not even know where the data comes from, which is why it is so easy to test."), pecas=["tela.tipo === 'pronto' &&", "role=\"status\"", "role=\"alert\"", "onClick={tentar}"], react=True),
        escolha(("O código faz `const r = await fetch('/pecas'); const dados = await r.json();` dentro de um `try`. O servidor responde **404** com uma página de erro em JSON. O que acontece?", "The code does `const r = await fetch('/pieces'); const data = await r.json();` inside a `try`. The server answers **404** with an error page in JSON. What happens?"), [
            op("Nada falha: `dados` recebe o JSON do erro, como se fosse o catálogo", "Nothing fails: `data` gets the error's JSON, as if it were the catalogue", "Isso. `fetch` só rejeita quando a **rede** falha. Confira `r.ok` antes de ler.", "Yes. `fetch` only rejects when the **network** fails. Check `r.ok` before reading.", ok=True),
            op("O `fetch` rejeita, e o `catch` recebe um erro com o número 404", "`fetch` rejects, and the `catch` gets an error with the number 404", "É o que quase todo mundo espera. O 404 é uma resposta, e a promessa se cumpre.", "It is what nearly everyone expects. A 404 is a response, and the promise is fulfilled."),
            op("O `json()` rejeita, porque só lê corpo de resposta com status 200", "`json()` rejects, because it only reads bodies from a 200 response", "Ele lê qualquer corpo que seja JSON válido.", "It reads any body that is valid JSON."),
            op("O TypeScript impede: falta tratar `r.ok` antes de chamar `json()`", "TypeScript prevents it: `r.ok` must be handled before calling `json()`", "O tipo `Response` não obriga. Seria bom, mas ele cala.", "The `Response` type does not force it. It would be nice, but it stays silent.")],
                [("O servidor respondeu alguma coisa?", "Did the server answer anything?"), ("Se respondeu, a rede funcionou. O que `fetch` considera falha?", "If it did, the network worked. What does `fetch` count as failure?"), ("Só a falta de resposta. `if (!r.ok) throw new Error(...)` é por sua conta.", "Only the lack of an answer. `if (!r.ok) throw new Error(...)` is up to you.")],
                ("Três falhas diferentes: a rede caiu, o servidor recusou, o corpo veio errado. As três precisam virar `falhou`.", "Three different failures: the network dropped, the server refused, the body came wrong. All three must become `failed`."), quem="lumen"),
        codigo(("Escreva `baixar(url, sinal)`, a porta da rede. Ela chama `fetch` repassando o `sinal`. Resposta fora da faixa 200 a 299 **lança** um erro que diga o número, como `O servidor respondeu 404`. Do contrário, devolve o JSON, com o tipo honesto: `Promise<unknown>`.",
                "Write `download(url, signal)`, the network's door. It calls `fetch` passing the `signal` on. A response outside the 200 to 299 range **throws** an error saying the number, such as `The server answered 404`. Otherwise it returns the JSON, with the honest type: `Promise<unknown>`."), """
export async function baixar(url: string, sinal: AbortSignal) {
  const resposta = await fetch(url);
  return resposta.json();
}
""", """
export async function baixar(url: string, sinal: AbortSignal): Promise<unknown> {
  const resposta = await fetch(url, { signal: sinal });
  if (!resposta.ok) throw new Error(`«O servidor respondeu|The server answered» ${resposta.status}`);
  return resposta.json();
}
""", [
            ("tipo", "type _a = Vale<Igual<ReturnType<typeof baixar>, Promise<unknown>>>;", "`json()` devolve `any`, e ele escapou. Anote o retorno: `Promise<unknown>`.", "`json()` returns `any`, and it leaked out. Annotate the return: `Promise<unknown>`."),
            ("teste", "const f = vi.fn(async () => new Response('[1, 2]')); globalThis.fetch = f as never; const c = new AbortController(); expect(await baixar('/x', c.signal)).toEqual([1, 2]); expect((f.mock.calls as unknown[][])[0][0]).toBe('/x'); expect(((f.mock.calls as unknown[][])[0][1] as RequestInit | undefined)?.signal).toBe(c.signal);", "Peça a `url` recebida e repasse o `sinal`: `fetch(url, { signal: sinal })`. Sem isso, cancelar não cancela nada.", "Request the `url` you were given and pass the `signal` on: `fetch(url, { signal: signal })`. Without it, cancelling cancels nothing."),
            ("teste", "for (const s of [404, 500, 403]) { globalThis.fetch = (async () => new Response('{\"«erro|error»\": true}', { status: s })) as never; let m = ''; try { await baixar('/x', new AbortController().signal); } catch (x) { m = String(x); } expect(m).toContain(String(s)); }", "Um 404 com corpo JSON passou como se fosse o catálogo. Confira `resposta.ok` e lance com o número.", "A 404 with a JSON body got through as if it were the catalogue. Check `reply.ok` and throw with the number."),
            ("teste", "globalThis.fetch = (async () => { throw new TypeError('«sem rede|offline»'); }) as never; let m = ''; try { await baixar('/x', new AbortController().signal); } catch (x) { m = String(x); } expect(m).toContain('«sem rede|offline»');", "Quando a rede cai, deixe o erro do `fetch` passar: quem chamou decide o que mostrar.", "When the network drops, let `fetch`'s error through: the caller decides what to show.")],
               [("Três coisas: o sinal, o status e o tipo.", "Three things: the signal, the status and the type."), ("`resposta.ok` é verdadeiro de 200 a 299.", "`reply.ok` is true from 200 to 299."), ("`` if (!resposta.ok) throw new Error(`O servidor respondeu ${resposta.status}`); ``", "`` if (!reply.ok) throw new Error(`The server answered ${reply.status}`); ``")],
               ("Toda busca do aplicativo passa por aqui, e quem recebe é obrigado a provar o `unknown`. Num projeto grande, é também onde entram o tempo limite (`AbortSignal.timeout`) e o cabeçalho de quem está conectado.", "Every request in the application goes through here, and whoever receives it is forced to prove the `unknown`. In a big project, this is also where the time limit (`AbortSignal.timeout`) and the signed-in person's header go."), pecas=["{ signal: sinal }", "!resposta.ok", "${resposta.status}", "Promise<unknown>"], quem="lumen"),
    ], ("Carregando, vazio, falhou e pronto: quatro telas, uma por vez.", "Loading, empty, failed and ready: four screens, one at a time."), quem="rosa"),

    licao(("O que vem de fora", "What comes from outside"), 13, [
        ideia(("Uma porta só", "A single door"), [
            ("`r.json()` devolve `Promise<any>`: o compilador aceita qualquer coisa que você diga sobre ele. Escreva `const dados: unknown = await r.json()` e passe por uma função que **prova**. Desse ponto para dentro, os tipos valem.",
             "`r.json()` returns `Promise<any>`: the compiler accepts whatever you say about it. Write `const data: unknown = await r.json()` and pass it through a function that **proves**. From that point inwards, the types hold."),
            ("Vale para tudo que entra: rede, `localStorage`, endereço da página, mensagem de outra janela, arquivo.",
             "It goes for everything that comes in: network, `localStorage`, the page address, a message from another window, a file.")],
            termo=(("Validação na fronteira", "Validation at the boundary"), ("Provar a forma do dado no ponto em que ele entra no programa.", "Proving the data's shape at the point where it enters the program."))),
        ideia(("Um registro ruim não condena o resto", "One bad record does not doom the rest"), [
            ("Num catálogo de 200 peças, uma sem preço não deve derrubar as outras 199. Nem deve sumir calada, nem virar preço 0. Separe: as boas para a lista, as ruins para um **aviso** com a posição e o motivo.",
             "In a catalogue of 200 pieces, one with no price should not bring down the other 199. Nor should it vanish silently, nor become price 0. Split them: the good ones to the list, the bad ones to a **notice** with position and reason."),
            ("Em projetos maiores, uma biblioteca de esquema (Zod, Valibot, ArkType) escreve essa prova e tira o tipo do esquema: `type Peca = z.infer<typeof Peca>`. O princípio é o mesmo, e agora você sabe o que ela faz por você.",
             "In bigger projects, a schema library (Zod, Valibot, ArkType) writes this proof and derives the type from the schema: `type Piece = z.infer<typeof Piece>`. The principle is the same, and now you know what it does for you.")],
            quem="lumen", **T("""
type Peca = { nome: string; preco: number };

function lerPeca(bruto: unknown): Peca | null {
  if (typeof bruto !== 'object' || bruto === null) return null;
  if (!('nome' in bruto) || typeof bruto.nome !== 'string') return null;
  if (!('preco' in bruto) || typeof bruto.preco !== 'number') return null;
  return { nome: bruto.nome, preco: bruto.preco }; // só o que foi provado || only what was proved
}
""")),
    ], [
        classificar(("De onde vem cada dado? Precisa ser provado?", "Where does each piece of data come from? Does it need proving?"),
                    [("prova", "Prove na entrada", "Prove on entry"), ("confia", "O compilador já garante", "The compiler already guarantees it")], [
            ("O corpo de uma resposta do **nosso** servidor", "The body of a response from **our** server", "prova", "Ele muda em outra data, e o navegador pode estar com o código antigo.", "It changes on another date, and the browser may be running old code."),
            ("Um objeto escrito neste arquivo com `satisfies Config`", "An object written in this file with `satisfies Config`", "confia", "Nasceu e foi conferido aqui dentro.", "It was born and checked in here."),
            ("O que você mesmo gravou no `localStorage` na semana passada", "What you yourself stored in `localStorage` last week", "prova", "A versão de semana passada gravou em outro formato. E a pessoa pode editar.", "Last week's version stored another format. And the person can edit it."),
            ("O `?pagina=3` do endereço da página", "The `?page=3` in the page address", "prova", "Qualquer um digita `?pagina=abacate`.", "Anyone can type `?page=avocado`."),
            ("A `peca` que `Janela` passa para `PainelPeca`", "The `piece` that `Window` passes to `PiecePane`", "confia", "Já passou pela porta. Provar outra vez em cada componente é ruído.", "It already went through the door. Proving it again in each component is noise."),
            ("Um arquivo `.json` que a pessoa escolheu enviar", "A `.json` file the person chose to upload", "prova", "Pode ser qualquer coisa com esse nome.", "It could be anything with that name.")],
                    [("O compilador viu este valor nascer?", "Did the compiler see this value being born?"), ("Se ele veio por rede, disco, endereço ou pessoa, não viu.", "If it came by network, disk, address or person, it did not."), ("Só o objeto deste arquivo e a prop entre componentes dispensam prova.", "Only the object in this file and the prop between components need no proof.")],
                    ("Prove uma vez, na porta. Depois confie.", "Prove once, at the door. Then trust.")),
        codigo(("Escreva `lerCatalogo(bruto: unknown)`. Se não for uma lista, devolva `{ certo: false, motivo }`. Se for, `{ certo: true, pecas, invalidos }`: as peças boas (`id` e `nome` não vazios, `preco` finito e maior ou igual a 0) e, para cada ruim, a `posicao` (a partir de 1) e um `motivo` que cite o **campo** errado. Não corrija nada: `'90'` não é número.",
                "Write `readCatalogue(raw: unknown)`. If it is not a list, return `{ ok: false, reason }`. If it is, `{ ok: true, pieces, invalid }`: the good pieces (non-empty `id` and `name`, `price` finite and 0 or more) and, for each bad one, the `position` (from 1) and a `reason` naming the wrong **field**. Do not fix anything: `'90'` is not a number."), """
export type Peca = { id: string; nome: string; preco: number };
export type Invalido = { posicao: number; motivo: string };
export type Leitura =
  | { certo: true; pecas: Peca[]; invalidos: Invalido[] }
  | { certo: false; motivo: string };

export function lerCatalogo(bruto: unknown): Leitura {
  return { certo: true, pecas: bruto as Peca[], invalidos: [] };
}

console.log(lerCatalogo([{ id: 'a', nome: '«Lua|Moon»', preco: 0 }, { id: 'b', nome: '«Sol|Sun»' }, { id: 'c', nome: '«Mar|Sea»', preco: '90' }]));
""".replace("Leitura", "«Leitura|Reading»"), """
export type Peca = { id: string; nome: string; preco: number };
export type Invalido = { posicao: number; motivo: string };
export type Leitura =
  | { certo: true; pecas: Peca[]; invalidos: Invalido[] }
  | { certo: false; motivo: string };

const ehTexto = (x: unknown): x is string => typeof x === 'string' && x.trim() !== '';

function lerPeca(bruto: unknown): Peca | string {
  if (typeof bruto !== 'object' || bruto === null) return '«não é um registro|not a record»';
  if (!('id' in bruto) || !ehTexto(bruto.id)) return '«id ausente ou vazio|id missing or empty»';
  if (!('nome' in bruto) || !ehTexto(bruto.nome)) return '«nome ausente ou vazio|name missing or empty»';
  if (!('preco' in bruto) || typeof bruto.preco !== 'number' || !Number.isFinite(bruto.preco) || bruto.preco < 0) return '«preco ausente ou inválido|price missing or invalid»';
  return { id: bruto.id, nome: bruto.nome, preco: bruto.preco };
}

export function lerCatalogo(bruto: unknown): Leitura {
  if (!Array.isArray(bruto)) return { certo: false, motivo: '«O catálogo não veio como lista.|The catalogue did not come as a list.»' };
  const pecas: Peca[] = [];
  const invalidos: Invalido[] = [];
  bruto.forEach((item: unknown, i) => {
    const lida = lerPeca(item);
    if (typeof lida === 'string') invalidos.push({ posicao: i + 1, motivo: lida });
    else pecas.push(lida);
  });
  return { certo: true, pecas, invalidos };
}

console.log(lerCatalogo([{ id: 'a', nome: '«Lua|Moon»', preco: 0 }, { id: 'b', nome: '«Sol|Sun»' }, { id: 'c', nome: '«Mar|Sea»', preco: '90' }]));
""".replace("Leitura", "«Leitura|Reading»").replace("ehTexto", "«ehTexto|isText»").replace("lida", "«lida|parsed»"), [
        ("teste", "for (const x of [null, undefined, {}, 'x', 7, { pecas: [] }]) expect(lerCatalogo(x).certo).toBe(false);", "O que não é lista devolve `certo: false`: objeto, texto, número e `null`.", "What is not a list returns `ok: false`: object, text, number and `null`."),
        ("teste", "expect(lerCatalogo([{ id: 'a', nome: 'x', preco: 0 }])).toEqual({ certo: true, pecas: [{ id: 'a', nome: 'x', preco: 0 }], invalidos: [] });", "Uma peça boa, com preço 0, precisa passar.", "A good piece, with price 0, must pass."),
        ("teste", "const r = lerCatalogo([{ id: 'a', nome: 'x', preco: 1 }, { id: 'b', nome: 'y' }, { id: 'c', nome: 'z', preco: 2 }]); expect(r.certo).toBe(true); if (r.certo) { expect(r.pecas.map(p => p.id)).toEqual(['a', 'c']); expect(r.invalidos).toHaveLength(1); expect(r.invalidos[0].posicao).toBe(2); expect(r.invalidos[0].motivo).toMatch(/preco/); }", "Uma sem preço no meio: as outras duas ficam, e o inválido é o de posição 2, com `preco` no motivo.", "One with no price in the middle: the other two stay, and the invalid one is position 2, with `price` in the reason."),
        ("teste", "for (const p of ['90', NaN, -1, null, Infinity]) { const r = lerCatalogo([{ id: 'a', nome: 'x', preco: p }]); expect(r.certo && r.pecas.length === 0 && r.invalidos.length === 1).toBe(true); }", "`'90'`, `NaN`, negativo, `null` e infinito não são preços. Não converta: avise.", "`'90'`, `NaN`, negative, `null` and infinity are not prices. Do not convert: report."),
        ("teste", "const r = lerCatalogo([null, 'x', { id: '', nome: 'n', preco: 1 }, { id: 'a', nome: 5, preco: 1 }]); expect(r.certo).toBe(true); if (r.certo) { expect(r.invalidos.map(i => i.posicao)).toEqual([1, 2, 3, 4]); expect(r.invalidos[2].motivo).toMatch(/\\bid\\b/); expect(r.invalidos[3].motivo).toMatch(/nome/); }", "`null` e texto dentro da lista também são inválidos, `id` vazio e `nome` numérico idem. O motivo cita o campo.", "`null` and text inside the list are invalid too, as are an empty `id` and a numeric `name`. The reason names the field."),
        ("teste", "const r = lerCatalogo([{ id: 'a', nome: 'x', preco: 1, «segredo|secret»: 's' }]); if (r.certo) expect(r.pecas).toEqual([{ id: 'a', nome: 'x', preco: 1 }]);", "Monte a peça só com o que foi provado: campos a mais ficam de fora.", "Build the piece only from what was proved: extra fields stay out.")],
               [("Duas funções: uma prova **um** registro, a outra percorre a lista.", "Two functions: one proves **one** record, the other walks the list."), ("`Array.isArray(bruto)` primeiro. Depois, para cada item, uma função que devolve a peça ou o motivo.", "`Array.isArray(raw)` first. Then, for each item, a function returning the piece or the reason."), ("`function lerPeca(x: unknown): Peca | string`, e na lista: `if (typeof r === 'string') invalidos.push({ posicao: i + 1, motivo: r }); else pecas.push(r);`", "`function readPiece(x: unknown): Piece | string`, and in the list: `if (typeof r === 'string') invalid.push({ position: i + 1, reason: r }); else pieces.push(r);`")],
               ("Nenhum `as`, nenhum preço inventado, e quem cuida do catálogo sabe exatamente qual registro consertar.", "No `as`, no invented price, and whoever looks after the catalogue knows exactly which record to fix."), pecas=["Array.isArray(bruto)", "'preco' in bruto", "Number.isFinite(", "posicao: i + 1"]),
        escolha(("Alguém “consertou” o registro sem preço com `preco: Number(bruto.preco) || 0`. Os testes passam e a tela não quebra mais. Qual é o problema?", "Someone “fixed” the record with no price using `price: Number(raw.price) || 0`. The tests pass and the screen no longer breaks. What is the problem?"), [
            op("Inventou um dado: a peça agora aparece de graça, e ninguém fica sabendo", "It invented data: the piece now shows as free, and nobody finds out", "Isso. Uma falha visível virou uma informação falsa, que parece certa.", "Yes. A visible failure became false information that looks right.", ok=True),
            op("Falta `parseFloat`, que lê também preços com vírgula e com moeda", "It lacks `parseFloat`, which also reads prices with commas and currency", "Ele leria `'12,50'` como 12. Outro número inventado.", "It would read `'12,50'` as 12. Another invented number."),
            op("O `|| 0` deixa o valor sem tipo, e o compilador para de conferir", "The `|| 0` leaves the value untyped, and the compiler stops checking", "O tipo é `number`, certinho. Por isso ninguém percebe.", "The type is `number`, perfectly fine. That is why nobody notices."),
            op("Devia ser `?? 0`, para manter o preço quando ele vem como zero", "It should be `?? 0`, to keep the price when it comes as zero", "Com `?? 0`, um `NaN` passaria inteiro. E continuaria inventando preço.", "With `?? 0`, a `NaN` would get through whole. And it would still invent prices.")],
                [("O que a cliente vê no lugar do erro?", "What does the customer see instead of the error?"), ("“R$ 0,00”. Isso é verdade?", "“$0.00”. Is that true?"), ("Não. Trocamos “não sei” por uma mentira.", "No. We traded “I do not know” for a lie.")],
                ("É o que a missão deste mundo pede: comunicar o problema sem quebrar nem inventar dados.", "This is exactly what the mission asks: report the problem without breaking and without inventing data."), quem="rosa"),
    ], ("Prove na porta, guarde o que presta e avise do que não presta. Nunca invente.", "Prove at the door, keep what is good and report what is not. Never invent."), quem="lumen"),

    licao(("A resposta atrasada", "The late reply"), 13, [
        ideia(("Efeito", "Effect"), [
            ("`useEffect` liga o componente a algo **de fora** do React: rede, relógio, janela. Ele roda depois do primeiro render e, dali em diante, quando um valor da lista de dependências muda. Com `[]`, só na montagem; sem lista, depois de todo render. A função que ele devolve é a **limpeza**: roda antes do próximo efeito e quando o componente sai.",
             "`useEffect` connects the component to something **outside** React: network, clock, window. It runs after the first render and, from then on, when a value in the dependency list changes. With `[]`, only on mount; with no list, after every render. The function it returns is the **cleanup**: it runs before the next effect and when the component leaves."),
            ("Efeito não é “quando mudar, faça”. Para uma conta, calcule no render. Para um clique, use a função do clique.",
             "An effect is not “when this changes, do that”. For a calculation, compute while rendering. For a click, use the click's function.")],
            termo=(("Limpeza (cleanup)", "Cleanup"), ("A função que desfaz o que o efeito ligou.", "The function that undoes what the effect connected."))),
        ideia(("Corrida", "Race"), [
            ("A pessoa digita “lu” e depois “lua”. Saem duas buscas. Se a de “lu” demorar mais, ela chega **por último** e cobre o resultado certo. Na sua máquina, com rede rápida, nunca acontece.",
             "The person types “mo” and then “moon”. Two requests go out. If the one for “mo” takes longer, it arrives **last** and covers the right result. On your machine, with a fast network, it never happens."),
            ("O `AbortController` cancela o pedido velho na limpeza. E um pedido cancelado rejeita com `AbortError`: não é falha, não mostre erro.",
             "`AbortController` cancels the old request in the cleanup. And a cancelled request rejects with `AbortError`: it is not a failure, so do not show an error.")],
            quem="lumen", **T("""
import { useEffect, useState } from 'react';

function useTexto(url: string) {
  const [texto, setTexto] = useState('');
  useEffect(() => {
    const controle = new AbortController();
    fetch(url, { signal: controle.signal })
      .then((r) => {
        if (!r.ok) throw new Error(`HTTP ${r.status}`);
        return r.text();
      })
      .then(setTexto)
      .catch((e: unknown) => { if (!controle.signal.aborted) console.error(e); });
    return () => controle.abort();
  }, [url]);
  return texto;
}
""", react=True)),
    ], [
        ordenar(("A pessoa digita “lu” e, logo depois, “lua”. Com a limpeza no lugar, em que ordem as coisas acontecem?", "The person types “mo” and, right after, “moon”. With the cleanup in place, in which order do things happen?"), [
            ("O efeito de “lu” começa a busca", "The effect for “mo” starts its request", "É o primeiro termo.", "It is the first term."),
            ("O componente é desenhado com “lua”", "The component is drawn with “moon”", "O termo mudou, então o efeito vai rodar de novo.", "The term changed, so the effect will run again."),
            ("A limpeza do efeito de “lu” cancela a busca dele", "The cleanup of the “mo” effect cancels its request", "A limpeza velha roda antes do efeito novo.", "The old cleanup runs before the new effect."),
            ("O efeito de “lua” começa a busca", "The effect for “moon” starts its request", "Só agora sai o segundo pedido.", "Only now does the second request go out."),
            ("Chega a resposta de “lua”, e a tela mostra", "The reply for “moon” arrives, and the screen shows it", "É a única que ainda pode chegar.", "It is the only one that can still arrive.")],
                [("O efeito roda antes ou depois do render?", "Does the effect run before or after the render?"), ("Entre um efeito e o próximo, quem passa?", "Between one effect and the next, who comes by?"), ("A limpeza do anterior.", "The previous one's cleanup.")],
                ("Efeito, render, limpeza, efeito. O modo estrito ensaia essa sequência logo na montagem.", "Effect, render, cleanup, effect. Strict mode rehearses this sequence right at mount."), embaralho=[2, 4, 0, 3, 1]),
        codigo(("Esta busca mostra o resultado errado quando a primeira resposta demora mais. Conserte: cancele o pedido anterior com `AbortController` (a função `buscar` aceita um `signal`), não mostre erro para o cancelado, e mostre falha de verdade num `role=\"alert\"`. Enquanto espera, um `role=\"status\"` diz `Buscando...`. Erro antigo some na busca seguinte, e campo vazio não mostra resultado nenhum.",
                "This search shows the wrong result when the first reply takes longer. Fix it: cancel the previous request with `AbortController` (the `load` function accepts a `signal`), show no error for the cancelled one, and show a real failure in a `role=\"alert\"`. While waiting, a `role=\"status\"` says `Searching...`. An old error goes away on the next search, and an empty field shows no results at all."), """
import { useEffect, useState } from 'react';

type Buscar = (termo: string, sinal: AbortSignal) => Promise<string[]>;

export function Busca({ buscar }: { buscar: Buscar }) {
  const [termo, setTermo] = useState('');
  const [nomes, setNomes] = useState<string[]>([]);

  useEffect(() => {
    if (termo === '') return;
    buscar(termo, new AbortController().signal).then(setNomes);
  }, [termo, buscar]);

  return (
    <section>
      <label>«Peça|Piece» <input value={termo} onChange={(e) => setTermo(e.target.value)} /></label>
      <ul>{nomes.map((n) => <li key={n}>{n}</li>)}</ul>
    </section>
  );
}

const TODAS = ['«Lua|Moon»', '«Luar|Moonlight»', '«Sol|Sun»', '«Mar|Sea»'];
const demo: Buscar = (termo, sinal) => new Promise((ok, falha) => {
  const espera = setTimeout(() => ok(TODAS.filter((n) => n.toLowerCase().includes(termo.toLowerCase()))), termo.length < 3 ? 900 : 200);
  sinal.addEventListener('abort', () => { clearTimeout(espera); falha(new DOMException('abort', 'AbortError')); });
});
export const Mostra = () => <Busca buscar={demo} />;
""".replace("Busca ", "«Busca|Search» ").replace("Busca(", "«Busca|Search»(").replace("nomes", "«nomes|names»").replace("setNomes", "«setNomes|setNames»").replace("espera", "«espera|timer»").replace("falha", "«falha|reject»"), """
import { useEffect, useState } from 'react';

type Resposta = { termo: string; nomes: string[] | null }; // null: falhou || null: it failed
type Buscar = (termo: string, sinal: AbortSignal) => Promise<string[]>;

export function Busca({ buscar }: { buscar: Buscar }) {
  const [termo, setTermo] = useState('');
  const [resposta, setResposta] = useState<Resposta | null>(null);

  useEffect(() => {
    if (termo === '') return;
    const controle = new AbortController();
    buscar(termo, controle.signal)
      .then((nomes) => { if (!controle.signal.aborted) setResposta({ termo, nomes }); })
      .catch(() => { if (!controle.signal.aborted) setResposta({ termo, nomes: null }); });
    return () => controle.abort();
  }, [termo, buscar]);

  // a resposta só vale para o termo que a pediu || a reply only counts for the term that asked for it
  const chegou = termo !== '' && resposta?.termo === termo ? resposta : null;
  return (
    <section>
      <label>«Peça|Piece» <input value={termo} onChange={(e) => setTermo(e.target.value)} /></label>
      <p role="status">{termo !== '' && !chegou && '«Buscando...|Searching...»'}</p>
      {chegou?.nomes === null && <p role="alert">«Não deu para buscar. Mude o texto para buscar outra vez.|Could not search. Change the text to search again.»</p>}
      <ul>{chegou?.nomes?.map((n) => <li key={n}>{n}</li>)}</ul>
    </section>
  );
}

const TODAS = ['«Lua|Moon»', '«Luar|Moonlight»', '«Sol|Sun»', '«Mar|Sea»'];
const demo: Buscar = (termo, sinal) => new Promise((ok, falha) => {
  const espera = setTimeout(() => ok(TODAS.filter((n) => n.toLowerCase().includes(termo.toLowerCase()))), termo.length < 3 ? 900 : 200);
  sinal.addEventListener('abort', () => { clearTimeout(espera); falha(new DOMException('abort', 'AbortError')); });
});
export const Mostra = () => <Busca buscar={demo} />;
""".replace("Busca ", "«Busca|Search» ").replace("Busca(", "«Busca|Search»(").replace("nomes", "«nomes|names»").replace("setNomes", "«setNomes|setNames»").replace("espera", "«espera|timer»").replace("falha", "«falha|reject»"), [
        ("teste", "const p: Record<string, (r: string[]) => void> = {}; const f = vi.fn((t: string) => new Promise<string[]>(ok => { p[t] = ok; })); render(<BUSCA buscar={f} />); const c = screen.getByRole('textbox'); await user.type(c, 'a'); await user.type(c, 'b'); await act(async () => p.ab(['novo'])); await act(async () => p.a(['velho'])); expect(screen.getAllByRole('listitem').map(x => x.textContent)).toEqual(['novo']);".replace("BUSCA", "«Busca|Search»").replace("novo", "«novo|fresh»").replace("velho", "«velho|stale»"), "A resposta velha chegou depois e cobriu a nova. Ignore o que chegar de um pedido cancelado.", "The old reply arrived later and covered the new one. Ignore whatever comes from a cancelled request."),
        ("teste", "const s: AbortSignal[] = []; render(<BUSCA buscar={(_t: string, x: AbortSignal) => { s.push(x); return new Promise(() => {}); }} />); await user.type(screen.getByRole('textbox'), 'ab'); expect(s).toHaveLength(2); expect(s[0].aborted).toBe(true); expect(s[1].aborted).toBe(false);".replace("BUSCA", "«Busca|Search»"), "Ao mudar o termo, o pedido anterior precisa ser cancelado: `return () => controle.abort()`.", "On changing the term, the previous request must be cancelled: `return () => controller.abort()`."),
        ("teste", "render(<BUSCA buscar={(_t: string, x: AbortSignal) => new Promise((_, no) => x.addEventListener('abort', () => no(new DOMException('a', 'AbortError'))))} />); await user.type(screen.getByRole('textbox'), 'ab'); await act(async () => { await _espera(10); }); expect(screen.queryByRole('alert')).toBeNull();".replace("BUSCA", "«Busca|Search»"), "O pedido cancelado não é falha: nada de alerta.", "A cancelled request is not a failure: no alert."),
        ("teste", "let ruim = true; render(<BUSCA buscar={async () => { if (ruim) throw new Error('x'); return ['ok']; }} />); await user.type(screen.getByRole('textbox'), 'a'); expect(await screen.findByRole('alert')).toBeInTheDocument(); ruim = false; await user.type(screen.getByRole('textbox'), 'b'); expect(await screen.findByText('ok')).toBeInTheDocument(); expect(screen.queryByRole('alert')).toBeNull();".replace("BUSCA", "«Busca|Search»").replace("ruim", "«ruim|bad»"), "Uma falha de verdade aparece num `role=\"alert\"`, e some quando a busca seguinte funciona.", "A real failure appears in a `role=\"alert\"`, and goes away when the next search works."),
        ("teste", "render(<BUSCA buscar={async () => ['ok']} />); const c = screen.getByRole('textbox'); await user.type(c, 'a'); expect(await screen.findByText('ok')).toBeInTheDocument(); await user.clear(c); expect(screen.queryByText('ok')).toBeNull();".replace("BUSCA", "«Busca|Search»"), "Apaguei o termo e o resultado antigo ficou. Campo vazio não mostra resultado.", "I cleared the term and the old result stayed. An empty field shows no results."),
        ("teste", "let ok = (_r: string[]) => {}; render(<BUSCA buscar={() => new Promise<string[]>(r => { ok = r; })} />); await user.type(screen.getByRole('textbox'), 'a'); expect(screen.getByRole('status')).toHaveTextContent('«Buscando|Searching»'); await act(async () => ok(['x'])); expect(screen.queryByRole('status')?.textContent ?? '').not.toMatch(/«Buscando|Searching»/);".replace("BUSCA", "«Busca|Search»"), "Enquanto a resposta não chega, um `role=\"status\"` com `Buscando...`. Quando chega, o texto sai.", "Until the reply arrives, a `role=\"status\"` with `Searching...`. When it arrives, the text goes away.")],
               [("Quem sabe que o pedido velho não interessa mais? A limpeza do efeito.", "Who knows the old request no longer matters? The effect's cleanup."), ("Crie o `AbortController` dentro do efeito e devolva `() => controle.abort()`.", "Create the `AbortController` inside the effect and return `() => controller.abort()`."), ("Antes de cada `set`, dentro do `then` e do `catch`: `if (controle.signal.aborted) return;`. E guarde a resposta **com o termo** dela: `{ termo, nomes }`. Se o termo da tela é outro, ainda está buscando.", "Before each `set`, inside the `then` and the `catch`: `if (controller.signal.aborted) return;`. And keep the reply **with its term**: `{ term, names }`. If the term on screen is another, it is still searching.")],
               ("O defeito que só aparece com rede ruim, consertado e com um teste que o provoca de propósito.", "The defect that only shows on a bad network, fixed and with a test that provokes it on purpose."), pecas=["new AbortController()", "return () => controle.abort();", "controle.signal.aborted", "role=\"alert\""], react=True),
        codigo(("Quem digita “rosácea” dispara sete buscas. Escreva o hook `useAtrasado(valor, ms)`: ele devolve o valor, mas só depois que ele fica parado por `ms` milissegundos. Na tela, `const calmo = useAtrasado(termo, 300)` e o efeito passa a depender de `calmo`.",
                "Typing “rosette” fires seven requests. Write the hook `useDelayed(value, ms)`: it returns the value, but only after it stays still for `ms` milliseconds. On screen, `const calm = useDelayed(term, 300)` and the effect now depends on `calm`."), """
import { useEffect, useState } from 'react';

export function useAtrasado(valor: string, ms: number) {
  return valor;
}

export function Mostra() {
  const [termo, setTermo] = useState('');
  const calmo = useAtrasado(termo, 600);
  return <p><input aria-label="«Peça|Piece»" value={termo} onChange={(e) => setTermo(e.target.value)} /> «Busca|Search»: {calmo}</p>;
}
""".replace("useAtrasado", "«useAtrasado|useDelayed»").replace("calmo", "«calmo|calm»"), """
import { useEffect, useState } from 'react';

export function useAtrasado<T>(valor: T, ms: number): T {
  const [atrasado, setAtrasado] = useState(valor);
  useEffect(() => {
    const espera = setTimeout(() => setAtrasado(valor), ms);
    return () => clearTimeout(espera);
  }, [valor, ms]);
  return atrasado;
}

export function Mostra() {
  const [termo, setTermo] = useState('');
  const calmo = useAtrasado(termo, 600);
  return <p><input aria-label="«Peça|Piece»" value={termo} onChange={(e) => setTermo(e.target.value)} /> «Busca|Search»: {calmo}</p>;
}
""".replace("useAtrasado", "«useAtrasado|useDelayed»").replace("calmo", "«calmo|calm»").replace("setAtrasado", "«setAtrasado|setDelayed»"), [
        ("tipo", "function _Usa() { const n = USE(3 as number, 10); type _a = Vale<Igual<typeof n, number>>; return n; }".replace("USE", "«useAtrasado|useDelayed»"), "Serve para qualquer valor, não só texto: use um genérico, `<T>(valor: T, ms: number): T`.", "It works for any value, not only text: use a generic, `<T>(value: T, ms: number): T`."),
        ("teste", "const { result, rerender } = renderHook(({ v }) => USE(v, 60), { initialProps: { v: 'a' } }); expect(result.current).toBe('a'); rerender({ v: 'ab' }); expect(result.current).toBe('a'); await act(async () => { await _espera(110); }); expect(result.current).toBe('ab');".replace("USE", "«useAtrasado|useDelayed»"), "Começa com o valor recebido. Quando ele muda, espere `ms` antes de entregar o novo.", "It starts with the given value. When it changes, wait `ms` before handing over the new one."),
        ("teste", "const vistos: string[] = []; const { result, rerender } = renderHook(({ v }) => { const x = USE(v, 80); vistos.push(x); return x; }, { initialProps: { v: '' } }); for (const v of ['l', 'lu', 'lua']) { rerender({ v }); await act(async () => { await _espera(15); }); } await act(async () => { await _espera(150); }); expect(result.current).toBe('lua'); expect(vistos).not.toContain('l'); expect(vistos).not.toContain('lu');".replace("USE", "«useAtrasado|useDelayed»").replace("vistos", "«vistos|seen»"), "Digitei três letras seguidas, e uma do meio passou. Desligue o relógio anterior na limpeza: `clearTimeout`.", "I typed three letters in a row, and a middle one got through. Turn off the previous timer in the cleanup: `clearTimeout`.")],
               [("O relógio é algo de fora do React. Quem liga algo de fora, e quem desliga?", "A timer is something outside React. Who connects outside things, and who disconnects them?"), ("Um estado guarda o valor atrasado; um efeito liga o `setTimeout`, e a limpeza o cancela.", "A state keeps the delayed value; an effect starts the `setTimeout`, and the cleanup cancels it."), ("`const t = setTimeout(() => setAtrasado(valor), ms); return () => clearTimeout(t);`, com `[valor, ms]`.", "`const t = setTimeout(() => setDelayed(value), ms); return () => clearTimeout(t);`, with `[value, ms]`.")],
               ("Esta técnica se chama **debounce**. Ela poupa pedidos, mas **não** conserta a corrida: com rede lenta, dois pedidos ainda se cruzam. Você precisa dos dois.", "This technique is called **debounce**. It saves requests, but it does **not** fix the race: on a slow network, two requests still cross. You need both."), pecas=["<T>(valor: T, ms: number): T", "setTimeout(", "return () => clearTimeout(", "[valor, ms]"], react=True, quem="rosa"),
        escolha(("`useEffect(() => { ... }, [{ termo, pagina }])` dispara uma busca a cada render, sem parar. Por quê?", "`useEffect(() => { ... }, [{ term, page }])` fires a request on every render, endlessly. Why?"), [
            op("O objeto é novo a cada render, e a comparação é por referência", "The object is new on every render, and comparison is by reference", "Isso. Ponha os valores soltos: `[termo, pagina]`.", "Yes. Put the plain values: `[term, page]`.", ok=True),
            op("A lista de dependências só aceita texto e número como valores", "The dependency list accepts only text and numbers as values", "Aceita qualquer coisa. O problema é o objeto nunca ser igual ao anterior.", "It accepts anything. The trouble is that the object never equals the previous one."),
            op("Falta a função de limpeza, que é o que faz o efeito parar", "The cleanup function is missing, which is what makes the effect stop", "A limpeza desfaz; quem decide se roda de novo são as dependências.", "Cleanup undoes; the dependencies decide whether it runs again."),
            op("Com mais de um valor, o efeito precisa de um `useMemo` em volta", "With more than one value, the effect needs a `useMemo` around it", "Até daria, com o objeto memorizado. Mas os valores soltos resolvem sem peça extra.", "It could work, with the object memoised. But plain values solve it with no extra part.")],
                [("`{ a: 1 } === { a: 1 }` dá o quê?", "What does `{ a: 1 } === { a: 1 }` give?"), ("Falso. E o React compara cada dependência com `Object.is`.", "False. And React compares each dependency with `Object.is`."), ("Cada render cria outro objeto, logo “mudou”.", "Each render creates another object, so it “changed”.")],
                ("Funções criadas no componente têm o mesmo problema. O React Compiler ajuda bastante, mas entender a causa ainda é com você.", "Functions created in the component have the same problem. The React Compiler helps a lot, but understanding the cause is still up to you."), quem="rosa"),
    ], ("O pedido velho não pode falar por último. Cancele na limpeza e ignore o que sobrar.", "The old request must not have the last word. Cancel it in the cleanup and ignore what is left."), quem="rosa"),

    licao(("Um gancho para tudo isso", "One hook for all of it"), 13, [
        ideia(("Hook próprio", "A hook of your own"), [
            ("Buscar, cancelar, validar e guardar os quatro estados é muito código para repetir em cada tela. Ponha numa função que começa com `use`. Ela pode usar outros hooks, e cada componente que a chama tem o **seu** estado.",
             "Fetching, cancelling, validating and keeping the four states is a lot of code to repeat on every screen. Put it in a function starting with `use`. It may use other hooks, and each component calling it has **its own** state."),
            ("O genérico do mundo 5 volta: a função que lê o `unknown` decide o `T`. Quem chama não escolhe o tipo no grito, como naquele `api<T>()`.",
             "World 5's generic returns: the function that reads the `unknown` decides the `T`. The caller does not shout the type into being, as in that `api<T>()`.")],
            termo=(("Hook", "Hook"), ("Uma função `use...` que usa estado e efeitos do React, para reaproveitar comportamento.", "A `use...` function that uses React state and effects, to reuse behaviour.")), **T("""
type Tela<T> = { tipo: 'carregando' } | { tipo: 'falhou'; mensagem: string } | { tipo: 'pronto'; valor: T };

declare function useDados<T>(url: string, ler: (bruto: unknown) => T): Tela<T>;
""".replace("useDados", "«useDados|useData»"), react=True)),
        ideia(("Quando o render quebra", "When rendering breaks"), [
            ("Se um componente lança um erro ao desenhar, o React **tira a árvore inteira** da tela. Uma **barreira de erro** (error boundary) segura a queda: mostra um aviso só naquele pedaço e deixa o resto vivo.",
             "If a component throws while drawing, React **removes the whole tree** from the screen. An **error boundary** stops the fall: it shows a notice only in that part and keeps the rest alive."),
            ("Ela pega erro de render, não de clique nem de `fetch`: esses são seus. Em 2026 ainda se escreve como classe, então a maioria usa a biblioteca `react-error-boundary`. `getDerivedStateFromError` recebe o erro e devolve o novo estado.",
             "It catches render errors, not click or `fetch` ones: those are yours. In 2026 it is still written as a class, so most people use the `react-error-boundary` library. `getDerivedStateFromError` receives the error and returns the new state.")],
            quem="lumen", **T("""
import { Component, type ReactNode } from 'react';

class Rede extends Component<{ children: ReactNode }, { erro: Error | null }> {
  state = { erro: null };
  static getDerivedStateFromError(erro: Error) {
    return { erro };
  }
  render() {
    return this.state.erro ? <p>«Este pedaço falhou.|This part failed.»</p> : this.props.children;
  }
}
""".replace("Rede", "«Rede|SafetyNet»").replace("erro", "«erro|error»"), react=True)),
    ], [
        classificar(("A tela tem uma barreira de erro. O que ela segura?", "The screen has an error boundary. What does it catch?"),
                    [("segura", "A barreira segura", "The boundary catches it"), ("seu", "Você precisa tratar", "You must handle it")], [
            ("`peca.nome.toUpperCase()` no JSX, com `nome` ausente", "`piece.name.toUpperCase()` in the JSX, with `name` missing", "segura", "Erro durante o render de um filho.", "An error while rendering a child."),
            ("Um `throw` dentro de um `onClick`", "A `throw` inside an `onClick`", "seu", "O clique acontece fora do render. A tela nem percebe.", "The click happens outside rendering. The screen does not even notice."),
            ("Um `fetch` rejeitado num `useEffect`", "A rejected `fetch` in a `useEffect`", "seu", "É assíncrono. Vire o estado `falhou`.", "It is asynchronous. Turn it into the `failed` state."),
            ("Um componente filho que lança `new Error('...')` ao desenhar", "A child component throwing `new Error('...')` while drawing", "segura", "É para isso que ela existe.", "That is what it is for."),
            ("Um erro lançado no JSX da própria barreira", "An error thrown in the boundary's own JSX", "seu", "Ela só cuida de quem está **dentro**. Ponha outra por fora, ou simplifique o aviso.", "It only looks after what is **inside**. Put another outside, or simplify the notice.")],
                    [("O erro acontece enquanto o React desenha um filho dela?", "Does the error happen while React draws one of its children?"), ("Clique, promessa e temporizador rodam fora do render.", "Clicks, promises and timers run outside rendering."), ("Só o `toUpperCase` no JSX e o filho que lança são segurados.", "Only the `toUpperCase` in the JSX and the throwing child are caught.")],
                    ("Uma exceção útil: erro dentro de uma **ação** do `useActionState`, ou do `startTransition` que vem do `useTransition`, chega à barreira. O `startTransition` importado direto de `react` não avisa a barreira: trate o erro ali mesmo, com `try/catch`.", "One useful exception: an error inside an **action** from `useActionState`, or from the `startTransition` that `useTransition` returns, does reach the boundary. The `startTransition` imported straight from `react` does not tell the boundary: handle the error right there with `try/catch`.")),
        codigo(("Escreva `Barreira`. Quando um filho quebra ao desenhar, ela mostra um `role=\"alert\"` com `Este pedaço não abriu.` e um botão `Tentar de novo`, que desenha os filhos outra vez. O que está fora dela continua na tela.",
                "Write `Boundary`. When a child breaks while drawing, it shows a `role=\"alert\"` with `This part did not open.` and a `Try again` button, which draws the children once more. Whatever is outside it stays on screen."), """
import { Component, type ReactNode } from 'react';

type Props = { children: ReactNode };

export class Barreira extends Component<Props> {
  render() {
    return this.props.children;
  }
}

let tentativas = 0;
function Fragil() {
  if (++tentativas < 4) throw new Error('«vidro trincado|cracked glass»');
  return <p>«Consertado!|Fixed!»</p>;
}
export const Mostra = () => <><h1>«Catedral|Cathedral»</h1><Barreira><Fragil /></Barreira></>;
""".replace("Barreira", "«Barreira|Boundary»").replace("Fragil", "«Fragil|Fragile»").replace("tentativas", "«tentativas|attempts»"), """
import { Component, type ReactNode } from 'react';

type Props = { children: ReactNode };

export class Barreira extends Component<Props, { quebrou: boolean }> {
  state = { quebrou: false };

  static getDerivedStateFromError() {
    return { quebrou: true };
  }

  render() {
    if (!this.state.quebrou) return this.props.children;
    return (
      <div role="alert">
        <p>«Este pedaço não abriu.|This part did not open.»</p>
        <button type="button" onClick={() => this.setState({ quebrou: false })}>«Tentar de novo|Try again»</button>
      </div>
    );
  }
}

let tentativas = 0;
function Fragil() {
  if (++tentativas < 4) throw new Error('«vidro trincado|cracked glass»');
  return <p>«Consertado!|Fixed!»</p>;
}
export const Mostra = () => <><h1>«Catedral|Cathedral»</h1><Barreira><Fragil /></Barreira></>;
""".replace("Barreira", "«Barreira|Boundary»").replace("Fragil", "«Fragil|Fragile»").replace("tentativas", "«tentativas|attempts»"), [
        ("teste", "render(<BAR><p>dentro</p></BAR>); expect(screen.getByText('dentro')).toBeInTheDocument(); expect(screen.queryByRole('alert')).toBeNull();".replace("BAR", "«Barreira|Boundary»").replace("dentro", "«dentro|inside»"), "Sem erro nenhum, os filhos aparecem e não há alerta.", "With no error at all, the children appear and there is no alert."),
        ("teste", "function X(): never { throw new Error('x'); } render(<><p>fora</p><BAR><X /></BAR></>, { onCaughtError() {} }); expect(screen.getByRole('alert')).toHaveTextContent('«Este pedaço não abriu.|This part did not open.»'); expect(screen.getByText('fora')).toBeInTheDocument();".replace("BAR", "«Barreira|Boundary»").replace("fora", "«fora|outside»"), "Um filho quebrou e o aviso não apareceu. `static getDerivedStateFromError()` devolve o estado novo, e o `render` escolhe o que mostrar.", "A child broke and the notice did not appear. `static getDerivedStateFromError()` returns the new state, and `render` chooses what to show."),
        ("teste", "let ruim = true; function X() { if (ruim) throw new Error('x'); return <p>voltou</p>; } render(<BAR><X /></BAR>, { onCaughtError() {} }); ruim = false; await user.click(screen.getByRole('button', { name: '«Tentar de novo|Try again»' })); expect(screen.getByText('voltou')).toBeInTheDocument(); expect(screen.queryByRole('alert')).toBeNull();".replace("BAR", "«Barreira|Boundary»").replace("ruim", "«ruim|bad»").replace("voltou", "«voltou|recovered»"), "`Tentar de novo` precisa zerar o estado, para os filhos serem desenhados outra vez.", "`Try again` must reset the state, so the children are drawn once more."),
        ("teste", "function X(): never { throw new Error('x'); } render(<BAR><X /></BAR>, { onCaughtError() {} }); await user.click(screen.getByRole('button', { name: '«Tentar de novo|Try again»' })); expect(screen.getByRole('alert')).toBeInTheDocument();".replace("BAR", "«Barreira|Boundary»"), "Se o filho quebrar de novo na segunda tentativa, o aviso volta.", "If the child breaks again on the second attempt, the notice comes back.")],
               [("O estado é um só: quebrou ou não quebrou.", "There is a single state: broke or did not."), ("Numa classe, `state = { quebrou: false }`, e o segundo parâmetro de `Component<Props, State>` diz o tipo dele.", "In a class, `state = { broke: false }`, and the second parameter of `Component<Props, State>` gives its type."), ("`static getDerivedStateFromError() { return { quebrou: true }; }`, e no botão `this.setState({ quebrou: false })`.", "`static getDerivedStateFromError() { return { broke: true }; }`, and on the button `this.setState({ broke: false })`.")],
               ("Ponha uma por região da tela, e uma por fora de tudo. Para a equipe saber do erro, `createRoot` aceita `onCaughtError`, onde se liga o registro.", "Put one per region of the screen, and one around everything. For the team to know about the error, `createRoot` accepts `onCaughtError`, where logging is wired."), pecas=["static getDerivedStateFromError()", "state = { quebrou: false }", "this.state.quebrou", "this.setState({ quebrou: false })"], react=True, quem="lumen"),
        codigo(("Escreva `useDados(buscar, ler)`. Ele começa em `carregando`, chama `buscar(sinal)`, passa o resultado por `ler` (que **lança** se o dado não presta) e vira `pronto` com o valor, ou `falhou`. Devolve `[tela, recarregar]`: `recarregar()` volta a `carregando` e busca de novo. Se `buscar` mudar, volta a `carregando` **na hora**, sem mostrar o dado antigo como se fosse do novo. Ao desmontar, cancela.",
                "Write `useData(load, read)`. It starts in `loading`, calls `load(signal)`, passes the result through `read` (which **throws** if the data is no good) and becomes `ready` with the value, or `failed`. It returns `[screenState, reload]`: `reload()` goes back to `loading` and fetches again. If `load` changes, it goes back to `loading` **at once**, without showing the old data as if it belonged to the new one. On unmount, it cancels."), """
import { useEffect, useState } from 'react';

export type Tela<T> = { tipo: 'carregando' } | { tipo: 'falhou'; mensagem: string } | { tipo: 'pronto'; valor: T };

export function useDados(buscar: (sinal: AbortSignal) => Promise<unknown>, ler: (bruto: unknown) => unknown): [Tela<unknown>, () => void] {
  return [{ tipo: 'carregando' }, () => {}];
}

const fonte = async () => ['«Lua|Moon»', '«Sol|Sun»'];
const nomes = (x: unknown) => {
  if (!Array.isArray(x)) throw new Error('«não é lista|not a list»');
  return x.map(String);
};
export function Mostra() {
  const [tela, recarregar] = useDados(fonte, nomes);
  return <p>{tela.tipo} <button type="button" onClick={recarregar}>«Recarregar|Reload»</button></p>;
}
""".replace("useDados", "«useDados|useData»").replace("nomes", "«nomes|names»"), """
import { useEffect, useState } from 'react';

export type Tela<T> = { tipo: 'carregando' } | { tipo: 'falhou'; mensagem: string } | { tipo: 'pronto'; valor: T };

export function useDados<T>(buscar: (sinal: AbortSignal) => Promise<unknown>, ler: (bruto: unknown) => T): [Tela<T>, () => void] {
  const [guardado, setGuardado] = useState<{ de: typeof buscar; tela: Tela<T> } | null>(null);
  const [tentativa, setTentativa] = useState(0);

  useEffect(() => {
    const controle = new AbortController();
    const mostrar = (tela: Tela<T>) => { if (!controle.signal.aborted) setGuardado({ de: buscar, tela }); };
    buscar(controle.signal)
      .then((bruto) => mostrar({ tipo: 'pronto', valor: ler(bruto) }))
      .catch((e: unknown) => mostrar({ tipo: 'falhou', mensagem: e instanceof Error ? e.message : String(e) }));
    return () => controle.abort();
  }, [buscar, ler, tentativa]);

  function recarregar() {
    setGuardado(null);
    setTentativa((n) => n + 1);
  }
  // o que chegou só vale para a busca que o trouxe || what arrived only counts for the load that brought it
  return [guardado?.de === buscar ? guardado.tela : { tipo: 'carregando' }, recarregar];
}

const fonte = async () => ['«Lua|Moon»', '«Sol|Sun»'];
const nomes = (x: unknown) => {
  if (!Array.isArray(x)) throw new Error('«não é lista|not a list»');
  return x.map(String);
};
export function Mostra() {
  const [tela, recarregar] = useDados(fonte, nomes);
  return <p>{tela.tipo === 'pronto' ? tela.valor.join(', ') : tela.tipo} <button type="button" onClick={recarregar}>«Recarregar|Reload»</button></p>;
}
""".replace("useDados", "«useDados|useData»").replace("nomes", "«nomes|names»"), [
        ("tipo", "function _Usa() { const [t] = USE(async () => 1, (x) => String(x)); type _a = Vale<Igual<typeof t, Tela<string>>>; return t; }".replace("USE", "«useDados|useData»"), "O tipo do valor vem do que `ler` devolve: `useDados<T>(..., ler: (bruto: unknown) => T): [Tela<T>, () => void]`.", "The value's type comes from what `read` returns: `useData<T>(..., read: (raw: unknown) => T): [ScreenState<T>, () => void]`."),
        ("teste", "const b = async () => 2, l = (x: unknown) => Number(x) * 10; const { result } = renderHook(() => USE(b, l)); expect(result.current[0]).toEqual({ tipo: 'carregando' }); await waitFor(() => expect(result.current[0]).toEqual({ tipo: 'pronto', valor: 20 }));".replace("USE", "«useDados|useData»"), "Começa em `carregando` e termina em `pronto`, com o valor que `ler` devolveu.", "It starts in `loading` and ends in `ready`, with the value `read` returned."),
        ("teste", "const b = async () => 2, l = () => { throw new Error('xyz'); }; const { result } = renderHook(() => USE(b, l)); await waitFor(() => expect(result.current[0]).toEqual({ tipo: 'falhou', mensagem: 'xyz' })); const c = async () => { throw new Error('rede'); }; const o = renderHook(() => USE(c, String)); await waitFor(() => expect(o.result.current[0]).toEqual({ tipo: 'falhou', mensagem: 'rede' }));".replace("USE", "«useDados|useData»"), "Se `buscar` **ou** `ler` falhar, a tela vira `falhou`, com a mensagem do erro.", "If `load` **or** `read` fails, the screen becomes `failed`, with the error's message."),
        ("teste", "let n = 0; const b = async () => ++n, l = (x: unknown) => x; const { result } = renderHook(() => USE(b, l)); await waitFor(() => expect(result.current[0].tipo).toBe('pronto')); await act(async () => { result.current[1](); }); await waitFor(() => expect(result.current[0]).toEqual({ tipo: 'pronto', valor: 2 }));".replace("USE", "«useDados|useData»"), "`recarregar()` precisa buscar de novo. Um contador de tentativas nas dependências resolve.", "`reload()` must fetch again. An attempt counter in the dependencies does it."),
        ("teste", "let s: AbortSignal | null = null; const b = (x: AbortSignal) => { s = x; return new Promise(() => {}); }, l = (x: unknown) => x; const { unmount } = renderHook(() => USE(b, l)); expect(s!.aborted).toBe(false); unmount(); expect(s!.aborted).toBe(true);".replace("USE", "«useDados|useData»"), "Quando o componente sai, o pedido precisa ser cancelado.", "When the component leaves, the request must be cancelled."),
        ("teste", "const s: AbortSignal[] = []; const a = async (x: AbortSignal) => { s.push(x); return 'a'; }, b = (x: AbortSignal) => { s.push(x); return new Promise(() => {}); }, l = (x: unknown) => x; const { result, rerender } = renderHook(({ q }: { q: (x: AbortSignal) => Promise<unknown> }) => USE(q, l), { initialProps: { q: a } }); await waitFor(() => expect(result.current[0].tipo).toBe('pronto')); rerender({ q: b }); expect(result.current[0]).toEqual({ tipo: 'carregando' }); expect(s[0].aborted).toBe(true);".replace("USE", "«useDados|useData»"), "Troquei `buscar` (outra peça, por exemplo) e o hook continuou mostrando o dado da anterior. Guarde de qual busca veio o que você tem.", "I swapped `load` (another piece, say) and the hook kept showing the previous one's data. Keep track of which load brought what you have.")],
               [("É o efeito da lição passada, com dois acréscimos: `ler` e `recarregar`.", "It is last lesson's effect, with two additions: `read` and `reload`."), ("`const [tentativa, setTentativa] = useState(0)`, e `tentativa` na lista de dependências.", "`const [attempt, setAttempt] = useState(0)`, and `attempt` in the dependency list."), ("Chame `ler(bruto)` **dentro** do `then`: se lançar, o mesmo `catch` recebe. Guarde o resultado com a busca de onde veio, `{ de: buscar, tela }`, e devolva `carregando` quando `guardado?.de !== buscar`.", "Call `read(raw)` **inside** the `then`: if it throws, the same `catch` receives it. Keep the result with the load it came from, `{ from: load, screenState }`, and return `loading` when `kept?.from !== load`.")],
               ("Trinta linhas que você entende por dentro. O TanStack Query faz isto e ainda cache, repetição e atualização: em projeto grande, use-o, sabendo o que ele resolve.", "Thirty lines you understand inside out. TanStack Query does this plus caching, retries and refreshing: on a big project use it, knowing what it solves."), pecas=["{ de: buscar, tela }", "guardado?.de === buscar", "ler(bruto)", "[buscar, ler, tentativa]", "e instanceof Error"], react=True),
        escolha(("`useDados(() => buscar(id), ler)` entrou em laço: a tela não sai de `carregando`, e a rede não para. O hook está certo. O que há com a chamada?", "`useData(() => load(id), read)` went into a loop: the screen never leaves `loading`, and the network never rests. The hook is right. What about the call?"), [
            op("A seta nasce de novo a cada render, e muda a dependência do efeito", "The arrow is born again on each render, and changes the effect's dependency", "Isso. `useCallback(() => buscar(id), [id])` dá a ela uma identidade que só muda com o `id`.", "Yes. `useCallback(() => load(id), [id])` gives it an identity that changes only with the `id`.", ok=True),
            op("O `id` precisa ser passado ao hook em texto, e não dentro de uma função", "The `id` must be passed to the hook as text, not inside a function", "A função pode carregar o `id` sem problema. O caso é a identidade dela.", "The function can carry the `id` just fine. The issue is its identity."),
            op("Um hook não aceita função como argumento, só valores já calculados", "A hook does not accept a function as an argument, only computed values", "Aceita: `useEffect` recebe uma.", "It does: `useEffect` takes one."),
            op("Falta um `await` antes de `buscar`, e a promessa nunca termina", "An `await` is missing before `load`, and the promise never settles", "Se nunca terminasse, haveria um pedido só, eterno.", "If it never settled, there would be a single, eternal request.")],
                [("O que mudou entre dois renders seguidos?", "What changed between two consecutive renders?"), ("O `id` é o mesmo. E a função?", "The `id` is the same. And the function?"), ("É outra. Estabilize com `useCallback`.", "It is another one. Stabilise it with `useCallback`.")],
                ("O React Compiler costuma estabilizar essa função sozinho. Sem ele, ninguém avisa: a regra `exhaustive-deps` do ESLint confere as listas de dependências, não a função que você passa ao **seu** hook. Por isso o hook precisa dizer, na documentação dele, que `buscar` **e `ler`** devem ser estáveis.", "The React Compiler usually stabilises this function by itself. Without it, nobody warns you: ESLint's `exhaustive-deps` rule checks dependency lists, not the function you pass to **your own** hook. So the hook must say, in its documentation, that `load` **and `read`** have to be stable."), quem="rosa"),
    ], ("Um hook junta busca, prova e cancelamento. E uma barreira segura o que quebrar no desenho.", "One hook gathers fetching, proof and cancelling. And a boundary holds whatever breaks while drawing."), quem="lumen"),
]

_contrato = """
export type Peca = { id: string; nome: string; preco: number };
export type Invalido = { posicao: number; motivo: string };
export type Leitura = { pecas: readonly Peca[]; invalidos: readonly Invalido[] };
export type Tela =
  | { tipo: 'carregando' }
  | { tipo: 'falhou' }
  | { tipo: 'pronto'; leitura: Leitura };
"""
_validar = _contrato + """
const ehTexto = (x: unknown): x is string => typeof x === 'string' && x.trim() !== '';

function lerPeca(bruto: unknown): Peca | string {
  if (typeof bruto !== 'object' || bruto === null) return '«não é um registro|not a record»';
  if (!('id' in bruto) || !ehTexto(bruto.id)) return '«id ausente|id missing»';
  if (!('nome' in bruto) || !ehTexto(bruto.nome)) return '«nome ausente|name missing»';
  if (!('preco' in bruto) || bruto.preco == null) return '«preço ausente|price missing»';
  if (typeof bruto.preco !== 'number' || !Number.isFinite(bruto.preco) || bruto.preco < 0) return '«preço inválido|price invalid»';
  return { id: bruto.id, nome: bruto.nome, preco: bruto.preco };
}

export function lerResposta(texto: string): Leitura {
  let bruto: unknown;
  try {
    bruto = JSON.parse(texto);
  } catch {
    throw new Error('«A resposta não é um JSON.|The reply is not JSON.»');
  }
  if (typeof bruto !== 'object' || bruto === null || !('itens' in bruto) || !Array.isArray(bruto.itens)) throw new Error('«A resposta não traz uma lista de itens.|The reply has no list of items.»');
  const pecas: Peca[] = [], invalidos: Invalido[] = [];
  bruto.itens.forEach((item: unknown, i) => {
    const lida = lerPeca(item);
    if (typeof lida === 'string') invalidos.push({ posicao: i + 1, motivo: lida });
    else pecas.push(lida);
  });
  return { pecas, invalidos };
}
""".replace("ehTexto", "«ehTexto|isText»").replace("lida", "«lida|parsed»")

_mesa = """
import { useEffect, useRef, useState } from 'react';
import { lerResposta, type Tela } from './catalogo';

const reais = new Intl.NumberFormat('«pt-BR|en-US»', { style: 'currency', currency: '«BRL|USD»' });

export function Catalogo({ buscar }: { buscar: (sinal: AbortSignal) => Promise<string> }) {
  const [tela, setTela] = useState<Tela>({ tipo: 'carregando' });
  const [tentativa, setTentativa] = useState(0);
  const tituloRef = useRef<HTMLHeadingElement>(null);

  useEffect(() => {
    const controle = new AbortController();
    buscar(controle.signal)
      .then((texto) => {
        const leitura = lerResposta(texto);
        if (!controle.signal.aborted) setTela({ tipo: 'pronto', leitura });
      })
      .catch((e: unknown) => {
        if (!controle.signal.aborted) setTela({ tipo: 'falhou' });
        if (!controle.signal.aborted) console.error(e); // o motivo cru é para a equipe || the raw reason is for the team
      });
    return () => controle.abort();
  }, [buscar, tentativa]);

  function tentar() {
    tituloRef.current?.focus(); // o botão com o foco vai sumir || the focused button is about to vanish
    setTela({ tipo: 'carregando' });
    setTentativa((n) => n + 1);
  }

  const { pecas, invalidos } = tela.tipo === 'pronto' ? tela.leitura : { pecas: [], invalidos: [] };
  return (
    <section>
      <h2 ref={tituloRef} tabIndex={-1}>«Catálogo|Catalogue»</h2>
      <div role="status">
        {tela.tipo === 'carregando' && <p>«Abrindo o catálogo...|Opening the catalogue...»</p>}
        {invalidos.length > 0 && (
          <>
            <p>{invalidos.length} «com problema, fora da lista|with problems, left out»:</p>
            <ul>{invalidos.map((x) => <li key={x.posicao}>«Registro|Record» {x.posicao}: {x.motivo}</li>)}</ul>
          </>
        )}
      </div>
      {tela.tipo === 'falhou' && (
        <div role="alert">
          <p>«Não conseguimos abrir o catálogo. Tente de novo em instantes.|We could not open the catalogue. Try again in a moment.»</p>
          <button type="button" onClick={tentar}>«Tentar de novo|Try again»</button>
        </div>
      )}
      {tela.tipo === 'pronto' && pecas.length === 0 && <p>«Nenhuma peça por aqui.|No pieces here.»</p>}
      {pecas.length > 0 && <ul aria-label="«Peças|Pieces»">{pecas.map((p) => <li key={p.id}>{p.nome}: {reais.format(p.preco)}</li>)}</ul>}
    </section>
  );
}
""".replace("reais", "«reais|money»")
_demo = """
const RESPOSTA = JSON.stringify({ itens: [{ id: 'a', nome: '«Lua|Moon»', preco: 120 }, { id: 'b', nome: '«Sol|Sun»' }, { id: 'c', nome: '«Mar|Sea»', preco: '90' }, { id: 'd', nome: '«Cortesia|Courtesy»', preco: 0 }] });
const demo = () => new Promise<string>((ok) => setTimeout(() => ok(RESPOSTA), 700));
export const Mostra = () => <Catalogo buscar={demo} />;
""".replace("RESPOSTA", "«RESPOSTA|REPLY»")

DESAFIO = licao(("O catálogo que compila e ainda falha", "The catalogue that compiles and still fails"), 26, [], [
    codigo(("Este código está verde no compilador e quebra em produção: um registro veio sem preço, outro com o preço em texto. Escreva `lerResposta(texto)`. JSON quebrado ou sem a lista `itens` **lança** um erro com frase clara. Do contrário, devolve as boas e os inválidos, com posição e um motivo que distingue **preço ausente** de **preço inválido**.",
            "This code is green in the compiler and breaks in production: one record came with no price, another with the price as text. Write `readReply(text)`. Broken JSON, or JSON with no `items` list, **throws** an error with a clear sentence. Otherwise it returns the good ones and the invalid ones, with position and a reason that tells **price missing** from **price invalid**."), _contrato + """
export function lerResposta(texto: string): Leitura {
  const dados: { itens: Peca[] } = JSON.parse(texto);
  return { pecas: dados.itens, invalidos: [] };
}
""", _validar, [
        ("teste", "expect(lerResposta(JSON.stringify({ itens: [{ id: 'a', nome: 'x', preco: 0 }] }))).toEqual({ pecas: [{ id: 'a', nome: 'x', preco: 0 }], invalidos: [] });", "Uma peça boa, com preço 0, passa.", "A good piece, with price 0, passes."),
        ("teste", "const r = lerResposta(JSON.stringify({ itens: [{ id: 'a', nome: 'x', preco: 1 }, { id: 'b', nome: 'y' }, { id: 'c', nome: 'z', preco: '90' }] })); expect(r.pecas.map(p => p.id)).toEqual(['a']); expect(r.invalidos.map(i => i.posicao)).toEqual([2, 3]);", "O registro sem preço e o com preço em texto vão para `invalidos`, nas posições 2 e 3.", "The record with no price and the one with a text price go to `invalid`, at positions 2 and 3."),
        ("teste", "const r = lerResposta(JSON.stringify({ itens: [{ id: 'b', nome: 'y' }, { id: 'c', nome: 'z', preco: '90' }, { id: 'd', nome: 'w', preco: null }, { id: 'e', nome: 'w', preco: -2 }] })); const m = r.invalidos.map(i => i.motivo); expect(m[0]).toMatch(/«ausente|missing»/); expect(m[1]).toMatch(/«inv[áa]lido|invalid»/); expect(m[2]).toMatch(/«ausente|missing»/); expect(m[3]).toMatch(/«inv[áa]lido|invalid»/);", "Sem preço (ou `null`): “preço ausente”. `'90'` e negativo: “preço inválido”.", "No price (or `null`): “price missing”. `'90'` and negative: “price invalid”."),
        ("teste", "for (const t of ['', '<html>', '{', 'null', '[]', '{}', '{\"itens\": 3}']) { let e: unknown = null; try { lerResposta(t); } catch (x) { e = x; } expect(e).toBeInstanceOf(Error); expect((e as Error).message).not.toMatch(/undefined|JSON at|Unexpected|Cannot read/); }", "Resposta quebrada, ou sem a lista `itens`: lance um erro com a **sua** frase, não com a mensagem crua do `JSON.parse`.", "A broken reply, or one with no `items` list: throw an error with **your** sentence, not `JSON.parse`'s raw message.")],
           [("Duas perguntas diferentes: a resposta presta? E cada registro presta?", "Two different questions: is the reply any good? And is each record any good?"), ("A primeira lança erro; a segunda separa. Reaproveite a ideia de `lerPeca(x: unknown): Peca | string`.", "The first throws; the second splits. Reuse the idea of `readPiece(x: unknown): Piece | string`."), ("`let bruto: unknown; try { bruto = JSON.parse(texto); } catch { throw new Error('A resposta não é um JSON.'); }`, e depois `'itens' in bruto && Array.isArray(bruto.itens)`.", "`let raw: unknown; try { raw = JSON.parse(text); } catch { throw new Error('The reply is not JSON.'); }`, and then `'items' in raw && Array.isArray(raw.items)`.")],
           ("A anotação `{ itens: Peca[] }` era só uma promessa. Agora existe uma prova.", "The annotation `{ items: Piece[] }` was only a promise. Now there is a proof."), quem="lumen"),
    codigo(("Agora a tela, com `lerResposta` pronta. `Catalogo` recebe `buscar(sinal)`, que devolve o texto da resposta. Trate carregando, falha com `Tentar de novo`, vazio e sucesso. Registros inválidos aparecem num `role=\"status\"`, um por item (`Registro 2: preço ausente`), sem esconder as peças boas, que ficam na lista `Peças` como `Lua: R$ 120,00`: o `Intl.NumberFormat` escreve o dinheiro do jeito do Brasil. Na falha, uma frase para gente; o erro cru vai para o `console.error`. `Tentar de novo` some ao ser clicado: leve o foco a algo que fica, como um título.",
            "Now the screen, with `readReply` ready. `Catalogue` takes `load(signal)`, which returns the reply's text. Handle loading, failure with `Try again`, empty and success. Invalid records appear in a `role=\"status\"`, one per item (`Record 2: price missing`), without hiding the good pieces, which go in the `Pieces` list as `Moon: $120.00`: `Intl.NumberFormat` writes money the way the country does. On failure, a sentence for people; the raw error goes to `console.error`. `Try again` vanishes when clicked: move focus to something that stays, such as a heading."), {
        "/App.tsx": """
import { useEffect, useState } from 'react';
import { lerResposta, type Tela } from './catalogo';

export function Catalogo({ buscar }: { buscar: (sinal: AbortSignal) => Promise<string> }) {
  const [tela, setTela] = useState<Tela>({ tipo: 'carregando' });
  return <p>{tela.tipo}</p>;
}
""" + _demo, "/catalogo.ts": _validar}, {"/App.tsx": _mesa + _demo}, [
        ("teste", "render(<Catalogo buscar={() => new Promise(() => {})} />); expect(screen.getByRole('status')).toHaveTextContent('«Abrindo|Opening»'); expect(screen.queryByRole('list')).toBeNull();", "Enquanto espera: um `role=\"status\"` com `Abrindo o catálogo...`.", "While waiting: a `role=\"status\"` with `Opening the catalogue...`."),
        ("teste", "const b = async () => «RESPOSTA|REPLY»; render(<Catalogo buscar={b} />); const l = await screen.findByRole('list', { name: '«Peças|Pieces»' }); expect(within(l).getAllByRole('listitem').map(x => x.textContent?.replace(/\\s/g, ' '))).toEqual(['«Lua|Moon»: «R$ 120,00|$120.00»', '«Cortesia|Courtesy»: «R$ 0,00|$0.00»']);", "As duas peças boas ficam numa lista chamada `Peças`, com o preço em reais: `new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL' }).format(120)`.", "The two good pieces go in a list named `Pieces`, with the price in dollars: `new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD' }).format(120)`."),
        ("teste", "const b = async () => «RESPOSTA|REPLY»; render(<Catalogo buscar={b} />); const s = await screen.findByText(/«Registro 2|Record 2»/); expect(s).toHaveTextContent('«preço ausente|price missing»'); expect(screen.getByText(/«Registro 3|Record 3»/)).toHaveTextContent('«preço inválido|price invalid»'); expect(screen.getByRole('status')).toContain; expect(screen.getAllByRole('status').flatMap(x => within(x).queryAllByRole('listitem'))).toHaveLength(2);".replace(" expect(screen.getByRole('status')).toContain;", ""), "Os dois registros ruins precisam aparecer num `role=\"status\"`, com posição e motivo.", "The two bad records must appear in a `role=\"status\"`, with position and reason."),
        ("teste", "let n = 0; const b = async () => { if (n++ === 0) throw new Error('«rede fora|network down»'); return «RESPOSTA|REPLY»; }; render(<Catalogo buscar={b} />); expect(await screen.findByRole('alert')).toBeInTheDocument(); expect(screen.getByRole('alert')).not.toHaveTextContent('«rede fora|network down»'); await user.click(screen.getByRole('button', { name: '«Tentar de novo|Try again»' })); expect(document.body).not.toHaveFocus(); expect(await screen.findByRole('list', { name: '«Peças|Pieces»' })).toBeInTheDocument(); expect(screen.queryByRole('alert')).toBeNull();", "Falhou: `role=\"alert\"` e o botão `Tentar de novo`, que busca outra vez e traz as peças. A mensagem crua do erro não vai para a tela, e o foco não pode sumir com o botão: ponha um ref e `tabIndex={-1}` num título.", "Failed: `role=\"alert\"` and the `Try again` button, which fetches again and brings the pieces. The error's raw message does not go on screen, and focus must not vanish with the button: put a ref and `tabIndex={-1}` on a heading."),
        ("teste", "const b = async () => '<html>'; render(<Catalogo buscar={b} />); expect(await screen.findByRole('alert')).toBeInTheDocument();", "Uma resposta que não é JSON também é falha: o erro de `lerResposta` precisa chegar à tela.", "A reply that is not JSON is a failure too: `readReply`'s error must reach the screen."),
        ("teste", "const b = async () => '{\"itens\": []}'; const { container } = render(<Catalogo buscar={b} />); await waitFor(() => expect(container).toHaveTextContent('«Nenhuma peça por aqui.|No pieces here.»')); expect(screen.queryByRole('alert')).toBeNull();", "Catálogo vazio não é erro: diga `Nenhuma peça por aqui.`.", "An empty catalogue is not an error: say `No pieces here.`."),
        ("teste", "const b = async () => «RESPOSTA|REPLY»; const { container } = render(<Catalogo buscar={b} />); await screen.findByRole('list', { name: '«Peças|Pieces»' }); expect(await _axe(container)).toEqual([]);", "A verificação de acessibilidade achou um problema.", "The accessibility check found a problem.")],
           [("Ligue o que já fez: o efeito da lição 3, a tentativa da lição 4 e os quatro casos da lição 1.", "Connect what you already built: lesson 3's effect, lesson 4's attempt and lesson 1's four cases."), ("Chame `lerResposta(texto)` dentro do `then`, para o erro dela cair no mesmo `catch`.", "Call `readReply(text)` inside the `then`, so its error lands in the same `catch`."), ("Em `pronto`: primeiro `{invalidos.length > 0 && <div role=\"status\">...</div>}`, depois o vazio ou `<ul aria-label=\"Peças\">`.", "In `ready`: first `{invalid.length > 0 && <div role=\"status\">...</div>}`, then empty or `<ul aria-label=\"Pieces\">`.")],
           ("A tela conta tudo o que sabe e nada do que não sabe.", "The screen tells everything it knows and nothing it does not."), react=True, editaveis=["/App.tsx"], quem="rosa"),
    codigo(("Escreva os testes que impedem a volta do defeito. Se for clicar em algo, comece com `const user = userEvent.setup()`. A tela já está pronta, e **quatro** versões quebradas esperam: uma inventa preço, uma esconde os inválidos, uma trata vazio como espera e outra nunca sai do carregando quando falha.",
            "Write the tests that keep the defect from coming back. If you click on something, start with `const user = userEvent.setup()`. The screen is ready, and **four** broken versions await: one invents a price, one hides the invalid records, one treats empty as waiting and another never leaves loading when it fails."), {
        "/App.test.tsx": """
import { expect, test } from 'vitest';
import { render, screen } from '@testing-library/react';
import { Catalogo } from './App';

const responde = (itens: unknown[]) => async () => JSON.stringify({ itens });

test('«mostra as peças boas|shows the good pieces»', async () => {
  render(<Catalogo buscar={responde([{ id: 'a', nome: '«Lua|Moon»', preco: 120 }])} />);
  expect(await screen.findByText(/«120,00|120\\.00»/)).toBeInTheDocument();
});
""".replace("responde", "«responde|replies»"), "/App.tsx": _mesa, "/catalogo.ts": _validar}, {
        "/App.test.tsx": """
import { expect, test } from 'vitest';
import { render, screen } from '@testing-library/react';
import { Catalogo } from './App';

const responde = (itens: unknown[]) => async () => JSON.stringify({ itens });

test('«mostra as peças boas|shows the good pieces»', async () => {
  render(<Catalogo buscar={responde([{ id: 'a', nome: '«Lua|Moon»', preco: 120 }])} />);
  expect(await screen.findByText(/«120,00|120\\.00»/)).toBeInTheDocument();
});

test('«avisa do registro sem preço, sem inventar um|reports the record with no price, inventing none»', async () => {
  render(<Catalogo buscar={responde([{ id: 'a', nome: '«Lua|Moon»', preco: 120 }, { id: 'b', nome: '«Sol|Sun»' }])} />);
  expect(await screen.findByText(/«Registro|Record» 2/)).toBeInTheDocument();
  expect(screen.queryByText(/«Sol|Sun»/)).toBeNull();
});

test('«vazio não é espera|empty is not waiting»', async () => {
  render(<Catalogo buscar={responde([])} />);
  expect(await screen.findByText('«Nenhuma peça por aqui.|No pieces here.»')).toBeInTheDocument();
});

test('«a falha aparece, com saída|a failure shows, with a way out»', async () => {
  render(<Catalogo buscar={async () => { throw new Error('x'); }} />);
  expect(await screen.findByRole('alert')).toBeInTheDocument();
  expect(screen.getByRole('button', { name: '«Tentar de novo|Try again»' })).toBeEnabled();
});
""".replace("responde", "«responde|replies»")}, [],
           [("Um teste por defeito: sem preço, inválidos à vista, vazio e falha.", "One test per defect: no price, invalid records on view, empty and failure."), ("`findBy` espera a tela mudar. Para “não inventou”, `queryByText(/Sol/)` precisa ser nulo na lista de peças.", "`findBy` waits for the screen to change. For “did not invent”, `queryByText(/Sun/)` must be null in the piece list."), ("Falha: `buscar={async () => { throw new Error('x'); }}` e `expect(await screen.findByRole('alert')).toBeInTheDocument()`.", "Failure: `load={async () => { throw new Error('x'); }}` and `expect(await screen.findByRole('alert')).toBeInTheDocument()`.")],
           ("Bom, incompleto, vazio e quebrado: os quatro dados que qualquer tela deveria enfrentar antes de ir para o ar.", "Good, incomplete, empty and broken: the four kinds of data any screen should face before going live."), react=True, editaveis=["/App.test.tsx"], principal="/App.test.tsx", testes=["/App.test.tsx"], minTestes=4, quem="lumen", mutantes=[
               ("/catalogo.ts", _validar.replace("return '«preço ausente|price missing»'", "return { id: bruto.id, nome: bruto.nome, preco: 0 }"), "O registro sem preço apareceu como `R$ 0,00`, e nenhum teste reclamou.", "The record with no price showed as `$0.00`, and no test complained."),
               ("/App.tsx", _mesa.replace("invalidos.length > 0 &&", "invalidos.length > 99 &&"), "Escondi o aviso dos inválidos. Teste que `Registro 2` aparece.", "I hid the notice about invalid records. Test that `Record 2` appears."),
               ("/App.tsx", _mesa.replace("«Nenhuma peça por aqui.|No pieces here.»", "«Abrindo o catálogo...|Opening the catalogue...»"), "Com o catálogo vazio, a tela agora diz que ainda está abrindo. Teste a resposta com `[]`.", "With an empty catalogue, the screen now says it is still opening. Test the reply with `[]`."),
               ("/App.tsx", _mesa.replace("setTela({ tipo: 'falhou' })", "void e"), "Quando a busca falha, a tela fica em “Abrindo” para sempre. Teste uma busca que rejeita.", "When the fetch fails, the screen says “Opening” forever. Test a fetch that rejects.")]),
], ("Compilar não prova o dado. Prove na porta, mostre cada estado e escreva o teste que o provoca.", "Compiling does not prove the data. Prove it at the door, show every state and write the test that provokes each one."), quem="lumen")
