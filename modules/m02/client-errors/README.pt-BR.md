# 4xx Erros do cliente

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Diagnosticar respostas 400, 401, 403, 404, 405, 409, 415, 422 e 429

## Pré-requisitos

[3xx Redirecionamento](../redirects/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais. O recurso /lab/status existe só para prática: ele responde com o código de status do caminho.

## Conceitos

Uma resposta 4xx diz que o servidor não vai processar a requisição como foi enviada. Normalmente a requisição precisa mudar; 429 é a exceção, em que a mesma requisição pode dar certo depois de uma pausa. 400 Bad Request: sintaxe ou parâmetros malformados. 401 Unauthorized: credenciais ausentes ou inválidas, com um cabeçalho WWW-Authenticate dizendo como autenticar. 403 Forbidden: autenticado, mas sem permissão. 404 Not Found: recurso inexistente. 405 Method Not Allowed: método errado, com Allow.

409 Conflict: a requisição conflita com o estado atual, como um sku duplicado. 415 Unsupported Media Type: o servidor não aceita o Content-Type do corpo. 422 Unprocessable Content: dados bem formados, mas inválidos. 429 Too Many Requests: diminua o ritmo, muitas vezes com Retry-After.

## Exemplos

Dois erros reais do recurso de produtos e três simulados (no Windows coloque o JSON em um arquivo e use curl.exe):

```bash
curl -i -H 'Content-Type: text/plain' -d 'hello' http://127.0.0.1:8080/products
curl -i -X PUT -H 'Content-Type: application/json' -d '{"quantity":1}' http://127.0.0.1:8080/products/1
curl -i http://127.0.0.1:8080/lab/status/401
curl -i http://127.0.0.1:8080/lab/status/403
curl -i http://127.0.0.1:8080/lab/status/429
```

## Resultados esperados

O POST com text/plain devolve HTTP/1.1 415 Unsupported Media Type com `{"detail":"Send the body as application/json.","status":415,"title":"Unsupported Media Type","type":"about:blank"}`. O PUT incompleto devolve 422 com `{"detail":"Missing field: sku.","status":422,"title":"Unprocessable Content","type":"about:blank"}`. A resposta 401 diz ao cliente como autenticar:

```text
HTTP/1.1 401 Unauthorized
Server: InventoryPracticeAPI/0.4.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 105
Cache-Control: no-store
WWW-Authenticate: Bearer realm="practice-api"

{"detail":"The lab simulated this status code.","status":401,"title":"Unauthorized","type":"about:blank"}
```

A resposta 403 não tem cabeçalho WWW-Authenticate, e a resposta 429 traz Retry-After: 30 com `{"detail":"The lab simulated this status code.","status":429,"title":"Too Many Requests","type":"about:blank"}`.

## Erros comuns

Confundir 401 e 403: 401 quer dizer quem é você, 403 quer dizer você não pode. Devolver 404 para esconder um recurso de usuários sem permissão é uma escolha deliberada, não um acidente. Repetir sem mudanças um 4xx que não seja 429: ele vai falhar de novo. Ignorar o Retry-After de um 429 e piorar o limite de taxa.

## Segurança

As respostas 401, 403 e 429 aqui são simuladas; a Practice API não tem credenciais até o módulo de segurança.

## Atividade guiada

Produza um 400, um 404, um 405 e um 409 reais no recurso de produtos usando comandos das lições do M01. Para cada um, escreva que parte da requisição você mudaria para dar certo.

## Resumo

Códigos 4xx pedem que o cliente mude a requisição, ou que espere, no caso do 429; 401 e 403, 409 e 422, e 429 com Retry-After apontam cada um para uma correção diferente.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: 3xx Redirecionamento](../redirects/README.pt-BR.md) · [Próxima: 5xx Erros do servidor](../server-errors/README.pt-BR.md)
