# Sprint 08 · Cache, desempenho e confiabilidade

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: as oito lições do M06 (24 documentos Markdown) e a Inventory Practice API 0.7.0. A API acrescenta recursos de prática de cache e confiabilidade em `/lab`: `/lab/cache/catalog` e `/lab/cache/profile` (Cache-Control, ETag, Last-Modified e revalidação com 304), `/lab/settings` (proteção contra atualização perdida com If-Match, 412 e 428), `/lab/report` (negociação de gzip com Vary), `/lab/slow` (um atraso limitado para timeouts), `/lab/flaky` (duas respostas 503 com Retry-After e depois sucesso), `/lab/webhooks` (entregas assinadas com HMAC e ids duplicados) e `/lab/trace` (request IDs e entradas de log mascaradas). O segredo de webhook é um valor de prática publicado. Todos os recursos anteriores continuam iguais, então as lições do M00 ao M05 só mudam a versão. Produtos, dataset, IDs estáveis, pré-requisitos, o inventário Standard e as 36 entradas planejadas restantes não mudam.

## Escopo da evidência

Os casos de contrato 0.7.0 (148 casos, executados em ordem em um servidor novo) cobrem todo status, validador e condição novos, a comparação fraca e forte de ETags, a negociação de gzip, um timeout real do cliente, a sequência de retry, assinaturas e duplicatas de webhook, e a geração e o mascaramento de request IDs, com `urllib` e curl. O smoke do M06 executa em ordem os comandos curl publicados em cada lição, em um servidor recém-iniciado, com `urllib` e curl; `--compressed` e `--max-time` são as opções acrescentadas ao subconjunto revisado (uma requisição que estoura o timeout precisa terminar com o código de saída 28 do curl ou um timeout do `urllib`). Os testes exigem que toda requisição curl nos blocos de código do M06, nos três idiomas, seja uma dessas requisições, que todo corpo JSON, `Content-Length`, linha de status e cabeçalho de cache ou rastreamento mostrados correspondam, que as transcrições de 304 não mostrem cabeçalhos de corpo, que a assinatura de webhook mostrada seja a que o servidor calcula e que toda credencial mostrada seja um exemplo publicado. Testes unitários cobrem a leitura de entity tags, validadores de data, pesos de `Accept-Encoding`, o enquadramento em chunks do gzip, a validação do atraso, o tratamento silencioso de clientes que estouram o timeout, escritores concorrentes com um mesmo ETag, webhooks rejeitados e o mascaramento de logs. O Markdown das lições nunca é executado. CDNs, proxies, provedores reais de webhook e sistemas de tracing são explicados, não executados; a verificação da idade do horário é explicada mas não aplicada, para os exemplos fixos continuarem funcionando; outros shells e clientes continuam não verificados.

## Critérios de aceite

- [ ] AC-08.01 · Estado da Sprint 07 registrado e governança inalterada
- [ ] AC-08.02 · Especificação trilíngue e escopo da evidência
- [ ] AC-08.03 · Recursos de cache e confiabilidade e casos de contrato da Practice API 0.7.0
- [ ] AC-08.04 · Exatamente oito lições do M06, 24 arquivos localizados
- [ ] AC-08.05 · Estrutura controlada de lição e navegação validadas
- [ ] AC-08.06 · 93 IDs, caminhos e dependências preservados; 36 entradas planejadas
- [ ] AC-08.07 · Comandos, resultados, validadores e cabeçalhos de rastreamento publicados correspondem às verificações fixas por lição
- [ ] AC-08.08 · Prática somente em loopback, com dados fictícios e um segredo de webhook de prática publicado
- [ ] AC-08.09 · Testes de regressão de validadores, compressão, timeouts, concorrência, webhooks e mascaramento
- [ ] AC-08.10 · Três runners aprovados com logs reais
- [ ] AC-08.11 · Codex Review no HEAD exato e auditoria independente
- [ ] AC-08.12 · Squash autorizado e encerramento pós-merge
