# Webhooks e callbacks

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar a entrega de webhooks, assinaturas e o tratamento de duplicatas

## Pré-requisitos

[Retries e backoff exponencial](../retries-backoff/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais e contadores ainda não usados. Coloque entre aspas as URLs com ? ou &, para o shell repassá-las sem mudanças.

## Conceitos

Um webhook inverte a direção de sempre: em vez de o seu cliente consultar uma API repetidamente, o provedor manda um POST HTTP para uma URL que você registrou quando um evento acontece, como o estoque ficando baixo ou um pagamento aprovado. O seu endpoint é uma pequena API cujo cliente é o provedor.

```text
provider                                receiver (your API)
event happens
POST /webhooks  ----------------------> verify signature over the raw body
  Webhook-Id, Webhook-Timestamp,        reject old timestamps
  Webhook-Signature                     skip ids already processed
                <---------------------- 2xx quickly, process later
no 2xx? retry later with backoff        so duplicates will arrive
```

Qualquer pessoa que descubra a URL pode postar nela, então o provedor assina cada entrega. Um esquema comum é um HMAC-SHA256 sobre o id do evento, um horário e o corpo bruto, com um segredo conhecido só pelo provedor e por você. O receptor recalcula a assinatura sobre os bytes exatos recebidos, compara em tempo constante e rejeita horários antigos para impedir replays. A entrega é pelo menos uma vez: quando o provedor não recebe um 2xx a tempo, ele manda o evento de novo, então os receptores guardam os ids processados e ignoram duplicatas, respondem rápido e fazem o trabalho lento depois.

```text
signed text  evt_0001.1798200000.{"type":"stock.low","productId":3,"quantity":4}
key          practice-webhook-secret (published practice value)
signature    sha256=6f38f1604f8186a5669383221d34611e0f5a4b3aaf309baffa98b3a907e2b28f  (HMAC-SHA256, hex)
```

## Exemplos

Faça o papel do provedor: entregue um evento assinado, entregue-o de novo, entregue um corpo alterado com a assinatura antiga e entregue sem assinatura. O receptor de prática verifica a assinatura e o id, mas não a idade do horário, para que estes exemplos fixos continuem funcionando. Estes comandos foram escritos para bash. O PowerShell 7.3 ou mais novo repassa ao curl.exe os valores entre aspas simples com as aspas duplas internas intactas; o Windows PowerShell 5.1 remove essas aspas internas, então use Git Bash ou WSL nele.

```bash
curl -i -H 'Content-Type: application/json' -H 'Webhook-Id: evt_0001' -H 'Webhook-Timestamp: 1798200000' -H 'Webhook-Signature: sha256=6f38f1604f8186a5669383221d34611e0f5a4b3aaf309baffa98b3a907e2b28f' -d '{"type":"stock.low","productId":3,"quantity":4}' http://127.0.0.1:8080/lab/webhooks
curl -i -H 'Content-Type: application/json' -H 'Webhook-Id: evt_0001' -H 'Webhook-Timestamp: 1798200000' -H 'Webhook-Signature: sha256=6f38f1604f8186a5669383221d34611e0f5a4b3aaf309baffa98b3a907e2b28f' -d '{"type":"stock.low","productId":3,"quantity":4}' http://127.0.0.1:8080/lab/webhooks
curl -i -H 'Content-Type: application/json' -H 'Webhook-Id: evt_0001' -H 'Webhook-Timestamp: 1798200000' -H 'Webhook-Signature: sha256=6f38f1604f8186a5669383221d34611e0f5a4b3aaf309baffa98b3a907e2b28f' -d '{"type":"stock.low","productId":3,"quantity":40}' http://127.0.0.1:8080/lab/webhooks
curl -i -H 'Content-Type: application/json' -H 'Webhook-Id: evt_0001' -H 'Webhook-Timestamp: 1798200000' -d '{"type":"stock.low","productId":3,"quantity":4}' http://127.0.0.1:8080/lab/webhooks
```

## Resultados esperados

A primeira entrega devolve `{"duplicate":false,"id":"evt_0001","type":"stock.low"}` e a repetição devolve `{"duplicate":true,"id":"evt_0001","type":"stock.low"}`: o receptor reconheceu o id. Mudar um número no corpo quebra a assinatura:

```text
HTTP/1.1 403 Forbidden
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 100
Cache-Control: no-store

{"detail":"Webhook signature does not match.","status":403,"title":"Forbidden","type":"about:blank"}
```

Sem o cabeçalho de assinatura, a entrega é recusada com 400 antes de qualquer verificação do conteúdo.

## Erros comuns

Verificar a assinatura sobre o JSON serializado de novo em vez dos bytes brutos. Comparar assinaturas com uma comparação de texto comum. Fazer trabalho lento antes de responder, e o provedor estoura o timeout e manda duplicatas. Processar o mesmo evento duas vezes. Ignorar o horário, o que permite repetir mais tarde uma entrega capturada.

## Segurança

O segredo aqui é um dado de prática publicado; um segredo real de webhook deve ficar fora do código e dos logs e ser trocado se for exposto. Registre só URLs de webhook que você controla, use HTTPS e nunca aponte um provedor para o servidor de outra pessoa.

## Atividade guiada

Projete o receptor de um evento stock.low: liste as verificações em ordem, o status de cada falha, onde você guarda os ids processados e por quanto tempo, e que trabalho acontece depois do 2xx. Depois explique como uma tolerância de cinco minutos no horário limita ataques de replay.

## Resumo

Webhooks são POSTs do provedor para você; verifique um HMAC sobre o corpo bruto, rejeite horários antigos, responda 2xx rápido e elimine duplicatas pelo id do evento, porque as entregas se repetem.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Retries e backoff exponencial](../retries-backoff/README.pt-BR.md) · [Próxima: Request IDs, logs e observabilidade](../observability/README.pt-BR.md)
