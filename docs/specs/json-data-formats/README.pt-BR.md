# Sprint 05 · JSON e formatos de dados

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: as sete lições do M03 (21 documentos Markdown) e a Inventory Practice API 0.4.0. A API acrescenta negociação por `Accept` nas leituras de produtos e de health (406), uma regra UTF-8 para o charset das requisições (415), o JSON Schema de produto em `/schemas/product` servido como `application/schema+json` e o recurso de prática `/lab/echo`, que informa como um corpo JSON, URL-encoded ou multipart foi interpretado e não muda estado. As lições do M00, M01 e M02 são atualizadas para a nova versão. Produtos, dataset, IDs estáveis, pré-requisitos, o inventário Standard e as 62 entradas planejadas restantes não mudam. Este pull request está empilhado sobre a Sprint 04.

## Escopo da evidência

Os casos de contrato 0.4.0 (60 casos, executados em ordem em um servidor novo) cobrem todos os status que a API devolve, a negociação, o schema, a regra de charset e todos os tipos de corpo do eco, com `urllib` e curl; no multipart, o curl monta o corpo sozinho com `--form`, e o `urllib` envia um corpo com boundary fixa. O smoke do M03 executa em ordem os comandos curl publicados em cada lição, em um servidor recém-iniciado, com `urllib` e curl; `-F` com arquivos documentados e `type` explícito é a única opção acrescentada ao subconjunto revisado, e arquivos documentados podem estar em outra codificação. O `--data-urlencode` é traduzido pelo parser, não executado pelo próprio curl, e o eco não informa length para formulários porque os clientes codificam espaços de jeitos diferentes. Os testes exigem que toda requisição curl nos blocos de código do M03, nos três idiomas, seja uma dessas requisições, que todo corpo JSON, `Content-Length` e cabeçalho mostrados correspondam e que o schema mostrado seja igual ao servido. O Markdown das lições nunca é executado. As aspas do Windows PowerShell e o exemplo de precisão em JavaScript são documentados, não executados; outros shells e clientes continuam não verificados.

## Critérios de aceite

- [ ] AC-05.01 · Estado da Sprint 04 registrado e governança inalterada
- [ ] AC-05.02 · Especificação trilíngue e escopo da evidência
- [ ] AC-05.03 · Negociação, regra de charset, schema, eco e casos de contrato da Practice API 0.4.0
- [ ] AC-05.04 · Exatamente sete lições do M03, 21 arquivos localizados
- [ ] AC-05.05 · Estrutura controlada de lição e navegação validadas
- [ ] AC-05.06 · 93 IDs, caminhos e dependências preservados; 62 entradas planejadas
- [ ] AC-05.07 · Comandos, resultados e schema publicados correspondem às verificações fixas por lição
- [ ] AC-05.08 · Prática somente em loopback, com dados fictícios e sem credenciais
- [ ] AC-05.09 · Testes de regressão de negociação, codificações, formulários e multipart
- [ ] AC-05.10 · Três runners aprovados com logs reais
- [ ] AC-05.11 · Codex Review no HEAD exato e auditoria independente
- [ ] AC-05.12 · Squash autorizado e encerramento pós-merge
