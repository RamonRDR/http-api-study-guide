# Retries e backoff exponencial

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Decidir quando repetir e aplicar backoff exponencial com jitter

## Pré-requisitos

[Timeouts](../timeouts/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais e contadores ainda não usados. Coloque entre aspas as URLs com ? ou &, para o shell repassá-las sem mudanças.

## Conceitos

Algumas falhas são temporárias: uma conexão que caiu, um timeout, 502, 503 ou 504 enquanto um serviço reinicia, ou 429 quando se atinge um limite. Repetir essas pode transformar uma falha em sucesso. Outras são permanentes: repetir 400, 401, 403, 404 ou 422 manda o mesmo erro de novo.

```text
Retry?                                  Status or error
yes, with backoff                      connection errors, timeouts, 502, 503, 504
yes, after Retry-After                 429, 503 with Retry-After
only if idempotent (or with a key)     the same failures on POST or PATCH
no                                     400, 401, 403, 404, 409, 412, 422
```

Retries não podem piorar a situação. O backoff exponencial dobra a espera após cada tentativa que falha, até um teto, e para depois de poucas tentativas. O jitter torna cada espera aleatória dentro dessa faixa, para que milhares de clientes que falharam juntos não voltem todos no mesmo instante. Quando o servidor manda Retry-After, espere pelo menos esse tempo.

```text
attempt  base delay (0.5 s * 2^n, cap 8 s)  with full jitter
1        0.5 s                              random 0 to 0.5 s
2        1 s                                random 0 to 1 s
3        2 s                                random 0 to 2 s
4        4 s                                random 0 to 4 s
5        8 s                                random 0 to 8 s, then give up
```

## Exemplos

O recurso de prática falha duas vezes com 503 e depois se recupera; o contador recomeça junto com o servidor. Mande a mesma requisição três vezes, com uma pausa de cerca de um segundo entre elas, como pede o Retry-After. No Windows, digite curl.exe e use aspas duplas nas URLs e nos cabeçalhos.

```bash
curl -i http://127.0.0.1:8080/lab/flaky
curl -i http://127.0.0.1:8080/lab/flaky
curl -i http://127.0.0.1:8080/lab/flaky
```

## Resultados esperados

As duas primeiras tentativas são recusadas com a mesma resposta:

```text
HTTP/1.1 503 Service Unavailable
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 138
Cache-Control: no-store
Retry-After: 1

{"detail":"The practice service is temporarily unavailable; retry later.","status":503,"title":"Service Unavailable","type":"about:blank"}
```

A terceira devolve `{"attempt":3,"message":"Recovered after 2 failed attempts."}`. Um cliente com backoff teria esperado pelo menos 1 segundo, depois pelo menos 1 segundo de novo (o Retry-After vale mais que um backoff menor), e teria tido sucesso sem que ninguém percebesse.

## Erros comuns

Repetir imediatamente em um laço apertado. Repetir para sempre. Repetir qualquer erro, inclusive 400 e 422. Repetir escritas não idempotentes sem Idempotency-Key. Repetir em todas as camadas (navegador, gateway, serviço), o que multiplica as tentativas.

## Segurança

Retries agressivos de muitos clientes podem manter fora do ar um serviço que está se recuperando; é uma negação de serviço autoinfligida. Limite as tentativas, use jitter e respeite o Retry-After.

## Atividade guiada

Escreva pseudocódigo para uma função que chama /lab/flaky com no máximo quatro tentativas, full jitter, base de 0,5 segundo e suporte a Retry-After, e que para nos erros que não devem ser repetidos. Depois calcule a maior espera total que sua função pode produzir.

## Resumo

Repita só falhas temporárias e requisições idempotentes, com backoff exponencial limitado, jitter e respeito ao Retry-After.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Timeouts](../timeouts/README.pt-BR.md) · [Próxima: Webhooks e callbacks](../webhooks/README.pt-BR.md)
