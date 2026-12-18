# Validando payloads de requisição

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Prever e interpretar erros de validação para corpos de requisição inválidos

## Pré-requisitos

[Descrevendo dados com JSON Schema](../json-schema/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais. O recurso /lab/echo existe só para prática: ele informa como o servidor interpretou o corpo enviado e não muda nada.

## Conceitos

Os servidores verificam o corpo de uma requisição em camadas e param na primeira falha, então o status diz qual camada corrigir. Esta API confere, em ordem:

```text
1  Content-Type is application/json       otherwise 415
2  the body is valid UTF-8 JSON           otherwise 400
3  the document passes every field rule   otherwise 422, first problem only
4  the sku is not already used            otherwise 409
5  the product is stored                  201 with Location
```

Um 400 quer dizer que o corpo nem pôde ser lido como JSON; um 422, que foi lido mas viola uma regra; um 409, que é válido mas conflita com os dados guardados. Esta API informa só o primeiro problema, então corrija e reenvie até a requisição passar.

## Exemplos

Percorra todas as camadas com o recurso de produtos, terminando com uma requisição válida. No Windows, digite curl.exe e envie corpos JSON de um arquivo salvo em UTF-8, como na lição de POST; o Windows PowerShell 5.1 pode remover as aspas internas de argumentos -d.

```bash
curl -i -d 'sku=TOL-003' http://127.0.0.1:8080/products
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003",}' http://127.0.0.1:8080/products
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":"2990","quantity":25}' http://127.0.0.1:8080/products
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"food","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl -i -H 'Content-Type: application/json' -d '{"sku":"CBL-001","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

## Resultados esperados

O formulário devolve 415, a vírgula final 400, o preço escrito como string 422 com `{"detail":"Field priceCents must be an integer from 0 to 100000000.","status":422,"title":"Unprocessable Content","type":"about:blank"}`, a categoria desconhecida 422 com `{"detail":"Field category must be one of cables, storage, tools.","status":422,"title":"Unprocessable Content","type":"about:blank"}`, e o sku existente CBL-001 409 com `{"detail":"A product with this sku already exists.","status":409,"title":"Conflict","type":"about:blank"}`. A última requisição passa por todas as camadas:

```text
HTTP/1.1 201 Created
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 98
Cache-Control: no-store
Location: /products/7

{"category":"tools","id":7,"name":"Cable crimper","priceCents":2990,"quantity":25,"sku":"TOL-003"}
```

## Erros comuns

Corrigir o problema informado e supor que o corpo agora é válido. Enviar números como strings porque um formulário ou uma planilha os gerou. Repetir um 409 sem mudanças. Ler o texto de detail no código em vez do status.

## Segurança

A requisição válida acrescenta um produto apenas aos dados na memória; reinicie a Practice API para restaurar os seis produtos originais.

## Atividade guiada

Monte um documento com três problemas ao mesmo tempo e preveja, antes de cada requisição, qual erro a API vai informar. Corrija-os um a um até receber 201.

## Resumo

Os corpos são verificados em camadas: media type, sintaxe JSON, regras de campo e conflitos; leia o status para saber qual camada falhou.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Descrevendo dados com JSON Schema](../json-schema/README.pt-BR.md)
