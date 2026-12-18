# Sprint 07 · Autenticação, autorização e segurança

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: as nove lições do M05 (27 documentos Markdown) e a Inventory Practice API 0.6.0. A API acrescenta recursos de prática de segurança em `/lab`: `/lab/whoami` (Basic, chave de API ou bearer token), `/lab/admin` (401 versus 403 e escopos), `/lab/jwt` (verificação de JWTs HS256 fixos de prática), `/lab/cors` (uma origem permitida e preflight) e `/lab/limited` (três requisições e depois 429 com `Retry-After`). Toda credencial é um exemplo fictício publicado que só funciona no servidor local. Os produtos e todos os recursos anteriores continuam abertos, então as lições do M00 ao M04 só mudam a versão. Produtos, dataset, IDs estáveis, pré-requisitos, o inventário Standard e as 44 entradas planejadas restantes não mudam.

## Escopo da evidência

Os casos de contrato 0.6.0 (101 casos, executados em ordem em um servidor novo) cobrem todo status e desafio novos, os quatro JWTs de prática, as respostas CORS para a origem permitida, outras origens e preflights, e o limite de requisições, com `urllib` e curl. O smoke do M05 executa em ordem os comandos curl publicados em cada lição, em um servidor recém-iniciado, com `urllib` e curl; `-u usuario:senha` é a única opção acrescentada ao subconjunto revisado, traduzida para o mesmo cabeçalho Basic que o curl envia. Os testes exigem que toda requisição curl nos blocos de código do M05, nos três idiomas, seja uma dessas requisições, que todo corpo JSON, `Content-Length` e cabeçalho de segurança mostrados correspondam, que os JWTs mostrados sejam os que o servidor assina e que toda credencial mostrada seja um exemplo publicado ou um exemplo inválido de propósito. Testes unitários cobrem a leitura do Basic, credenciais repetidas, as verificações de claims e tokens malformados, CORS com outras origens e preflights recusados, e a janela do limite com um relógio controlado. O Markdown das lições nunca é executado. HTTPS, OAuth 2.0 e OpenID Connect são explicados, não executados: nenhum provedor, certificado ou API de terceiros real é chamado, e outros shells e clientes continuam não verificados.

## Critérios de aceite

- [ ] AC-07.01 · Estado da Sprint 06 registrado e governança inalterada
- [ ] AC-07.02 · Especificação trilíngue e escopo da evidência
- [ ] AC-07.03 · Recursos de segurança e casos de contrato da Practice API 0.6.0
- [ ] AC-07.04 · Exatamente nove lições do M05, 27 arquivos localizados
- [ ] AC-07.05 · Estrutura controlada de lição e navegação validadas
- [ ] AC-07.06 · 93 IDs, caminhos e dependências preservados; 44 entradas planejadas
- [ ] AC-07.07 · Comandos, resultados, JWTs e cabeçalhos de segurança publicados correspondem às verificações fixas por lição
- [ ] AC-07.08 · Prática somente em loopback, com credenciais fictícias publicadas e sem segredos reais
- [ ] AC-07.09 · Testes de regressão de leitura de credenciais, regras de JWT, CORS e limite de requisições
- [ ] AC-07.10 · Três runners aprovados com logs reais
- [ ] AC-07.11 · Codex Review no HEAD exato e auditoria independente
- [ ] AC-07.12 · Squash autorizado e encerramento pós-merge
