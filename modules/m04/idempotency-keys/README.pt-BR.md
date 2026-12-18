# Chaves de idempotência e retries seguros

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar chaves de idempotência para tornar seguras as requisições POST repetidas

## Pré-requisitos

[Versionamento e evolução](../versioning/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais. Coloque entre aspas as URLs com ? ou &, para o shell repassá-las sem mudanças.

## Conceitos

O POST não é idempotente: se uma resposta se perde e o cliente repete, o servidor pode criar o item duas vezes. Uma chave de idempotência resolve isso: o cliente envia um cabeçalho Idempotency-Key único com a requisição, e o servidor guarda o resultado daquela chave. Uma nova tentativa com a mesma chave e o mesmo corpo recebe a resposta guardada em vez de uma segunda criação.

Esta API marca respostas repetidas com Idempotent-Replayed: true, responde 422 quando uma chave é reutilizada com outro corpo, aceita de 1 a 255 caracteres ASCII visíveis e guarda só criações bem-sucedidas, para que uma requisição que falhou possa ser corrigida e reenviada com a mesma chave. Gere uma chave aleatória nova, como um UUID, para cada nova operação.

## Exemplos

Crie com uma chave, repita, reutilize a chave com outro corpo, envie uma chave inválida e conte os produtos. No Windows, digite curl.exe, use aspas duplas nas URLs e envie corpos JSON de um arquivo, como na lição de POST.

```bash
curl -i -H 'Idempotency-Key: order-2026-0001' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl -i -H 'Idempotency-Key: order-2026-0001' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl -i -H 'Idempotency-Key: order-2026-0001' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":30}' http://127.0.0.1:8080/products
curl -i -H 'Idempotency-Key: order 1' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl -i 'http://127.0.0.1:8080/products?q=crimper'
```

## Resultados esperados

A primeira requisição devolve 201 com o produto 7. A repetição devolve a mesma resposta sem criar nada:

```text
HTTP/1.1 201 Created
Server: InventoryPracticeAPI/0.6.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 98
Cache-Control: no-store
Location: /products/7
Idempotent-Replayed: true

{"category":"tools","id":7,"name":"Cable crimper","priceCents":2990,"quantity":25,"sku":"TOL-003"}
```

O corpo alterado devolve 422 com `{"detail":"This Idempotency-Key was already used with a different request.","status":422,"title":"Unprocessable Content","type":"about:blank"}`, a chave com espaço devolve 400, e a busca encontra exatamente um alicate: `{"count":1,"items":[{"category":"tools","id":7,"name":"Cable crimper","priceCents":2990,"quantity":25,"sku":"TOL-003"}]}`.

## Erros comuns

Reutilizar uma chave para operações diferentes. Gerar a chave a cada nova tentativa, o que anula o mecanismo. Repetir um POST sem chave depois de um timeout. Esperar que o servidor guarde chaves para sempre; serviços reais as expiram.

## Segurança

As chaves guardadas por esta API ficam na memória e somem ao reiniciar. Serviços reais precisam separar as chaves por cliente, para que um cliente não receba a resposta de outro.

## Atividade guiada

Simule uma resposta perdida: envie um POST com uma chave, finja que não viu a resposta e repita três vezes. Depois explique o que aconteceria sem a chave e projete a chave que um app móvel deveria enviar quando o usuário toca em Comprar duas vezes.

## Resumo

Uma Idempotency-Key torna seguro repetir um POST: mesma chave e mesmo corpo repetem o primeiro resultado; outro corpo com a mesma chave é rejeitado.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Versionamento e evolução](../versioning/README.pt-BR.md)
