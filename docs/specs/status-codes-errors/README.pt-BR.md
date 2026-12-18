# Sprint 04 · Status codes e erros

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: as sete lições do M02 (21 documentos Markdown) e a Inventory Practice API 0.3.0. A API acrescenta o recurso de prática `/lab/status/{code}` (`GET` e `HEAD`), que responde com um de 20 códigos de status fixos e não muda estado: códigos de sucesso com um pequeno corpo JSON, redirecionamentos com `Location` e sem corpo, erros com problem details, `WWW-Authenticate` no 401 e `Retry-After` no 429 e no 503. As frases de status são fixas, então toda versão do Python envia as mesmas linhas de status. Os clientes do contrato só seguem redirecionamentos quando um caso pede. As lições do M00 e do M01 são atualizadas para a nova versão. Produtos, dataset, IDs estáveis, pré-requisitos, o inventário Standard e as 69 entradas planejadas restantes não mudam. Este pull request está empilhado sobre a Sprint 03.

## Escopo da evidência

Os casos de contrato 0.3.0 (42 casos, executados em ordem em um servidor novo) cobrem todos os status que a API devolve, inclusive todos os códigos simulados, redirecionamentos seguidos e não seguidos e `HEAD` em um redirecionamento, com `urllib` e curl. O smoke do M02 executa em ordem os comandos curl publicados em cada lição, em um servidor recém-iniciado, com `urllib` e curl; `-L` é a única opção acrescentada ao subconjunto revisado. Os testes exigem que toda requisição curl nos blocos de código do M02, nos três idiomas, seja uma dessas requisições, e que todo corpo JSON, `Content-Length`, `Location`, `Retry-After` e `WWW-Authenticate` mostrados correspondam. O Markdown das lições nunca é executado. O exemplo de conexão recusada é descrito, não executado. As aspas do Windows PowerShell são documentadas, não executadas; outros shells e clientes continuam não verificados.

## Critérios de aceite

- [ ] AC-04.01 · Estado da Sprint 03 registrado e governança inalterada
- [ ] AC-04.02 · Especificação trilíngue e escopo da evidência
- [ ] AC-04.03 · Lab de status, frases fixas e casos de contrato da Practice API 0.3.0
- [ ] AC-04.04 · Exatamente sete lições do M02, 21 arquivos localizados
- [ ] AC-04.05 · Estrutura controlada de lição e navegação validadas
- [ ] AC-04.06 · 93 IDs, caminhos e dependências preservados; 69 entradas planejadas
- [ ] AC-04.07 · Comandos, resultados e cabeçalhos publicados correspondem às verificações fixas por lição
- [ ] AC-04.08 · Prática somente em loopback, com dados fictícios e sem credenciais
- [ ] AC-04.09 · Testes de regressão do recurso lab e do tratamento de redirecionamentos
- [ ] AC-04.10 · Três runners aprovados com logs reais
- [ ] AC-04.11 · Codex Review no HEAD exato e auditoria independente
- [ ] AC-04.12 · Squash autorizado e encerramento pós-merge
