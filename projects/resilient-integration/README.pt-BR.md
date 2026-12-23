# Resilient Integration

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Projetar uma integração que resista a timeouts, retries e entregas duplicadas

## Pré-requisitos

[Chaves de idempotência e retries seguros](../../modules/m04/idempotency-keys/README.pt-BR.md) e [Retries e backoff exponencial](../../modules/m06/retries-backoff/README.pt-BR.md) e [Webhooks e callbacks](../../modules/m06/webhooks/README.pt-BR.md).

Inicie uma Practice API nova (python practice-api/inventory_api.py) antes da validação: os comandos supõem os dados originais e contadores ainda não usados, e rodam na ordem mostrada. No Windows, digite curl.exe; os comandos foram escritos para bash, então use Git Bash ou WSL com o Windows PowerShell 5.1.

## Cenário

Um sistema de pedidos cria produtos na API de estoque e recebe de volta webhooks de estoque. A rede entre eles perde respostas, fica lenta e às vezes repete entregas. Você vai projetar uma integração que nunca cria um produto duas vezes, desiste de chamadas lentas, tenta de novo só o que é seguro e processa cada evento uma única vez.

## Instruções

Rode os comandos de validação e registre o que cada um prova: o POST repetido com a mesma Idempotency-Key, o 422 para a mesma chave com outro corpo, o timeout do cliente, as duas respostas 503 com Retry-After antes do sucesso e a entrega duplicada do webhook.

Escreva design.md com: quando o cliente gera uma Idempotency-Key e por quanto tempo a guarda; o timeout de cada chamada; quais status são tentados de novo, com backoff exponencial, teto e jitter, e quais nunca são; e como os ids de webhook são guardados para que uma duplicata seja confirmada mas não processada de novo.

Acrescente um diagrama de sequência em texto para um pedido: o POST estoura o timeout, o cliente tenta de novo com a mesma chave e um evento stock.low duplicado chega depois.

## Resultados esperados

Dois 201 para um único produto, um 422, um timeout (o curl termina com código 28 e não imprime status), dois 503, uma recuperação e duas confirmações de webhook:

```text
Passo  Status   Media type
1      201      application/json
2      201      application/json
3      422      application/problem+json
4      curl 28  -
5      503      application/problem+json
6      503      application/problem+json
7      200      application/json
8      200      application/json
9      200      application/json
```

O segundo POST devolve o mesmo produto com Idempotent-Replayed: true, então o id 7 existe uma vez só. A terceira chamada a /lab/flaky devolve `{"attempt":3,"message":"Recovered after 2 failed attempts."}`. A segunda entrega do webhook devolve `{"duplicate":true,"id":"evt_0001","type":"stock.low"}`.

## Validação

Rode estes comandos e compare cada status e media type com a tabela de Resultados esperados. Qualquer diferença indica que suas anotações ou seu ambiente precisam de uma segunda olhada; reinicie o servidor e rode tudo de novo desde o início.

```bash
curl -i -H 'Idempotency-Key: order-2026-0001' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl -i -H 'Idempotency-Key: order-2026-0001' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl -i -H 'Idempotency-Key: order-2026-0001' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":30}' http://127.0.0.1:8080/products
curl -i --max-time 1 'http://127.0.0.1:8080/lab/slow?delayMs=2500'
curl -i http://127.0.0.1:8080/lab/flaky
curl -i http://127.0.0.1:8080/lab/flaky
curl -i http://127.0.0.1:8080/lab/flaky
curl -i -H 'Content-Type: application/json' -H 'Webhook-Id: evt_0001' -H 'Webhook-Timestamp: 1798200000' -H 'Webhook-Signature: sha256=6f38f1604f8186a5669383221d34611e0f5a4b3aaf309baffa98b3a907e2b28f' -d '{"type":"stock.low","productId":3,"quantity":4}' http://127.0.0.1:8080/lab/webhooks
curl -i -H 'Content-Type: application/json' -H 'Webhook-Id: evt_0001' -H 'Webhook-Timestamp: 1798200000' -H 'Webhook-Signature: sha256=6f38f1604f8186a5669383221d34611e0f5a4b3aaf309baffa98b3a907e2b28f' -d '{"type":"stock.low","productId":3,"quantity":4}' http://127.0.0.1:8080/lab/webhooks
```

Quando terminar, compare seu trabalho com a [solução de referência](solution/README.pt-BR.md).

## Rubrica

Pontue cada critério como 0 (ausente), 1 (parcial) ou 2 (completo); 8 ou mais de 10 é aprovado.

- As idempotency keys são geradas por operação, reutilizadas no retry e nunca compartilhadas entre requisições diferentes.
- Timeouts, condições de retry, backoff, teto e jitter têm números concretos, respeitando o Retry-After.
- Erros 4xx diferentes de 408 e 429 nunca são tentados de novo, e o motivo é explicado.
- A deduplicação de webhooks por id é descrita, incluindo o que é guardado e por quanto tempo.
- O diagrama de sequência é coerente com as respostas observadas.

## Segurança

Trabalhe somente com a Practice API local em 127.0.0.1 e seus dados fictícios. Não aponte estes comandos para serviços reais e não cole credenciais reais nas suas anotações.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Secure Access Workflow](../secure-access-workflow/README.pt-BR.md) · [Próxima: API Review & Versioning Plan](../api-review-versioning/README.pt-BR.md)
