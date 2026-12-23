"""Mundo 06 · Panes: componentes, props, composição e render puro. A janela é feita de vidros que se encaixam."""
from base import P, T, banca, classificar, codigo, encaixe, escolha, glossario, ideia, licao, linha, op, ordenar

glossario({"moldura": "frame", "conteudo": "content", "rodape": "footer", "rotulo": "caption", "cartao": "card", "aviso": "notice", "botao": "button", "disponivel": "available", "prateleira": "shelf", "quebrada": "broken", "trincas": "cracks", "lua": "moon", "sol": "sun", "acao": "action", "acoes": "actions", "barra": "bar",
           "estoque": "stock", "selo": "badge", "esgotada": "soldOut", "destaque": "highlight", "contador": "counter", "ordenadas": "sorted", "vitrine": "showcase", "aceso": "lit", "apagado": "off", "acesa": "lit", "apagada": "off", "icone": "icon", "aoClicar": "onSelect", "link": "link", "endereco": "address", "variante": "variant", "principal": "primary", "perigo": "danger", "discreto": "subtle", "painel": "pane", "paineis": "panes",
           "livres": "free", "nomes": "names", "itens": "items", "desenhar": "draw", "chave": "key", "raiz": "root", "vazio": "empty", "pagina": "page", "medidas": "measures", "dica": "hint", "foto": "photo", "legenda": "legend", "resumo": "summary", "somar": "addUp", "artesao": "artisan", "painelPeca": "piecePane", "situacao": "stage"})

MUNDO = {"numero": "06", "nome": "Panes", "lugar": "m06",
         "titulo": P("Painéis", "Panes"),
         "abertura": P("Uma janela grande é feita de painéis pequenos. Cada componente recebe suas props, desenha a sua parte e não mexe na dos outros.", "A large window is made of small panes. Each component takes its props, draws its part and leaves the others alone."),
         "competencia": P("Criar componentes React com props bem tipadas, compor com `children`, impedir props que se contradizem e manter o render puro", "Build React components with well-typed props, compose with `children`, rule out contradictory props and keep rendering pure")}

LICOES = [
    licao(("Uma função que desenha", "A function that draws"), 11, [
        ideia(("Componente", "Component"), [
            ("Um componente React é uma **função** que recebe um objeto, as **props**, e devolve o que deve aparecer na tela. Você já sabe tipar funções e objetos, então já sabe tipar componentes.",
             "A React component is a **function** that takes an object, its **props**, and returns what should appear on screen. You already know how to type functions and objects, so you already know how to type components."),
            ("A sintaxe parecida com HTML é o **JSX**. Entre chaves vai qualquer expressão de JavaScript. O nome começa com maiúscula: é assim que `<Peca />` se distingue de uma etiqueta comum.",
             "The HTML-like syntax is **JSX**. Between braces goes any JavaScript expression. The name starts with a capital: that is how `<Piece />` differs from an ordinary tag.")],
            termo=(("Props", "Props"), ("Os dados que um componente recebe de quem o usa. Só leitura.", "The data a component receives from whoever uses it. Read-only."))),
        ideia(("A descrição, não a tela", "The description, not the screen"), [
            ("`<Peca nome=\"lua\" />` não desenha nada na hora. Cria um objeto que **descreve** o que você quer. O React chama a função quando precisa, compara a descrição nova com a anterior e muda no DOM só o que mudou.",
             "`<Piece name=\"moon\" />` draws nothing on the spot. It creates an object that **describes** what you want. React calls the function when it needs to, compares the new description with the last and changes in the DOM only what changed."),
            ("Por isso você nunca escreve “mude o texto”. Escreve “com estas props, fica assim”.",
             "So you never write “change the text”. You write “with these props, it looks like this”.")],
            quem="rosa", **T("""
type PecaProps = { nome: string; altura: number };

function Peca({ nome, altura }: PecaProps) {
  return (
    <article>
      <h3>{nome}</h3>
      <p>{altura / 10} cm</p>
    </article>
  );
}

export const App = () => <Peca nome="«lua|moon»" altura={250} />;
""", react=True)),
        ideia(("Onde tudo começa", "Where it all starts"), [
            ("Num projeto de verdade há um `index.html` com um `<div id=\"root\">` vazio e um `main.tsx` que entrega essa caixa ao React. Dali para baixo, tudo é componente. Você escreve isto uma vez por projeto, e o molde do Vite já traz pronto.",
             "In a real project there is an `index.html` with an empty `<div id=\"root\">` and a `main.tsx` that hands that box to React. From there down, everything is a component. You write this once per project, and the Vite template ships it ready."),
            ("Repare no `if`: `getElementById` pode devolver `null`, e muita gente cala isso com um `!`. Duas linhas dizem o que houve no dia em que alguém mudar o `id`.",
             "Notice the `if`: `getElementById` may return `null`, and many people silence that with a `!`. Two lines tell you what happened the day someone changes the `id`.")],
            quem="lumen", **T("""
import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import { App } from './App';

const raiz = document.getElementById('root');
if (!raiz) throw new Error('«Falta o #root no index.html|#root is missing from index.html»');

createRoot(raiz).render(<StrictMode><App /></StrictMode>);
""", solto=True)),
    ], [
        linha(("Uma destas linhas o compilador recusa. Qual?", "The compiler refuses one of these lines. Which?"), """
type Props = { nome: string; altura: number; cor?: string };
export function Peca({ nome, altura, cor = 'azul' }: Props) {
  return <p className={cor}>{nome}: {altura * 2} mm</p>;
}
export const a = <Peca nome="A-1" altura={25} />;
export const b = <Peca altura={0} nome={'B' + 2} cor="rubi" />;
export const c = <Peca nome="C-3" altura="40" />;
export const d = <Peca nome={`D-${4}`} altura={Number('80')} />;
""", 7, "Type 'string' is not assignable to type 'number'.",
              [("Compare cada prop com o tipo `Props`.", "Compare each prop with the `Props` type."), ("Entre aspas, a prop é sempre texto. Para outros valores, use chaves.", "In quotes, a prop is always text. For other values, use braces."), ("Na linha 7, `altura=\"40\"` é o texto `'40'`.", "On line 7, `height=\"40\"` is the text `'40'`.")],
              ("Em HTML tudo é texto. Em JSX, `\"40\"` é texto e `{40}` é número, e quem confere é o mesmo compilador de sempre.", "In HTML everything is text. In JSX, `\"40\"` is text and `{40}` is a number, and the same old compiler does the checking."),
              fbs={3: ("`{altura * 2}`: qualquer expressão cabe entre chaves, e `altura` é número.", "`{height * 2}`: any expression fits between braces, and `height` is a number."), 6: ("A ordem das props não importa, e `cor` é opcional.", "Prop order does not matter, and `color` is optional."), 8: ("`Number('80')` é número: a chave entrega o valor calculado.", "`Number('80')` is a number: the braces hand over the computed value.")}, erra=2322, react=True),
        codigo(("Crie `CartaoPeca`. Ele recebe `nome`, `altura` (em mm) e `prateleira?` (número). Mostra o nome num `<h3>`, a altura como `25 cm` e, se houver prateleira, `Prateleira 3`. Sem prateleira, mostra `Sem lugar`. A prateleira 0 existe.",
                "Create `PieceCard`. It takes `name`, `height` (in mm) and `shelf?` (number). It shows the name in an `<h3>`, the height as `25 cm` and, if there is a shelf, `Shelf 3`. With no shelf, it shows `No place`. Shelf 0 exists."), """
export function «CartaoPeca|PieceCard»() {
  return <article></article>;
}

export const Mostra = () => (
  <>
    <«CartaoPeca|PieceCard» />
  </>
);
""", """
type Props = { nome: string; altura: number; prateleira?: number };

export function «CartaoPeca|PieceCard»({ nome, altura, prateleira }: Props) {
  return (
    <article>
      <h3>{nome}</h3>
      <p>{altura / 10} cm</p>
      <p>{prateleira === undefined ? '«Sem lugar|No place»' : `«Prateleira|Shelf» ${prateleira}`}</p>
    </article>
  );
}

export const Mostra = () => (
  <>
    <«CartaoPeca|PieceCard» nome="«Lua|Moon»" altura={250} prateleira={0} />
  </>
);
""", [("tipo", "type _P = Parameters<typeof «CartaoPeca|PieceCard»>[0];\ntype _a = Vale<Igual<_P['altura'], number>>; type _b = Vale<Igual<_P['prateleira'], number | undefined>>; type _c = Vale<Igual<_P['nome'], string>>;", "As props precisam ser `nome: string`, `altura: number` e `prateleira?: number`.", "The props must be `name: string`, `height: number` and `shelf?: number`."),
      ("teste", "render(<«CartaoPeca|PieceCard» nome='Sol' altura={250} prateleira={3} />); expect(screen.getByRole('heading', { name: 'Sol', level: 3 })).toBeInTheDocument();", "O nome precisa aparecer num `<h3>`.", "The name must appear in an `<h3>`."),
      ("teste", "const { container } = render(<«CartaoPeca|PieceCard» nome='Sol' altura={250} prateleira={3} />); expect(container).toHaveTextContent('25 cm'); expect(container).toHaveTextContent('«Prateleira|Shelf» 3');", "Com 250 mm e prateleira 3, mostre `25 cm` e `Prateleira 3`.", "With 250 mm and shelf 3, show `25 cm` and `Shelf 3`."),
      ("teste", "const { container } = render(<«CartaoPeca|PieceCard» nome='Sol' altura={80} />); expect(container).toHaveTextContent('«Sem lugar|No place»'); expect(container).not.toHaveTextContent('undefined');", "Sem prateleira, mostre `Sem lugar`.", "With no shelf, show `No place`."),
      ("teste", "const { container } = render(<«CartaoPeca|PieceCard» nome='Sol' altura={80} prateleira={0} />); expect(container).toHaveTextContent('«Prateleira|Shelf» 0');", "A prateleira 0 existe: pergunte por `undefined`.", "Shelf 0 exists: ask about `undefined`.")],
               [("Comece pelo tipo das props, como faria com qualquer função.", "Start with the props type, as you would for any function."), ("Dentro do JSX não cabe `if`, mas cabe `condição ? a : b` entre chaves.", "An `if` does not fit inside JSX, but `condition ? a : b` between braces does."), ("`` <p>{prateleira === undefined ? 'Sem lugar' : `Prateleira ${prateleira}`}</p> ``", "`` <p>{shelf === undefined ? 'No place' : `Shelf ${shelf}`}</p> ``")],
               ("O seu primeiro painel. O mesmo zero do mundo 4 aparece aqui, agora na tela.", "Your first pane. The same zero from world 4 shows up here, now on screen."), pecas=["type Props = {", "<h3>{nome}</h3>", "{altura / 10}", "=== undefined ?"], react=True),
        escolha(("Alguém escreveu `function cartao(props: Props)` e usou `<cartao nome=\"lua\" />`. Por que não funciona?", "Someone wrote `function card(props: Props)` and used `<card name=\"moon\" />`. Why does it not work?"), [
            op("Com minúscula, o JSX procura uma etiqueta HTML chamada `cartao`", "In lower case, JSX looks for an HTML tag called `card`", "Isso. O TypeScript avisa que ela não existe em `JSX.IntrinsicElements`; a função nunca é chamada.", "Yes. TypeScript says it does not exist in `JSX.IntrinsicElements`; the function is never called.", ok=True),
            op("A função precisa ser escrita como seta para o React reconhecer", "The function must be an arrow function for React to recognise it", "Os dois jeitos funcionam igual.", "Both ways work the same."),
            op("Faltou `React.FC`, que é o que transforma a função em componente", "`React.FC` is missing, which is what turns the function into a component", "`React.FC` é só um tipo, e hoje quase ninguém precisa dele. Tipar as props basta.", "`React.FC` is only a type, and hardly anyone needs it today. Typing the props is enough."),
            op("O componente precisa desmontar as props na lista de parâmetros", "The component must destructure its props in the parameter list", "`props.nome` funciona igual. Desmontar é estilo.", "`props.name` works the same. Destructuring is style.")],
                [("O que diferencia `<div />` de `<Peca />` para o compilador?", "What tells `<div />` from `<Piece />` for the compiler?"), ("A primeira letra.", "The first letter."), ("Minúscula vira o texto `'cartao'`; maiúscula vira a variável `Cartao`.", "Lower case becomes the text `'card'`; upper case becomes the variable `Card`.")],
                ("Maiúscula para os seus, minúscula para os do HTML.", "Capital for yours, lower case for HTML's."), quem="rosa"),
    ], ("Componente é uma função das props para a tela. Aspas dão texto; chaves dão qualquer valor.", "A component is a function from props to screen. Quotes give text; braces give any value.")),

    licao(("Vidro dentro de vidro", "Glass within glass"), 11, [
        ideia(("children", "children"), [
            ("O que você põe entre a abertura e o fechamento de um componente chega na prop `children`. O tipo é `ReactNode`: elementos, texto, número, listas, ou nada.",
             "Whatever you put between a component's opening and closing tags arrives in the `children` prop. Its type is `ReactNode`: elements, text, numbers, lists, or nothing."),
            ("Assim a `Moldura` cuida da borda e do título, sem saber o que vai dentro.",
             "So the `Frame` handles the border and the title, without knowing what goes inside.")],
            termo=(("ReactNode", "ReactNode"), ("Tudo o que o React sabe mostrar, inclusive nada.", "Everything React can show, including nothing.")), **T("""
import type { ReactNode } from 'react';

function Moldura({ titulo, children }: { titulo: string; children: ReactNode }) {
  return (
    <section>
      <h2>{titulo}</h2>
      {children}
    </section>
  );
}
""", react=True)),
        ideia(("Compor em vez de configurar", "Compose instead of configuring"), [
            ("Um componente com `mostrarIcone`, `semRodape`, `tituloGrande` e `modoCompacto` tem 16 aparências possíveis, e ninguém testou todas. É a **sopa de booleanos**.",
             "A component with `showIcon`, `noFooter`, `bigTitle` and `compactMode` has 16 possible looks, and nobody tested them all. That is the **boolean soup**."),
            ("Prefira receber pedaços prontos: `rodape={<Preco valor={90} />}`. Quem usa decide o que entra, e o componente de fora não precisa conhecer cada caso.",
             "Prefer taking ready-made pieces: `footer={<Price value={90} />}`. Whoever uses it decides what goes in, and the outer component need not know every case.")],
            quem="lumen"),
    ], [
        encaixe(("O que cabe em `conteudo`?", "What fits in `content`?"), """
import type { ReactNode } from 'react';
type Moldura = { titulo: string; conteudo: ReactNode };
""", [
            ("{ titulo: 'A', conteudo: <p>«Vidro azul|Blue glass»</p> }", True, "Um elemento é o caso mais comum.", "An element is the most common case."),
            ("{ titulo: 'A', conteudo: null }", True, "`null` quer dizer “não mostre nada”, e é um `ReactNode`.", "`null` means “show nothing”, and it is a `ReactNode`."),
            ("{ titulo: 'A', conteudo: ['a', 2, <b key='b'>c</b>] }", True, "Listas de nós também são nós.", "Lists of nodes are nodes too."),
            ("{ titulo: 'A', conteudo: { nome: 'A-1' } }", False, "Um objeto comum não é mostrável. Quando rodasse, daria “Objects are not valid as a React child”.", "A plain object cannot be shown. At run time it would say “Objects are not valid as a React child”."),
            ("{ titulo: 'A', conteudo: () => <p>x</p> }", False, "Uma função não é um nó: chame-a, ou use-a como componente.", "A function is not a node: call it, or use it as a component."),
            ("{ titulo: <b>A</b>, conteudo: 'A' }", False, "`titulo` pede texto, e um elemento não é texto.", "`title` asks for text, and an element is not text.")],
                [("O que o React sabe escrever na tela sem ajuda?", "What can React put on screen with no help?"), ("Elementos, textos, números, listas disso e nada (`null`, `undefined`, `false`).", "Elements, text, numbers, lists of those and nothing (`null`, `undefined`, `false`)."), ("Não cabem o objeto, a função e o título em negrito.", "The object, the function and the bold title do not fit.")],
                ("`ReactNode` é largo de propósito. Quando precisar de um texto, peça `string`.", "`ReactNode` is wide on purpose. When you need text, ask for `string`."), react=True),
        codigo(("`Moldura` acumulou booleanos. Refaça com composição: ela recebe `titulo`, `children` e um `rodape?` pronto. O título vai num `<h2>`; o rodapé, num `<footer>`, que **só existe** quando há rodapé. Depois monte `Mostra` com duas molduras: uma com rodapé, outra sem.",
                "`Frame` piled up booleans. Redo it with composition: it takes `title`, `children` and a ready-made `footer?`. The title goes in an `<h2>`; the footer in a `<footer>`, which **only exists** when there is one. Then build `Demo` with two frames: one with a footer, one without."), """
type Props = { titulo: string; texto: string; mostrarPreco?: boolean; preco?: number; semRodape?: boolean; esgotada?: boolean };

export function Moldura(props: Props) {
  return (
    <section>
      <h2>{props.titulo}</h2>
      <p>{props.texto}</p>
      <footer>
        {!props.semRodape && props.mostrarPreco && <span>R$ {props.preco}</span>}
        {!props.semRodape && props.esgotada && <strong>«Esgotada|Sold out»</strong>}
      </footer>
    </section>
  );
}

export const Mostra = () => <Moldura titulo="A-1" texto="«Vidro azul|Blue glass»" mostrarPreco preco={90} />;
""".replace("mostrarPreco", "«mostrarPreco|showPrice»").replace("semRodape", "«semRodape|noFooter»"), """
import type { ReactNode } from 'react';

type Props = { titulo: string; children: ReactNode; rodape?: ReactNode };

export function Moldura({ titulo, children, rodape }: Props) {
  return (
    <section>
      <h2>{titulo}</h2>
      {children}
      {rodape != null && rodape !== false && <footer>{rodape}</footer>}
    </section>
  );
}

export const Mostra = () => (
  <>
    <Moldura titulo="A-1" rodape={<span>R$ 90</span>}>
      <p>«Vidro azul|Blue glass»</p>
    </Moldura>
    <Moldura titulo="B-2">
      <p>«Vidro rubi|Ruby glass»</p>
    </Moldura>
  </>
);
""", [("tipo", "type _P = Parameters<typeof Moldura>[0];\nconst _p: _P = { titulo: 'A', children: [<p key='a'>x</p>, 'b'], rodape: <b>c</b> };\nconst _q: _P = { titulo: 'A', children: null };", "As props são `titulo`, `children: ReactNode` e `rodape?: ReactNode`. Os booleanos saem.", "The props are `title`, `children: ReactNode` and `footer?: ReactNode`. The booleans go."),
      ("teste", "render(<Moldura titulo='A-1'><button>x</button></Moldura>); expect(screen.getByRole('heading', { name: 'A-1', level: 2 })).toBeInTheDocument(); expect(screen.getByRole('button', { name: 'x' })).toBeInTheDocument();", "O título vai num `<h2>`, e o que vier em `children` precisa aparecer.", "The title goes in an `<h2>`, and whatever comes in `children` must appear."),
      ("teste", "const { container } = render(<Moldura titulo='A' rodape={<b>90</b>}>x</Moldura>); expect(container.querySelector('footer')).toHaveTextContent('90');", "O rodapé recebido precisa aparecer dentro de um `<footer>`.", "The footer received must appear inside a `<footer>`."),
      ("teste", "const { container } = render(<Moldura titulo='A'>x</Moldura>); expect(container.querySelector('footer')).toBeNull();", "Sem rodapé, nem o `<footer>` deve existir: vazio, ele ainda ocupa lugar.", "With no footer, the `<footer>` should not exist either: even empty, it takes up space."),
      ("teste", "const { container } = render(<Moldura titulo='A' rodape={false}>x</Moldura>); expect(container.querySelector('footer')).toBeNull();", "`rodape={esgotada && <b/>}` entrega `false` quando não está esgotada, e isso é muito comum. `false` também quer dizer “sem rodapé”.", "`footer={soldOut && <b/>}` hands over `false` when it is not sold out, which is very common. `false` also means “no footer”."),
      ("teste", "const { container } = render(<Mostra />); expect(screen.getAllByRole('heading', { level: 2 })).toHaveLength(2); expect(container.querySelectorAll('footer')).toHaveLength(1);", "`Mostra` precisa ter duas molduras, e só uma com rodapé.", "`Demo` must have two frames, and only one with a footer.")],
               [("O que muda entre uma moldura e outra? Isso vira pedaço recebido.", "What changes between one frame and another? That becomes a piece you receive."), ("`{children}` no lugar do texto, e `rodape?: ReactNode` no lugar dos booleanos.", "`{children}` in place of the text, and `footer?: ReactNode` in place of the booleans."), ("`{rodape != null && rodape !== false && <footer>{rodape}</footer>}`", "`{footer != null && footer !== false && <footer>{footer}</footer>}`")],
               ("De 6 props para 3, e a moldura aceita um rodapé que você ainda nem inventou.", "From 6 props to 3, and the frame accepts a footer you have not even thought of yet."), pecas=["children: ReactNode", "{children}", "rodape != null &&", "<footer>"], react=True),
        escolha(("A página passa `cliente` para `Painel`, que passa para `Moldura`, que passa para `Rodape`, o único que usa. Qual é o primeiro conserto a tentar?", "The page passes `customer` to `Pane`, which passes it to `Frame`, which passes it to `Footer`, the only one that uses it. What is the first fix to try?"), [
            op("Montar o `<Rodape cliente={cliente} />` na página e passá-lo pronto", "Build `<Footer customer={customer} />` on the page and pass it ready-made", "Isso. As camadas do meio recebem um nó e deixam de conhecer o cliente.", "Yes. The layers in between receive a node and no longer know about the customer.", ok=True),
            op("Criar um contexto global com tudo o que a página sabe", "Create a global context holding everything the page knows", "Contexto resolve, mas esconde a dependência. Tente a composição antes; ele volta no mundo 10.", "Context solves it, but hides the dependency. Try composition first; context comes back in world 10."),
            op("Marcar `cliente` como opcional nas camadas que só repassam", "Mark `customer` as optional in the layers that only pass it on", "Aí esquecer no meio do caminho deixa de ser erro. Piorou.", "Then forgetting it halfway is no longer an error. Worse."),
            op("Juntar os quatro componentes num só, para não passar nada", "Merge the four components into one, so nothing is passed", "Some a passagem, e some a possibilidade de usar a moldura em outro lugar.", "The passing goes, and so does the chance to use the frame elsewhere.")],
                [("Quem conhece o cliente? Quem precisa dele?", "Who knows the customer? Who needs it?"), ("As camadas do meio só precisam saber **onde** o rodapé fica.", "The layers in between only need to know **where** the footer goes."), ("Se elas recebem `children` ou `rodape`, o cliente nem passa por elas.", "If they take `children` or `footer`, the customer never goes through them.")],
                ("Muito “prop drilling” é falta de composição, não falta de contexto.", "A lot of “prop drilling” is missing composition, not missing context."), quem="lumen"),
    ], ("Receba pedaços prontos em vez de booleanos. Quem usa decide o que entra na moldura.", "Take ready-made pieces instead of booleans. Whoever uses the frame decides what goes in.")),

    licao(("Props que não brigam", "Props that do not clash"), 12, [
        ideia(("Uma união nas props", "A union in the props"), [
            ("Um componente que às vezes é botão e às vezes é link costuma aceitar `onClick?` e `href?`. E se vierem os dois? E se não vier nenhum? A união discriminada do mundo 4 resolve também aqui.",
             "A component that is sometimes a button and sometimes a link tends to accept `onClick?` and `href?`. What if both come? What if neither does? World 4's discriminated union works here too."),
            ("`never` proíbe às claras: em `{ href: string; onClick?: never }`, passar `onClick` é erro.",
             "`never` forbids it openly: in `{ href: string; onClick?: never }`, passing `onClick` is an error.")],
            **T("""
type Acao =
  | { href: string; onClick?: never }
  | { onClick: () => void; href?: never };

function Botao(props: Acao & { children: string }) {
  if (props.href !== undefined) return <a href={props.href}>{props.children}</a>;
  return <button type="button" onClick={props.onClick}>{props.children}</button>;
}
""", react=True)),
        ideia(("Herdar o que o HTML já sabe", "Inherit what HTML already knows"), [
            ("`ComponentProps<'button'>` traz todas as props de um botão: `disabled`, `onClick`, `aria-label`, `type`. Some as suas e repasse o resto com `...resto`. Quem usa não fica pedindo “dá para aceitar `title` também?”.",
             "`ComponentProps<'button'>` brings every prop a button has: `disabled`, `onClick`, `aria-label`, `type`. Add yours and pass the rest on with `...rest`. Nobody has to ask “can it take `title` too?”."),
            ("A **ordem** importa: o que vem depois ganha. `<button type=\"button\" {...resto}>` deixa quem usa trocar o tipo. O `type` importa porque, dentro de um formulário, botão sem `type` envia o formulário.",
             "**Order** matters: whatever comes later wins. `<button type=\"button\" {...rest}>` lets the user change the type. The `type` matters because, inside a form, a button with no `type` submits the form.")],
            quem="rosa", termo=(("Espalhar props", "Spreading props"), ("`{...resto}` passa cada campo do objeto como uma prop.", "`{...rest}` passes each field of the object as a prop."))),
        ideia(("Um componente para qualquer lista", "One component for any list"), [
            ("Componente é função, então também pode ser **genérico**. `function Lista<T>(props: ListaProps<T>)` liga os itens à função que desenha cada um: quem usa escreve `<Lista itens={pecas} desenhar={p => p.nome} />`, e `p` já é uma `Peca`, sem anotar nada.",
             "A component is a function, so it can be **generic** too. `function List<T>(props: ListProps<T>)` links the items to the function that draws each one: the user writes `<List items={pieces} draw={p => p.name} />`, and `p` is already a `Piece`, with no annotation."),
            ("Em lista, cada item precisa de uma `key` única. O porquê vem no mundo 8; por ora, dê um texto que identifique o item. Aqui, quem usa a lista diz qual é.",
             "In a list, each item needs a unique `key`. The reason comes in world 8; for now, give it a text that identifies the item. Here, whoever uses the list says which.")],
            quem="lumen", termo=(("Componente genérico", "Generic component"), ("Um componente com parâmetro de tipo: o tipo dos itens decide o tipo das outras props.", "A component with a type parameter: the items' type decides the type of the other props.")), **T("""
import type { ReactNode } from 'react';

type SeletorProps<T> = {
  opcoes: readonly T[];
  escolhida: T | null;
  rotulo: (opcao: T) => ReactNode;
  aoEscolher: (opcao: T) => void;
};
""".replace("SeletorProps", "«SeletorProps|PickerProps»").replace("opcoes", "«opcoes|options»").replace("opcao", "«opcao|option»").replace("escolhida", "«escolhida|chosen»").replace("rotulo", "«rotulo|label»").replace("aoEscolher", "«aoEscolher|onChoose»"), react=True)),
    ], [
        linha(("Qual uso o compilador recusa?", "Which use does the compiler refuse?"), """
type Acao = { href: string; onClick?: never } | { onClick: () => void; href?: never };
declare function Botao(props: Acao & { disabled?: boolean; children: string }): React.ReactNode;
const abrir = () => {};

export const a = <Botao href="/pecas">«Ver|View»</Botao>;
export const b = <Botao onClick={abrir}>«Abrir|Open»</Botao>;
export const c = <Botao onClick={abrir} disabled>«Abrir|Open»</Botao>;
export const d = <Botao disabled>«Abrir|Open»</Botao>;
""".replace("declare function Botao(props: Acao & { disabled?: boolean; children: string }): React.ReactNode;", "declare function Botao(props: Acao & { disabled?: boolean; children: string }): import('react').ReactNode;").replace("abrir", "«abrir|open»"), 8, None,
              [("A união exige um dos dois lados completo.", "The union demands one of the two sides, complete."), ("Que linha não tem nem `href` nem `onClick`?", "Which line has neither `href` nor `onClick`?"), ("A linha 8: um botão que não faz nada. Desabilitado ou não, falta dizer a ação.", "Line 8: a button that does nothing. Disabled or not, the action is missing.")],
              ("Com `href?` e `onClick?` soltos, a linha 8 passaria, e alguém acharia o botão morto semanas depois.", "With loose `href?` and `onClick?`, line 8 would pass, and someone would find the dead button weeks later."),
              fbs={5: ("Só `href`: é o caso do link.", "Just `href`: that is the link case."), 7: ("`disabled` sozinho, sem valor, é `true`. E a ação está lá.", "`disabled` on its own, with no value, is `true`. And the action is there.")}, erra=2322, react=True),
        codigo(("Crie `Botao`: tem `variante` (`'principal'` ou `'discreto'`, com padrão `'principal'`) e aceita **tudo** que um `<button>` aceita. A variante vira classe **junto** com o `className` de quem usa, e o tipo padrão é `button`, mas dá para trocar.",
                "Create `Button`: it has a `variant` (`'primary'` or `'subtle'`, defaulting to `'primary'`) and accepts **everything** a `<button>` does. The variant becomes a class **alongside** the caller's `className`, and the default type is `button`, but it can be changed."), """
type Props = { variante: string; onClick: () => void; children: string };

export function Botao({ variante, onClick, children }: Props) {
  return <button className={variante} onClick={onClick}>{children}</button>;
}

export const Mostra = () => <Botao variante="principal" onClick={() => {}}>«Guardar|Save»</Botao>;
""", """
import type { ComponentProps } from 'react';

type Props = ComponentProps<'button'> & { variante?: 'principal' | 'discreto' };

export function Botao({ variante = 'principal', className = '', ...resto }: Props) {
  return <button type="button" {...resto} className={`${variante} ${className}`.trim()} />;
}

export const Mostra = () => <Botao>«Guardar|Save»</Botao>;
""".replace("resto", "«resto|rest»"), [("tipo", "const _a = <Botao aria-label='x' title='y' disabled autoFocus>x</Botao>;", "`Botao` precisa aceitar o que um `<button>` aceita. Use `ComponentProps<'button'>`.", "`Button` must accept what a `<button>` accepts. Use `ComponentProps<'button'>`."),
      ("tipo", "// @ts-expect-error\nconst _a = <Botao variante='«enorme|huge»'>x</Botao>;", "`variante` aceita qualquer texto. Use a união dos dois literais.", "`variant` accepts any text. Use the union of the two literals."),
      ("teste", "render(<Botao>x</Botao>); const b = screen.getByRole('button', { name: 'x' }); expect(b).toHaveClass('principal'); expect(b).toHaveAttribute('type', 'button');", "Sem nada, o botão tem a classe `principal` e `type=\"button\"`.", "With nothing set, the button has the class `primary` and `type=\"button\"`."),
      ("teste", "render(<Botao className='«largo|wide»' variante='discreto'>x</Botao>); expect(screen.getByRole('button')).toHaveClass('«largo|wide»', 'discreto');", "O `className` de quem usa se **soma** à variante. Se você espalha depois, ele apaga a sua classe.", "The caller's `className` **adds** to the variant. If you spread afterwards, it wipes your class."),
      ("teste", "const f = vi.fn(); render(<Botao type='submit' onClick={f} aria-label='«Enviar|Send»'>x</Botao>); const b = screen.getByRole('button', { name: '«Enviar|Send»' }); await user.click(b); expect(f).toHaveBeenCalledTimes(1); expect(b).toHaveAttribute('type', 'submit');", "`type`, `onClick` e `aria-label` de quem usa precisam chegar ao botão. O padrão vem **antes** do espalhamento.", "The caller's `type`, `onClick` and `aria-label` must reach the button. The default goes **before** the spread."),
      ("teste", "const { container } = render(<Botao variante='discreto'>x</Botao>); expect(container.querySelector('button')).not.toHaveAttribute('variante');", "`variante` não é atributo de HTML: tire-a do que é espalhado.", "`variant` is not an HTML attribute: take it out of what is spread.")],
               [("Quais props são suas e quais são do HTML?", "Which props are yours and which are HTML's?"), ("Separe na entrada: `{ variante = 'principal', className = '', ...resto }`.", "Split them on the way in: `{ variant = 'primary', className = '', ...rest }`."), ("`` <button type=\"button\" {...resto} className={`${variante} ${className}`.trim()} /> ``", "`` <button type=\"button\" {...rest} className={`${variant} ${className}`.trim()} /> ``")],
               ("Um botão que toda a equipe pode usar sem abrir o arquivo dele. É assim que as bibliotecas de componentes são escritas.", "A button the whole team can use without opening its file. This is how component libraries are written."), pecas=["ComponentProps<'button'>", "...resto".replace("resto", "«resto|rest»"), "type=\"button\"", "'principal' | 'discreto'"], react=True),
        codigo(("Escreva `Lista`, que serve a peças, clientes ou qualquer outra coisa. Props: `itens` (só leitura), `chaveDe`, que devolve o texto que identifica o item, e `desenhar`, que devolve o que vai dentro de cada `<li>`. Lista vazia mostra o `vazio` recebido, ou `Nada aqui` se não vier, sem nenhum `<ul>`.",
                "Write `List`, which works for pieces, customers or anything else. Props: `items` (read-only), `keyOf`, which returns the text identifying the item, and `draw`, which returns what goes inside each `<li>`. An empty list shows the `empty` it was given, or `Nothing here` if none came, with no `<ul>` at all."), """
type Props = { itens: unknown[]; chaveDe: (item: any) => string; desenhar: (item: any) => string };

export function Lista(props: Props) {
  return <ul></ul>;
}

export const Mostra = () => (
  <Lista itens={[{ id: 'a', nome: '«Lua|Moon»' }, { id: 'b', nome: '«Sol|Sun»' }]} chaveDe={(p) => p.id} desenhar={(p) => p.nome} />
);
""".replace("chaveDe", "«chaveDe|keyOf»").replace("Lista", "«Lista|List»"), """
import type { ReactNode } from 'react';

type Props<T> = {
  itens: readonly T[];
  chaveDe: (item: T) => string;
  desenhar: (item: T) => ReactNode;
  vazio?: ReactNode;
};

export function Lista<T>({ itens, chaveDe, desenhar, vazio = '«Nada aqui|Nothing here»' }: Props<T>) {
  if (itens.length === 0) return <p>{vazio}</p>;
  return <ul>{itens.map((item) => <li key={chaveDe(item)}>{desenhar(item)}</li>)}</ul>;
}

export const Mostra = () => (
  <Lista itens={[{ id: 'a', nome: '«Lua|Moon»' }, { id: 'b', nome: '«Sol|Sun»' }]} chaveDe={(p) => p.id} desenhar={(p) => p.nome} />
);
""".replace("chaveDe", "«chaveDe|keyOf»").replace("Lista", "«Lista|List»"), [("tipo", "const _l: readonly { id: string; n: number }[] = [];\nconst _a = <«Lista|List» itens={_l} «chaveDe|keyOf»={(x) => x.id} desenhar={(x) => <b>{x.n.toFixed(1)}</b>} />;\nconst _b = <«Lista|List» itens={[1, 2]} «chaveDe|keyOf»={(x) => x.toFixed(0)} desenhar={(x) => x} vazio={<i>0</i>} />;", "A lista precisa aceitar qualquer tipo de item, só de leitura, e `desenhar` pode devolver qualquer `ReactNode`. Ligue as props com um `T`.", "The list must accept any type of item, read-only, and `draw` may return any `ReactNode`. Link the props with a `T`."),
      ("tipo", "// @ts-expect-error\nconst _a = <«Lista|List» itens={[{ id: 'a' }]} «chaveDe|keyOf»={(x) => x.id} desenhar={(x) => x.«preco|price»} />;", "`desenhar` leu um campo que não existe, e ninguém avisou: ainda há um `any` no caminho.", "`draw` read a field that does not exist, and nobody warned: there is still an `any` along the way."),
      ("teste", "const { container } = render(<«Lista|List» itens={['a', 'b', 'c']} «chaveDe|keyOf»={x => x} desenhar={x => <b>{x}!</b>} />); expect(screen.getAllByRole('listitem').map(x => x.textContent)).toEqual(['a!', 'b!', 'c!']); expect(container.querySelectorAll('li > b')).toHaveLength(3);", "Um `<li>` para cada item, na ordem, com o que `desenhar` devolveu.", "One `<li>` per item, in order, with whatever `draw` returned."),
      ("teste", "const k = (x: string) => x; const { rerender } = render(<«Lista|List» itens={['a', 'b']} «chaveDe|keyOf»={k} desenhar={x => x} />); const b = screen.getByText('b'); rerender(<«Lista|List» itens={['b', 'a']} «chaveDe|keyOf»={k} desenhar={x => x} />); expect(screen.getByText('b')).toBe(b);", "Ao trocar a ordem, o React refez os itens em vez de movê-los. Use o que `chaveDe` devolve como `key`, não a posição.", "On reordering, React rebuilt the items instead of moving them. Use what `keyOf` returns as the `key`, not the position."),
      ("teste", "const { container, rerender } = render(<«Lista|List» itens={[]} «chaveDe|keyOf»={String} desenhar={String} />); expect(container).toHaveTextContent('«Nada aqui|Nothing here»'); expect(screen.queryByRole('list')).toBeNull(); rerender(<«Lista|List» itens={[]} «chaveDe|keyOf»={String} desenhar={String} vazio={<b>z</b>} />); expect(container.querySelector('b')).toHaveTextContent('z');", "Vazia, sem `<ul>`: o `vazio` recebido, ou `Nada aqui`.", "When empty, no `<ul>`: the `empty` it was given, or `Nothing here`.")],
               [("Quais três props falam do mesmo tipo de item?", "Which three props talk about the same type of item?"), ("`type Props<T> = { itens: readonly T[]; chaveDe: (item: T) => string; desenhar: (item: T) => ReactNode; vazio?: ReactNode }`.", "`type Props<T> = { items: readonly T[]; keyOf: (item: T) => string; draw: (item: T) => ReactNode; empty?: ReactNode }`."), ("`function Lista<T>({ ... }: Props<T>)` e, dentro, `itens.map(item => <li key={chaveDe(item)}>{desenhar(item)}</li>)`.", "`function List<T>({ ... }: Props<T>)` and, inside, `items.map(item => <li key={keyOf(item)}>{draw(item)}</li>)`.")],
               ("Uma lista para a aplicação inteira, e o tipo do item atravessa até a função que você passa. É o mundo 5 dentro do JSX.", "One list for the whole application, and the item's type goes through to the function you pass. It is world 5 inside JSX."), pecas=["Props<T>", "readonly T[]", "(item: T) => ReactNode", "key={chaveDe(item)}".replace("chaveDe", "«chaveDe|keyOf»")], react=True, quem="lumen"),
        escolha(("Um botão só com ícone passou em todas as provas de tipo: `<Botao><Lixeira /></Botao>`. Quem usa leitor de tela ouve só “botão”. Como o **tipo** pode ajudar?", "An icon-only button passed every type check: `<Button><Trash /></Button>`. Screen reader users hear only “button”. How can the **type** help?"), [
            op("Criar `BotaoIcone`, em que `aria-label: string` é obrigatório", "Create `IconButton`, where `aria-label: string` is required", "Isso. Quem esquecer o nome não compila. O tipo carrega uma regra de acessibilidade.", "Yes. Forgetting the name does not compile. The type carries an accessibility rule.", ok=True),
            op("Trocar `children` por `string`, para o ícone deixar de ser aceito", "Change `children` to `string`, so the icon is no longer accepted", "Resolve proibindo ícones, inclusive os que têm texto ao lado.", "It solves it by banning icons, even those with text beside them."),
            op("Nada: acessibilidade só aparece quando a página está rodando", "Nothing: accessibility only shows up when the page is running", "Boa parte sim, por isso testamos por papel e nome. Mas esta regra cabe num tipo.", "Much of it does, which is why we test by role and name. But this rule fits in a type."),
            op("Pôr `title` no componente `Lixeira`, porque o tipo dele é opcional", "Put a `title` on the `Trash` component, because its type is optional", "Continua opcional: o próximo ícone volta a ficar sem nome.", "It is still optional: the next icon will be nameless again.")],
                [("O que não pode faltar num botão sem texto?", "What must a button with no text never lack?"), ("Um nome. Como se torna um campo obrigatório?", "A name. How do you make a field required?"), ("`ComponentProps<'button'> & { 'aria-label': string }`.", "`ComponentProps<'button'> & { 'aria-label': string }`.")],
                ("Regra que cabe no tipo ninguém precisa lembrar na revisão.", "A rule that fits in the type is one nobody has to remember in review."), quem="rosa"),
    ], ("Props que se excluem viram união. E o que é do HTML se herda com `ComponentProps`.", "Props that exclude each other become a union. And what belongs to HTML is inherited with `ComponentProps`."), quem="rosa"),

    licao(("O vidro não se mexe", "Glass does not move"), 11, [
        ideia(("Render puro", "Pure rendering"), [
            ("O React pode chamar o seu componente a qualquer hora, quantas vezes quiser. Cada nova chamada é um **re-render** (renderizar de novo; aqui a gente também diz “desenhar de novo”). Com as mesmas props, o resultado tem de ser o mesmo, e nada fora dele pode mudar. Isso é ser **puro**.",
             "React may call your component at any time, as many times as it likes. Each new call is a **re-render** (here we also say “drawing again”). With the same props the result must be the same, and nothing outside may change. That is being **pure**."),
            ("No modo estrito (`<StrictMode>`), em desenvolvimento, ele chama **duas vezes** de propósito, para o defeito aparecer cedo. Um contador que pula de 2 em 2 é quase sempre isso.",
             "In strict mode (`<StrictMode>`), during development, it calls **twice** on purpose, so the defect shows up early. A counter going up in twos is almost always this.")],
            termo=(("Componente puro", "Pure component"), ("Mesmas props, mesmo resultado, sem mexer em nada de fora.", "Same props, same result, touching nothing outside."))),
        ideia(("As props são de quem mandou", "The props belong to whoever sent them"), [
            ("`pecas.sort(...)` dentro do componente reordena a lista de **quem passou**. A tela vizinha muda sem motivo aparente. Copie antes: `[...pecas].sort(...)`, ou use `toSorted`.",
             "`pieces.sort(...)` inside the component reorders the list of **whoever passed it**. The screen next door changes for no apparent reason. Copy first: `[...pieces].sort(...)`, or use `toSorted`."),
            ("Declare a prop como `readonly Peca[]`, e o compilador nem deixa chamar `sort`, `push` ou `splice` nela.",
             "Declare the prop as `readonly Piece[]`, and the compiler will not even let you call `sort`, `push` or `splice` on it.")],
            quem="lumen", **T("""
function Lista({ nomes }: { nomes: readonly string[] }) {
  nomes.sort(); // erro: não existe em readonly || error: does not exist on readonly
  return <ul>{nomes.map((n) => <li key={n}>{n}</li>)}</ul>;
}
""".replace("nomes", "«nomes|names»"), react=True, erra=[2339])),
    ], [
        classificar(("O que pode acontecer **durante** o render?", "What may happen **during** rendering?"),
                    [("pode", "Pode", "Fine"), ("nao", "Quebra a pureza", "Breaks purity")], [
            ("Filtrar a lista com `pecas.filter(...)`", "Filter the list with `pieces.filter(...)`", "pode", "Cria uma lista nova; a original fica como estava.", "It creates a new list; the original stays as it was."),
            ("Pôr a lista em ordem com `pecas.sort(...)`", "Sort the list with `pieces.sort(...)`", "nao", "Mexe na lista de quem passou.", "It changes the list of whoever passed it."),
            ("Criar uma lista vazia ali dentro e dar `push` nela", "Create an empty list inside and `push` into it", "pode", "Ela nasceu neste render e ninguém mais a viu. Mudança local não vaza.", "It was born in this render and nobody else has seen it. Local change does not leak."),
            ("Mostrar `Math.random()` como código da peça", "Show `Math.random()` as the piece's code", "nao", "Mesmas props, resultado diferente a cada chamada.", "Same props, a different result on every call."),
            ("Escrever em `document.title`", "Write to `document.title`", "nao", "Mexe em algo de fora. No React 19, basta devolver um `<title>`.", "It touches something outside. In React 19, just return a `<title>`."),
            ("Somar os preços num `for` com `let total`", "Add up the prices in a `for` with `let total`", "pode", "`total` é local: nasce e morre no render.", "`total` is local: it is born and dies in the render.")],
                    [("Imagine a função chamada duas vezes seguidas. Algo ficaria diferente?", "Imagine the function called twice in a row. Would anything be different?"), ("Mudar o que nasceu ali dentro não conta.", "Changing what was born inside does not count."), ("Quebram: ordenar a prop, sortear e escrever no documento.", "These break it: sorting the prop, drawing at random and writing to the document.")],
                    ("Puro não é “sem variável”. É sem vazar.", "Pure does not mean “no variables”. It means no leaks.")),
        codigo(("Este painel tem três defeitos: põe em ordem a lista de quem passou, conta com uma variável de fora e mostra um `0` perdido na tela. Conserte sem mudar o que o usuário vê quando há peças: as peças por altura, da menor para a maior, e o total. Sem peças, mostre `Nenhuma peça`.",
                "This pane has three defects: it sorts the list of whoever passed it, counts with a variable from outside and leaves a stray `0` on screen. Fix it without changing what the user sees when there are pieces: the pieces by height, shortest first, and the total. With no pieces, show `No pieces`."), """
type Peca = { codigo: string; altura: number };
let contador = 0;

export function Painel({ pecas }: { pecas: Peca[] }) {
  pecas.sort((a, b) => a.altura - b.altura);
  return (
    <section>
      {pecas.length && (
        <ul>
          {pecas.map((p) => {
            contador++;
            return <li key={p.codigo}>{p.codigo}</li>;
          })}
        </ul>
      )}
      <p>«Total|Total»: {contador}</p>
    </section>
  );
}

export const Mostra = () => <Painel pecas={[{ codigo: 'V-2', altura: 80 }, { codigo: 'V-1', altura: 25 }]} />;
""", """
type Peca = { codigo: string; altura: number };

export function Painel({ pecas }: { pecas: readonly Peca[] }) {
  const ordenadas = [...pecas].sort((a, b) => a.altura - b.altura);
  if (ordenadas.length === 0) return <p>«Nenhuma peça|No pieces»</p>;
  return (
    <section>
      <ul>
        {ordenadas.map((p) => <li key={p.codigo}>{p.codigo}</li>)}
      </ul>
      <p>«Total|Total»: {ordenadas.length}</p>
    </section>
  );
}

export const Mostra = () => <Painel pecas={[{ codigo: 'V-2', altura: 80 }, { codigo: 'V-1', altura: 25 }]} />;
""", [("tipo", "const _l: readonly Peca[] = [];\nconst _a = <Painel pecas={_l} />;", "Prometa no tipo que não vai mexer: `pecas: readonly Peca[]`.", "Promise in the type that you will not touch it: `pieces: readonly Piece[]`."),
      ("teste", "const l = [{ codigo: 'b', altura: 9 }, { codigo: 'a', altura: 1 }]; render(<Painel pecas={l} />); expect(screen.getAllByRole('listitem').map(x => x.textContent)).toEqual(['a', 'b']); expect(l.map(x => x.codigo)).toEqual(['b', 'a']);", "Mostre da menor para a maior, e deixe a lista de quem passou como estava.", "Show shortest first, and leave the caller's list as it was."),
      ("teste", "const l = [{ codigo: 'b', altura: 9 }, { codigo: 'a', altura: 1 }]; const { rerender, container } = render(<Painel pecas={l} />); rerender(<Painel pecas={l} />); expect(container).toHaveTextContent('Total: 2');", "Depois de desenhar duas vezes, o total precisa continuar 2. Ele se calcula da própria lista.", "After drawing twice, the total must still be 2. It can be computed from the list itself."),
      ("teste", "const { container } = render(<Painel pecas={[]} />); expect(container).toHaveTextContent('«Nenhuma peça|No pieces»'); expect(container).not.toHaveTextContent('0');", "Lista vazia mostra só `Nenhuma peça`. `lista.length && ...` escreve o 0 na tela.", "An empty list shows only `No pieces`. `list.length && ...` writes the 0 on screen.")],
               [("O que acontece se o React chamar esta função duas vezes?", "What happens if React calls this function twice?"), ("Copie antes de ordenar, e conte com `length`.", "Copy before sorting, and count with `length`."), ("`if (pecas.length === 0) return <p>Nenhuma peça</p>;` resolve o `0`, porque `0 && x` vale 0, e o React mostra números.", "`if (pieces.length === 0) return <p>No pieces</p>;` settles the `0`, because `0 && x` is 0, and React shows numbers.")],
               ("Os três defeitos passam no compilador e aparecem em produção. O `readonly` impede o primeiro de voltar.", "All three defects pass the compiler and show up in production. The `readonly` keeps the first from coming back."), pecas=["readonly Peca[]", "[...pecas].sort(", ".length === 0", "key={p.codigo}"], react=True),
        escolha(("Em desenvolvimento, o console mostra cada mensagem do componente duas vezes. Em produção, uma só. O colega quer remover o `<StrictMode>`. O que você responde?", "In development, the console shows each of the component's messages twice. In production, just once. A colleague wants to remove `<StrictMode>`. What do you reply?"), [
            op("“A chamada dupla é o teste: se algo muda, o defeito é nosso”", "“The double call is the test: if something changes, the defect is ours”", "Isso. Tirar o modo estrito só apaga o alarme.", "Yes. Removing strict mode only turns off the alarm.", ok=True),
            op("“Pode remover: ele deixa a aplicação duas vezes mais lenta para todos”", "“Go ahead: it makes the app twice as slow for everyone”", "A chamada dupla só existe em desenvolvimento.", "The double call only happens in development."),
            op("“Envolva o `console.log` num `if`, para o modo estrito não repetir”", "“Wrap the `console.log` in an `if`, so strict mode does not repeat it”", "Esconde o sintoma. A função continua sendo chamada duas vezes.", "It hides the symptom. The function is still called twice."),
            op("“É um defeito conhecido do React 19, que some na próxima versão”", "“It is a known React 19 bug, gone in the next version”", "É de propósito, e existe desde antes do 19.", "It is on purpose, and predates 19.")],
                [("Por que alguém chamaria a função duas vezes de propósito?", "Why would anyone call the function twice on purpose?"), ("Para uma função pura, a segunda chamada muda alguma coisa?", "For a pure function, does the second call change anything?"), ("Não muda. Se mudou, achamos um vazamento.", "It does not. If it did, we found a leak.")],
                ("O modo estrito também repete os efeitos, e isso vai ajudar no mundo 9.", "Strict mode also repeats effects, which will help in world 9."), quem="rosa"),
    ], ("Mesmas props, mesma tela, e nada de fora se mexe. Copie antes de ordenar.", "Same props, same screen, and nothing outside moves. Copy before sorting."), quem="lumen"),
]

_painel = """
export type Peca =
  | { estado: 'disponivel'; codigo: string; prateleira: number }
  | { estado: 'quebrada'; codigo: string; trincas: number };
"""
DESAFIO = licao(("A janela de painéis", "The window of panes"), 20, [], [
    codigo(("A vitrine começa por um painel. `PainelPeca` recebe uma `peca` (a união do mundo 4) e, se quiserem, `acoes` prontas. O código vai num `<h3>`; disponível mostra `Prateleira 3`; quebrada mostra `2 trincas` (ou `1 trinca`) dentro de `<strong>`. Use `<article>` e cubra os estados com `never`.",
            "The showcase starts with one pane. `PiecePane` takes a `piece` (world 4's union) and, optionally, ready-made `actions`. The code goes in an `<h3>`; available shows `Shelf 3`; broken shows `2 cracks` (or `1 crack`) inside `<strong>`. Use `<article>` and cover the states with `never`."), """
import type { ReactNode } from 'react';
""" + _painel + """
export function «PainelPeca|PiecePane»(props: {}) {
  return null;
}

export const Mostra = () => <«PainelPeca|PiecePane» />;
""", """
import type { ReactNode } from 'react';
""" + _painel + """
function Situacao({ peca }: { peca: Peca }) {
  switch (peca.estado) {
    case 'disponivel':
      return <p>«Prateleira|Shelf» {peca.prateleira}</p>;
    case 'quebrada':
      return <p><strong>{peca.trincas} {peca.trincas === 1 ? '«trinca|crack»' : '«trincas|cracks»'}</strong></p>;
  }
  const faltou: never = peca;
  throw new Error(`«caso não tratado|unhandled case»: ${JSON.stringify(faltou)}`);
}

export function «PainelPeca|PiecePane»({ peca, acoes }: { peca: Peca; acoes?: ReactNode }) {
  return (
    <article>
      <h3>{peca.codigo}</h3>
      <Situacao peca={peca} />
      {acoes}
    </article>
  );
}

export const Mostra = () => (
  <«PainelPeca|PiecePane» peca={{ estado: 'quebrada', codigo: 'V-7', trincas: 2 }} acoes={<button type="button">«Consertar|Repair»</button>} />
);
""".replace("Situacao", "«Situacao|Condition»").replace("faltou", "«faltou|missing»"), [
        ("tipo", "type _P = Parameters<typeof «PainelPeca|PiecePane»>[0];\ntype _a = Vale<Igual<_P['peca'], Peca>>;\nconst _p: _P = { peca: { estado: 'disponivel', codigo: 'a', prateleira: 1 }, acoes: <b>x</b> };", "As props são `peca: Peca` e `acoes?: ReactNode`.", "The props are `piece: Piece` and `actions?: ReactNode`."),
        ("teste", "render(<«PainelPeca|PiecePane» peca={{ estado: 'disponivel', codigo: 'V-1', prateleira: 0 }} />); const a = screen.getByRole('article'); expect(within(a).getByRole('heading', { name: 'V-1', level: 3 })).toBeInTheDocument(); expect(a).toHaveTextContent('«Prateleira|Shelf» 0');", "Disponível: `<article>` com o código num `<h3>` e `Prateleira 0`.", "Available: an `<article>` with the code in an `<h3>` and `Shelf 0`."),
        ("teste", "const { container } = render(<«PainelPeca|PiecePane» peca={{ estado: 'quebrada', codigo: 'V-1', trincas: 3 }} />); expect(container.querySelector('strong')?.textContent).toBe('3 «trincas|cracks»');", "Quebrada: `<strong>3 trincas</strong>`.", "Broken: `<strong>3 cracks</strong>`."),
        ("teste", "const { container } = render(<«PainelPeca|PiecePane» peca={{ estado: 'quebrada', codigo: 'V-1', trincas: 1 }} />); expect(container.querySelector('strong')?.textContent).toBe('1 «trinca|crack»');", "Com uma trinca só: `1 trinca`.", "With a single crack: `1 crack`."),
        ("teste", "render(<«PainelPeca|PiecePane» peca={{ estado: 'disponivel', codigo: 'V-1', prateleira: 1 }} acoes={<button>ok</button>} />); expect(within(screen.getByRole('article')).getByRole('button', { name: 'ok' })).toBeInTheDocument();", "O que vier em `acoes` precisa aparecer dentro do painel.", "Whatever comes in `actions` must appear inside the pane."),
        ("texto", r"(?::|\bsatisfies)\s*never\b", "Cubra os estados com o alarme de `never`, para o próximo estado não passar em branco.", "Cover the states with the `never` alarm, so the next state does not slip by.")],
           [("Um componente menor pode cuidar só da parte que muda com o estado.", "A smaller component can handle just the part that changes with the state."), ("Nele, um `switch (peca.estado)` em que cada `case` devolve JSX.", "In it, a `switch (piece.status)` where each `case` returns JSX."), ("Depois do `switch`: `const faltou: never = peca;` e `throw new Error(...)`. No painel, `{acoes}`.", "After the `switch`: `const missing: never = piece;` and `throw new Error(...)`. In the pane, `{actions}`.")],
           ("O modelo do mundo 4 virou tela, e cada estado mostra só o que tem.", "World 4's model became a screen, and each state shows only what it has."), react=True, quem="lumen"),
    codigo(("Agora a janela, em três arquivos. `Moldura` recebe `titulo` e `children`, e é uma região com nome: `<section aria-labelledby={id}>`, com o `id` vindo de `useId()`, que dá um texto único para **cada uso** do componente na página. `Janela` recebe `titulo` e uma lista **só de leitura** de peças, monta um painel para cada e diz quantas estão disponíveis: `2 de 3 disponíveis`.",
            "Now the window, in three files. `Frame` takes `title` and `children`, and is a named region: `<section aria-labelledby={id}>`, with the `id` coming from `useId()`, which gives a unique text to **each use** of the component on the page. `Window` takes `title` and a **read-only** list of pieces, builds a pane for each and says how many are available: `2 of 3 available`."), {
        "/Janela.tsx": """
import { Moldura } from './Moldura';
import { PainelPeca, type Peca } from './PainelPeca';

export function Janela(props: {}) {
  return null;
}

export const Mostra = () => <Janela />;
""".replace("PainelPeca", "«PainelPeca|PiecePane»"),
        "/Moldura.tsx": """
import { useId, type ReactNode } from 'react';

export function Moldura(props: {}) {
  return null;
}
""",
        "/PainelPeca.tsx": _painel + """
export function «PainelPeca|PiecePane»({ peca }: { peca: Peca }) {
  return (
    <article>
      <h3>{peca.codigo}</h3>
      <p>{peca.estado === 'disponivel' ? `«Prateleira|Shelf» ${peca.prateleira}` : `«Trincas|Cracks»: ${peca.trincas}`}</p>
    </article>
  );
}
"""}, {
        "/Janela.tsx": """
import { Moldura } from './Moldura';
import { PainelPeca, type Peca } from './PainelPeca';

export function Janela({ titulo, pecas }: { titulo: string; pecas: readonly Peca[] }) {
  const livres = pecas.filter((p) => p.estado === 'disponivel').length;
  return (
    <Moldura titulo={titulo}>
      <p>{livres} «de|of» {pecas.length} «disponíveis|available»</p>
      {pecas.map((p) => <PainelPeca key={p.codigo} peca={p} />)}
    </Moldura>
  );
}

export const Mostra = () => (
  <Janela
    titulo="«Rosácea|Rose window»"
    pecas={[
      { estado: 'disponivel', codigo: 'V-1', prateleira: 0 },
      { estado: 'quebrada', codigo: 'V-2', trincas: 2 },
    ]}
  />
);
""".replace("PainelPeca", "«PainelPeca|PiecePane»").replace("livres", "«livres|free»"),
        "/Moldura.tsx": """
import { useId, type ReactNode } from 'react';

export function Moldura({ titulo, children }: { titulo: string; children: ReactNode }) {
  const id = useId();
  return (
    <section aria-labelledby={id}>
      <h2 id={id}>{titulo}</h2>
      {children}
    </section>
  );
}
"""}, [
        ("teste", "render(<Moldura titulo='A'><i>x</i></Moldura>); expect(screen.getByRole('region', { name: 'A' })).toHaveTextContent('x');", "`Moldura` precisa ser uma região com nome: `<section aria-labelledby={id}>` e `<h2 id={id}>`.", "`Frame` must be a named region: `<section aria-labelledby={id}>` and `<h2 id={id}>`."),
        ("teste", "render(<><Moldura titulo='A'>x</Moldura><Moldura titulo='B'>y</Moldura></>); expect(screen.getByRole('region', { name: 'B' })).toHaveTextContent('y');", "Duas molduras na mesma página não podem dividir o mesmo `id`. Use `useId()`.", "Two frames on the same page cannot share an `id`. Use `useId()`."),
        ("teste", "const l = [{ estado: 'disponivel', codigo: 'a', prateleira: 0 }, { estado: 'quebrada', codigo: 'b', trincas: 1 }, { estado: 'disponivel', codigo: 'c', prateleira: 2 }] as const; render(<Janela titulo='R' pecas={l} />); const r = screen.getByRole('region', { name: 'R' }); expect(within(r).getAllByRole('article')).toHaveLength(3); expect(r).toHaveTextContent('2 «de|of» 3 «disponíveis|available»');", "Com três peças, uma quebrada: três painéis dentro da moldura e `2 de 3 disponíveis`.", "With three pieces, one broken: three panes inside the frame and `2 of 3 available`."),
        ("teste", "const { container } = render(<Janela titulo='R' pecas={[]} />); expect(container).toHaveTextContent('0 «de|of» 0 «disponíveis|available»');", "Sem peças a janela ainda aparece: `0 de 0 disponíveis`.", "With no pieces the window still appears: `0 of 0 available`."),
        ("teste", "const { container } = render(<Mostra />); expect(await _axe(container)).toEqual([]);", "A verificação de acessibilidade achou um problema em `Mostra`.", "The accessibility check found a problem in `Demo`.")],
           [("Comece pela `Moldura`, que não depende de ninguém.", "Start with `Frame`, which depends on nothing."), ("`const id = useId();`, depois `aria-labelledby={id}` na seção e `id={id}` no `<h2>`.", "`const id = useId();`, then `aria-labelledby={id}` on the section and `id={id}` on the `<h2>`."), ("Na `Janela`: `pecas.filter(p => p.estado === 'disponivel').length` e `pecas.map(p => <PainelPeca key={p.codigo} peca={p} />)`.", "In `Window`: `pieces.filter(p => p.status === 'available').length` and `pieces.map(p => <PiecePane key={p.code} piece={p} />)`.")],
           ("Três painéis que não se conhecem por dentro, e uma janela que qualquer página pode usar.", "Three panes that know nothing of each other's insides, and a window any page can use."), react=True, editaveis=["/Janela.tsx", "/Moldura.tsx"], principal="/Janela.tsx", importa="import { Janela, Mostra } from './Janela'; import { Moldura } from './Moldura'; import { render, screen, within } from '@testing-library/react';", quem="rosa"),
    escolha(("Na revisão: `<Janela titulo=\"Rosácea\" pecas={pecas} compacta semTitulo mostrarTrincas={false} />`. Qual pedido melhora mais o componente?", "In review: `<Window title=\"Rose\" pieces={pieces} compact noTitle showCracks={false} />`. Which request improves the component most?"), [
        op("Deixar quem usa passar como cada peça é desenhada, com uma função tipada", "Let the caller say how each piece is drawn, with a typed function", "Isso: `renderPeca?: (peca: Peca) => ReactNode`. Os três booleanos viram um ponto de encaixe só.", "Yes: `renderPiece?: (piece: Piece) => ReactNode`. The three booleans become a single joint.", ok=True),
        op("Agrupar os três booleanos num objeto `opcoes` para a linha ficar curta", "Group the three booleans in an `options` object to shorten the line", "A linha encolhe, e as oito combinações continuam lá.", "The line shrinks, and the eight combinations are still there."),
        op("Copiar o componente e criar `JanelaCompacta`, sem as três props", "Copy the component and create `CompactWindow`, without the three props", "Agora há dois lugares para consertar o mesmo defeito.", "Now there are two places to fix the same defect."),
        op("Trocar os booleanos por texto, como `modo=\"compacta-sem-titulo\"`", "Swap the booleans for text, like `mode=\"compact-no-title\"`", "Se fosse uma união de poucos modos reais, sim. Texto solto não ajuda.", "If it were a union of a few real modes, yes. Loose text does not help.")],
            [("Quantas combinações os três booleanos permitem? Quantas alguém pediu?", "How many combinations do three booleans allow? How many did anyone ask for?"), ("Compor em vez de configurar: o que quem usa quer trocar?", "Compose instead of configuring: what does the caller want to swap?"), ("O desenho de cada peça. Receba esse pedaço de fora.", "The drawing of each piece. Take that part from outside.")],
            ("Uma função que devolve `ReactNode` é a versão com dados do `children`.", "A function returning `ReactNode` is the version of `children` that comes with data."), quem="rosa"),
], ("Painéis pequenos, props que contam a verdade e uma moldura que não pergunta o que vai dentro.", "Small panes, props that tell the truth and a frame that does not ask what goes inside."), quem="lumen")
