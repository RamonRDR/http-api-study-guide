# Sprint 09 · Clientes e contratos de API

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: as oito lições do M07 (24 documentos Markdown) e a Inventory Practice API 0.8.0. A API serve seu documento OpenAPI 3.1 em `/openapi.json` (o arquivo `practice-api/openapi.json`, que descreve `/health`, `/products` e `/products/{id}`), e `practice-api/contract_check.py` é um verificador de contrato da biblioteca padrão: ele envia nove requisições fixas somente leitura a um servidor local e confere cada status, media type e corpo JSON contra um documento OpenAPI, informando PASS, FAIL ou SKIP. Todos os recursos anteriores continuam iguais, então as lições do M00 ao M06 só mudam a versão. Produtos, dataset, IDs estáveis, pré-requisitos, o inventário Standard e as 28 entradas planejadas restantes não mudam.

## Escopo da evidência

Os casos de contrato 0.8.0 (153 casos, executados em ordem em um servidor novo) acrescentam `/openapi.json` com `GET`, `HEAD`, `OPTIONS`, 405 e 406, com `urllib` e curl. O smoke do M07 executa em ordem os comandos curl publicados em cada lição, em um servidor recém-iniciado, com `urllib` e curl; `-S`, `--fail`, `--json`, `-o` e `-w` são as opções acrescentadas ao subconjunto revisado (com `--fail`, um status de erro precisa terminar com o código de saída 22 do curl e sem corpo). O smoke também executa, cada um em um servidor novo, o cliente `urllib` completo que a lição de Python mostra e o verificador de contrato com o documento real, com o contrato de configurações que a lição de escrita mostra e com uma cópia divergente, e exige que os códigos de saída e a saída sejam iguais ao texto que as lições mostram. Os testes exigem que toda requisição curl nos blocos de código do M07, nos três idiomas, seja uma dessas requisições, que todo corpo JSON e `Content-Length` mostrados correspondam, que os blocos Python e JSON e a saída do verificador mostrados sejam os executados, que as URLs do PowerShell sejam caminhos verificados, que o documento mantenha as versões, o schema de produto e os métodos do servidor e que todo status que os casos de contrato produzem em seus caminhos esteja documentado. Testes unitários cobrem o subconjunto de schema do verificador, as referências, a busca de operação e de resposta, a base somente loopback, a detecção de divergência, contratos ilegíveis e servidores inacessíveis. O Markdown das lições nunca é executado. Comandos PowerShell, o DevTools do navegador, GraphQL, gRPC, WebSockets, servidores de mock e ferramentas de contrato guiado pelo consumidor são explicados, não executados; outros shells e clientes continuam não verificados.

## Critérios de aceite

- [ ] AC-09.01 · Estado da Sprint 08 registrado e governança inalterada
- [ ] AC-09.02 · Especificação trilíngue e escopo da evidência
- [ ] AC-09.03 · Documento OpenAPI, verificador de contrato e casos de contrato da Practice API 0.8.0
- [ ] AC-09.04 · Exatamente oito lições do M07, 24 arquivos localizados
- [ ] AC-09.05 · Estrutura controlada de lição e navegação validadas
- [ ] AC-09.06 · 93 IDs, caminhos e dependências preservados; 28 entradas planejadas
- [ ] AC-09.07 · Comandos, código de cliente, contratos e saída do verificador publicados correspondem a verificações fixas e executadas
- [ ] AC-09.08 · Prática somente em loopback, com dados fictícios; o verificador recusa servidores não locais
- [ ] AC-09.09 · Testes de regressão do subconjunto de schema, divergência do documento, busca de respostas e erros do verificador
- [ ] AC-09.10 · Três runners aprovados com logs reais
- [ ] AC-09.11 · Codex Review no HEAD exato e auditoria independente
- [ ] AC-09.12 · Squash autorizado e encerramento pós-merge
