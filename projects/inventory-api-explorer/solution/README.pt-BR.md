# Inventory API Explorer: solução de referência

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Como usar esta página

Termine primeiro o seu api-notes.md. Esta é uma resposta completa, não a única: compare os fatos e os motivos, não as palavras.

## Requisições

Inicie o servidor primeiro: python practice-api/inventory_api.py. Todos os dados são fictícios e voltam ao estado original a cada início.

```bash
curl -i http://127.0.0.1:8080/health
curl -i http://127.0.0.1:8080/products
curl -i http://127.0.0.1:8080/products/3
curl 'http://127.0.0.1:8080/products?category=storage'
curl -G --data-urlencode 'q=box large' http://127.0.0.1:8080/products
curl -i 'http://127.0.0.1:8080/products?sort=-priceCents&limit=2'
curl -i http://127.0.0.1:8080/products/99
```

| Passo | Status | Media type | Significado |
| --- | --- | --- | --- |
| 1 | 200 | application/json | O servidor está no ar, e a versão é 0.8.0. |
| 2 | 200 | application/json | A lista completa: seis produtos, na ordem do id. |
| 3 | 200 | application/json | Um produto, lido pelo id. |
| 4 | 200 | application/json | Só a categoria storage: produtos 3 e 4. |
| 5 | 200 | application/json | Nomes que contêm o texto box large: produto 4. |
| 6 | 200 | application/json | Os dois produtos mais caros, 6 e 5, e um link para a próxima página. |
| 7 | 404 | application/problem+json | Nenhum produto tem o id 99. |

Os passos 4 e 5 rodam sem -i, então o curl mostra só o corpo. Acrescente -i para ver o status e o media type.

## Recurso: health

/health não recebe parâmetros de query. Ele responde `{"apiVersion":"0.8.0","status":"ok"}`. Use-o para conferir se o servidor está no ar antes de procurar outra causa.

## Recurso: products

| Parâmetro | Efeito | Exemplo |
| --- | --- | --- |
| category | Mantém uma categoria: cables, storage ou tools. | /products?category=storage |
| q | Busca texto no nome, sem diferenciar maiúsculas de minúsculas. | /products?q=box%20large |
| sort | Ordena por um campo; o sinal de menos na frente indica ordem decrescente. | /products?sort=-priceCents |
| limit | Define o tamanho da página, de 1 a 100, e ativa a paginação. | /products?limit=2 |

Um espaço não pode aparecer em uma URL. Com -G e --data-urlencode, o curl põe q na query string e codifica o espaço como + ou como %20, conforme a versão. O servidor lê os dois como espaço. Veja a linha que começa com GET no curl -v para saber qual deles o seu curl enviou.

## Erros

O produto que não existe responde com problem details: `{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}`.

- status: o código HTTP de novo. O cliente lê este campo primeiro e decide o que fazer.
- type: o tipo do problema. Aqui, about:blank quer dizer que o status já diz tudo.
- title: um nome curto para o tipo do problema.
- detail: uma explicação para pessoas. Mostre o texto, mas nunca faça um programa depender dele.

## Outras respostas boas

Outra ordem de seções serve, se uma pessoa nova na equipe conseguir seguir do começo ao fim. As notas ainda precisam ter os comandos exatos, os quatro parâmetros com um exemplo que funciona, a codificação de q e os campos do problem details.

## Navegação

[Voltar ao projeto](../README.pt-BR.md)
