# Mapeando operações para métodos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Mapear operações de criar, ler, atualizar e excluir para métodos e status codes

## Pré-requisitos

[Recursos e design de URIs](../resources-and-uris/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais. Coloque entre aspas as URLs com ? ou &, para o shell repassá-las sem mudanças.

## Conceitos

Criar, ler, atualizar e excluir correspondem a métodos em duas URIs: a coleção e o item. O código de status diz ao cliente o que aconteceu, e o cabeçalho Location depois de uma criação diz onde o novo item está.

```text
Operation        Method and URI           Success
create           POST /products           201 Created + Location
read one         GET /products/{id}       200 OK
read many        GET /products            200 OK
replace          PUT /products/{id}       200 OK
update part      PATCH /products/{id}     200 OK
delete           DELETE /products/{id}    204 No Content
missing item     any method on it         404 Not Found
```

O PUT substitui o documento inteiro, então ele precisa estar completo; o PATCH muda só os membros enviados. Ações que não se encaixam, como cancelar um pedido, costumam ser modeladas como mudança de estado (PATCH com um status) ou como um novo recurso (POST /orders/7/cancellations).

## Exemplos

O ciclo de vida completo de um produto. No Windows, digite curl.exe, use aspas duplas nas URLs e envie corpos JSON de um arquivo, como na lição de POST.

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl -i http://127.0.0.1:8080/products/7
curl -i -X PUT -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2790,"quantity":20}' http://127.0.0.1:8080/products/7
curl -i -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"quantity":5}' http://127.0.0.1:8080/products/7
curl -i -X DELETE http://127.0.0.1:8080/products/7
curl -i http://127.0.0.1:8080/products/7
```

## Resultados esperados

O POST devolve 201 com Location: /products/7, o GET o devolve, o PUT devolve `{"category":"tools","id":7,"name":"Cable crimper","priceCents":2790,"quantity":20,"sku":"TOL-003"}`, o PATCH devolve `{"category":"tools","id":7,"name":"Cable crimper","priceCents":2790,"quantity":5,"sku":"TOL-003"}`, o DELETE devolve 204 e o GET final devolve 404 com `{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}`.

## Erros comuns

Usar POST para toda operação. Devolver 200 com corpo vazio depois de uma exclusão em vez de 204. Usar PUT com um documento parcial. Responder 200 quando o item não existe.

## Segurança

Toda mudança aqui fica na memória e some quando você reinicia a Practice API.

## Atividade guiada

Mapeie as operações de um serviço de pedidos fictício (fazer, ver, mudar quantidade, cancelar, listar por cliente) para métodos, URIs e códigos de sucesso, e justifique as que não se encaixam diretamente.

## Resumo

O CRUD corresponde a POST, GET, PUT ou PATCH e DELETE nas URIs de coleção e de item, cada um com seu código de sucesso.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Recursos e design de URIs](../resources-and-uris/README.pt-BR.md) · [Próxima: Representações e nomes de campos](../representations/README.pt-BR.md)
