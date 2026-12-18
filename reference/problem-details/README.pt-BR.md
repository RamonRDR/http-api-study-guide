# Formatos de erro e problem details

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar as entradas da categoria Formatos de erro e problem details por intenção, sintaxe, efeito e diferenças entre clientes

## Como ler esta página

Cada entrada traz a intenção, a sintaxe, o efeito e as diferenças entre clientes (curl, PowerShell, urllib do Python e navegadores). Os exemplos rodam na Inventory Practice API local em 127.0.0.1, com seus dados fictícios; inicie um servidor novo antes de testá-los e digite curl.exe no Windows.

## Entradas

### type

Intenção: Identificar o tipo de problema com uma URI.

Sintaxe: `"type": "about:blank"`

Efeito: Clientes decidem pelo type, não pelo texto de title ou detail. about:blank significa que o problema é descrito só pelo código de status, como em todo erro da Practice API.

Diferenças entre clientes: Compare-o como texto; ele não precisa apontar para uma página da web.

Exemplo na Practice API, status 404:

```bash
curl -i http://127.0.0.1:8080/products/99
```

### title

Intenção: Dar um resumo humano curto do tipo de problema.

Sintaxe: `"title": "Unprocessable Content"`

Efeito: Fica igual em toda ocorrência de um type; com about:blank é a frase de motivo do status. Não o interprete.

Diferenças entre clientes: Mostre-o às pessoas; deixe o código usar type e status.

Exemplo na Practice API, status 422:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"tool-3","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### status

Intenção: Repetir o código de status HTTP dentro do corpo.

Sintaxe: `"status": 422`

Efeito: Útil quando o corpo é registrado ou repassado sem os cabeçalhos. Ele precisa coincidir com o status real; se divergirem, confie na linha de status.

Diferenças entre clientes: Todo cliente também expõe o status real: curl -w, StatusCode no PowerShell, response.status ou HTTPError.code no urllib.

Exemplo na Practice API, status 422:

```bash
curl -i -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"priceCents":-5}' http://127.0.0.1:8080/products/1
```

### detail

Intenção: Explicar esta ocorrência do problema para uma pessoa.

Sintaxe: `"detail": "Field priceCents must be an integer from 0 to 100000000."`

Efeito: Diz o que deu errado e como corrigir. Nunca deve conter segredos, stack traces ou dados de outros usuários.

Diferenças entre clientes: Imprima ou registre como texto; não dependa da redação, que pode mudar.

Exemplo na Practice API, status 422:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":29.9,"quantity":25}' http://127.0.0.1:8080/products
```

### instance and extensions

Intenção: Apontar para esta ocorrência e acrescentar membros específicos do problema.

Sintaxe: `"instance": "/orders/123/errors/7", "balance": 30`

Efeito: instance é uma URI desta ocorrência; membros de extensão levam dados como uma lista de campos inválidos. A Practice API não envia nenhum dos dois.

Diferenças entre clientes: Clientes devem ignorar membros de extensão que não conhecem.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: URLs e parâmetros de query](../urls-and-queries/README.pt-BR.md) · [Próxima: Elementos do OpenAPI](../openapi/README.pt-BR.md)
