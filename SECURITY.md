# Segurança

Encontrou uma falha? Não abra uma issue pública. Use **Security → Report a vulnerability** neste repositório no GitHub (aviso privado).

## O que o jogo faz para se proteger

- **Conta a partir da segunda missão.** A primeira missão é livre; o progresso fica no navegador (localStorage). Quem entra (Google ou GitHub, pela conta Code Fauna no Supabase) guarda só o progresso deste jogo, numa tabela em que cada pessoa só lê e grava a própria linha (regras em `supabase/esquema.sql`). A chave no código é a pública (publishable); nunca a service_role.
- **Métricas anônimas e opcionais**, sem nome, conta ou o que a pessoa digita; nada sai com "Não rastrear" ligado nem em localhost.
- **Content Security Policy** em todas as páginas: nenhum script inline. As únicas conexões externas são a do Supabase (conta) e a do contador de visitas. O compilador, o React e as bibliotecas de teste são servidos por este mesmo repositório.
- **O código do aluno roda isolado**: num worker sem rede ou, quando há tela, num iframe com `sandbox` e sem `allow-same-origin`, sem acesso à página, à conta nem ao armazenamento. A política de conteúdo do quadro bloqueia a rede, e um limite de tempo encerra laços infinitos. Nada do que a pessoa escreve sai do navegador.
- **Fontes locais**, sem chamadas a serviços de terceiros.
- **CI só de leitura** (`permissions: contents: read`), com a action de checkout fixada por hash e sem credenciais persistidas.
- **Branch main protegida** por ruleset (`docs/github/ruleset-armadillo-ts.json`): PR obrigatório, check `conteudo` verde, sem force push e sem exclusão.
