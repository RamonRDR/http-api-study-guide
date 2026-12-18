# Sprint 03 · Mensagens e métodos HTTP

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: as nove lições do M01 (27 documentos Markdown) e a Inventory Practice API 0.2.0. A API acrescenta `POST /products` (201 com `Location`), `PUT`, `PATCH` (JSON Merge Patch ou JSON) e `DELETE` em `/products/{id}`, `OPTIONS` com `Allow` em todos os recursos e os parâmetros de query `category` e `q`; ela valida documentos de produto (422) e rejeita SKUs duplicados (409), media types não suportados (415), JSON inválido inclusive com chaves duplicadas (400) e corpo mal delimitado (400, 411, 413 com a conexão fechada). O estado fica na memória e é reiniciado a cada início; o dataset não muda. As lições do M00 são atualizadas para a nova versão. IDs estáveis, pré-requisitos, o inventário Standard e as 76 entradas planejadas restantes não mudam. Este pull request está empilhado sobre a Sprint 02.

## Escopo da evidência

Os casos de contrato 0.2.0 (25 casos, executados em ordem em um servidor novo) cobrem todos os status que a API devolve, com `urllib` e curl. O smoke do M01 executa em ordem os comandos curl publicados em cada lição, em um servidor recém-iniciado, como as lições orientam, com `urllib` e curl. Os comandos são interpretados por um subconjunto revisado de opções do curl (`-i`, `-v`, `-s`, `-I`, `-G`, `-X`, `-H`, `-d`, `--data-binary` com arquivo documentado, `--data-urlencode`); qualquer outra coisa falha. Os testes exigem que toda requisição curl nos blocos de código do M01, nos três idiomas, seja uma dessas requisições, inclusive a variante de arquivo do Windows, e que todo corpo JSON e todo `Content-Length` mostrados correspondam. O Markdown das lições nunca é executado. As aspas do Windows PowerShell são documentadas, não executadas; outros shells e clientes continuam não verificados.

## Critérios de aceite

- [ ] AC-03.01 · Estado da Sprint 02 registrado e governança inalterada
- [ ] AC-03.02 · Especificação trilíngue e escopo da evidência
- [ ] AC-03.03 · Métodos de escrita, parâmetros de query e casos de contrato da Practice API 0.2.0
- [ ] AC-03.04 · Exatamente nove lições do M01, 27 arquivos localizados
- [ ] AC-03.05 · Estrutura controlada de lição e navegação validadas
- [ ] AC-03.06 · 93 IDs, caminhos e dependências preservados; 76 entradas planejadas
- [ ] AC-03.07 · Comandos e resultados publicados correspondem às verificações fixas por lição
- [ ] AC-03.08 · Prática somente em loopback, com dados fictícios e sem credenciais
- [ ] AC-03.09 · Testes de regressão de validação, delimitação de corpo e limites do parser
- [ ] AC-03.10 · Três runners aprovados com logs reais
- [ ] AC-03.11 · Codex Review no HEAD exato e auditoria independente
- [ ] AC-03.12 · Squash autorizado e encerramento pós-merge
