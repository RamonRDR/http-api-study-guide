# Problem Details (RFC 9457)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ler e produzir corpos de erro no formato problem details

## Pré-requisitos

[5xx Erros do servidor](../server-errors/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais. O recurso /lab/status existe só para prática: ele responde com o código de status do caminho.

## Conceitos

A RFC 9457 define um formato JSON padrão para corpos de erro, servido como application/problem+json. Seus membros são type (uma URI que identifica o tipo de problema; about:blank quer dizer que o código de status diz tudo), title (um resumo curto desse tipo), status (o código HTTP, repetido por conveniência), detail (uma explicação desta ocorrência) e instance (uma URI desta ocorrência, opcional).

As APIs podem acrescentar membros de extensão, como uma lista de campos inválidos. Os clientes devem decidir por status e type, mostrar detail para pessoas e ignorar membros que não conhecem.

## Exemplos

Um produto inexistente e um sku inválido (curl.exe e um arquivo JSON no Windows):

```bash
curl -i http://127.0.0.1:8080/products/999
curl -i -H 'Content-Type: application/json' -d '{"sku":"tool-3","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

## Resultados esperados

A primeira requisição devolve:

```text
HTTP/1.1 404 Not Found
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 90
Cache-Control: no-store

{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}
```

A segunda devolve HTTP/1.1 422 Unprocessable Content com `{"detail":"Field sku must be three capital letters, a hyphen and three digits.","status":422,"title":"Unprocessable Content","type":"about:blank"}`. O title é o mesmo para todo 422; o detail explica esta requisição.

## Erros comuns

Interpretar o texto de detail para decidir o que fazer: ele é para pessoas e pode mudar. Enviar problem details com Content-Type application/json, o que esconde o formato. Colocar segredos ou stack traces no detail. Supor que toda API usa problem details: confira o media type antes.

## Segurança

Corpos de erro costumam ir para logs e para usuários, então mantenha-os sem dados internos; a Practice API informa apenas o que o cliente enviou errado.

## Atividade guiada

Provoque três problem details diferentes na Practice API (400, 405 e 409) e compare seus membros. Depois escreva o corpo de problem details que você devolveria para um produto sem estoque no momento de um pedido.

## Resumo

Problem details dão aos erros um formato padrão: type, title, status, detail e instance, servidos como application/problem+json.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: 5xx Erros do servidor](../server-errors/README.pt-BR.md) · [Próxima: Diagnosticando requisições com falha](../diagnosing-failures/README.pt-BR.md)
