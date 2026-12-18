# Sprint 06 · REST e design de APIs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: as nove lições do M04 (27 documentos Markdown) e a Inventory Practice API 0.5.0. A API acrescenta ordenação e filtros inclusivos por faixa de preço em `/products`, paginação por offset e por cursor com um link `next` e um cabeçalho `Link`, e um `Idempotency-Key` opcional no `POST /products` que devolve de novo o resultado de uma criação bem-sucedida em vez de criar outra vez. As lições do M00 ao M03 são atualizadas para a nova versão. Produtos, dataset, IDs estáveis, pré-requisitos, o inventário Standard e as 53 entradas planejadas restantes não mudam. Este pull request está empilhado sobre a Sprint 05.

## Escopo da evidência

Os casos de contrato 0.5.0 (76 casos, executados em ordem em um servidor novo) cobrem ordenação, filtros, os dois estilos de paginação, parâmetros e cursores inválidos e criação, replay e divergência idempotentes, com `urllib` e curl. O smoke do M04 executa em ordem os comandos curl publicados em cada lição, em um servidor recém-iniciado, com `urllib` e curl, inclusive o cursor impresso nas lições. Os testes exigem que toda requisição curl nos blocos de código do M04, nos três idiomas, seja uma dessas requisições, e que todo corpo JSON, `Content-Length` e cabeçalho `Link`, `Location` e `Idempotent-Replayed` mostrados correspondam. Testes unitários percorrem página a página todas as ordenações nos dois estilos e conferem que um cursor continua certo depois de uma exclusão, enquanto um offset pode pular um item. O Markdown das lições nunca é executado. As orientações de design sobre versionamento, nomes e erros são explicativas e não são conferidas contra outras APIs; as chaves de idempotência ficam só na memória do servidor, e outros shells e clientes continuam não verificados.

## Critérios de aceite

- [ ] AC-06.01 · Estado da Sprint 05 registrado e governança inalterada
- [ ] AC-06.02 · Especificação trilíngue e escopo da evidência
- [ ] AC-06.03 · Ordenação, filtros, paginação, chaves de idempotência e casos de contrato da Practice API 0.5.0
- [ ] AC-06.04 · Exatamente nove lições do M04, 27 arquivos localizados
- [ ] AC-06.05 · Estrutura controlada de lição e navegação validadas
- [ ] AC-06.06 · 93 IDs, caminhos e dependências preservados; 53 entradas planejadas
- [ ] AC-06.07 · Comandos, resultados, cursores e cabeçalhos publicados correspondem às verificações fixas por lição
- [ ] AC-06.08 · Prática somente em loopback, com dados fictícios e sem credenciais
- [ ] AC-06.09 · Testes de regressão de percurso, estabilidade do cursor, validação de parâmetros e replay
- [ ] AC-06.10 · Três runners aprovados com logs reais
- [ ] AC-06.11 · Codex Review no HEAD exato e auditoria independente
- [ ] AC-06.12 · Squash autorizado e encerramento pós-merge
