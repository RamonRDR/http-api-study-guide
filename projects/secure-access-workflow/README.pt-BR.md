# Secure Access Workflow

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Exercitar operações protegidas por token e explicar cada 401 e 403

## Pré-requisitos

[Bearer tokens](../../modules/m05/bearer-tokens/README.pt-BR.md).

Inicie uma Practice API nova (python practice-api/inventory_api.py) antes da validação: os comandos supõem os dados originais e contadores ainda não usados, e rodam na ordem mostrada. No Windows, digite curl.exe; os comandos foram escritos para bash, então use Git Bash ou WSL com o Windows PowerShell 5.1.

## Cenário

A revisão de segurança das ferramentas de administração do estoque pede evidências de que a API distingue credenciais ausentes, inválidas e insuficientes. Você vai exercitar os recursos protegidos com as credenciais de prática publicadas e explicar cada 401 e 403 a partir da própria resposta.

## Instruções

Rode os comandos de validação em ordem e preencha access.md com uma linha por requisição: a credencial enviada (nenhuma, token reader, token desconhecido, token admin ou API key), o status, o cabeçalho WWW-Authenticate se houver e o detail do problema.

Para cada 401, diga se o cliente deve enviar credenciais ou trocá-las. Para cada 403, diga qual scope falta e por que tentar de novo com a mesma credencial não funciona.

Descreva como um cliente real manteria um token fora de logs, do histórico do shell e de capturas de tela, e como reagiria a error="invalid_token".

## Resultados esperados

Dois 401, dois 403 e dois sucessos:

```text
Passo  Status   Media type
1      401      application/problem+json
2      200      application/json
3      401      application/problem+json
4      403      application/problem+json
5      200      application/json
6      403      application/problem+json
```

O token reader é aceito em /lab/whoami com `{"scheme":"Bearer","scopes":["read"],"subject":"reader"}` mas recusado em /lab/admin com `{"detail":"This credential does not have the admin scope.","status":403,"title":"Forbidden","type":"about:blank"}` e WWW-Authenticate: Bearer realm="practice-api", error="insufficient_scope", scope="admin". O token admin devolve `{"scheme":"Bearer","scopes":["read","admin"],"subject":"admin"}`.

## Validação

Rode estes comandos e compare cada status e media type com a tabela de Resultados esperados. Qualquer diferença indica que suas anotações ou seu ambiente precisam de uma segunda olhada; reinicie o servidor e rode tudo de novo desde o início.

```bash
curl -i http://127.0.0.1:8080/lab/whoami
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/whoami
curl -i -H 'Authorization: Bearer practice-token-unknown' http://127.0.0.1:8080/lab/whoami
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/admin
curl -i -H 'Authorization: Bearer practice-token-admin' http://127.0.0.1:8080/lab/admin
curl -i -H 'X-API-Key: practice-key-0001' http://127.0.0.1:8080/lab/admin
```

Quando terminar, compare seu trabalho com a [solução de referência](solution/README.pt-BR.md).

## Rubrica

Pontue cada critério como 0 (ausente), 1 (parcial) ou 2 (completo); 8 ou mais de 10 é aprovado.

- Cada requisição está registrada com credencial, status, WWW-Authenticate e detail.
- Todo 401 é explicado como autenticação ausente ou inválida, com a reação certa do cliente.
- Todo 403 é explicado como decisão de autorização, com o scope que falta nomeado.
- A orientação sobre tokens cobre logs, histórico e capturas de tela.
- Só as credenciais de prática publicadas aparecem no trabalho.

## Segurança

Trabalhe somente com a Practice API local em 127.0.0.1 e seus dados fictícios. Não aponte estes comandos para serviços reais e não cole credenciais reais nas suas anotações.

Os tokens e a API key daqui são valores de prática publicados e fictícios que só o servidor local aceita. Nunca reutilize esse padrão em segredos reais.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Paginated Sync Client](../paginated-sync-client/README.pt-BR.md) · [Próxima: Resilient Integration](../resilient-integration/README.pt-BR.md)
