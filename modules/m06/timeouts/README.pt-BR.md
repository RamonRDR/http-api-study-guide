# Timeouts

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Definir timeouts de conexão e totais e explicar o que acontece quando expiram

## Pré-requisitos

[Compressão e tamanho do payload](../compression/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais e contadores ainda não usados. Coloque entre aspas as URLs com ? ou &, para o shell repassá-las sem mudanças.

## Conceitos

Um timeout é o máximo que um cliente aceita esperar. Sem ele, uma requisição a um servidor que nunca responde pode travar um programa, prender uma conexão e bloquear as próximas requisições para sempre. Defina pelo menos dois: um timeout de conexão curto para alcançar o servidor e um timeout total para a troca inteira.

```text
Timeout       curl option             Covers
connect       --connect-timeout 2     DNS, TCP and TLS setup
total         --max-time 10           the whole transfer, start to end
(read/idle)   --speed-time/-limit     a transfer that stalls midway
```

Quando um timeout expira, o cliente desiste e informa um erro; o curl termina com código 28. O cliente não sabe se o servidor processou a requisição: ele pode ter terminado um instante depois. Por isso uma escrita que estourou o timeout só deve ser repetida se for idempotente ou levar uma Idempotency-Key. Escolha os valores a partir de medições: um pouco acima do lado lento dos tempos normais de resposta e abaixo da paciência de quem espera a resposta.

## Exemplos

O recurso de prática espera delayMs milissegundos antes de responder (no máximo 3000). Faça uma requisição rápida, depois uma lenta com limite de um segundo, a mesma com limite de cinco segundos e por fim peça mais do que o servidor permite. No Windows, digite curl.exe e use aspas duplas nas URLs e nos cabeçalhos.

```bash
curl -i 'http://127.0.0.1:8080/lab/slow?delayMs=500'
curl -i --max-time 1 'http://127.0.0.1:8080/lab/slow?delayMs=2500'
curl -i --max-time 5 'http://127.0.0.1:8080/lab/slow?delayMs=2500'
curl -i 'http://127.0.0.1:8080/lab/slow?delayMs=9000'
```

## Resultados esperados

A requisição rápida devolve `{"delayMs":500}`. O segundo comando não imprime resposta; depois de cerca de um segundo o curl para e informa (os milissegundos variam um pouco):

```text
curl: (28) Operation timed out after 1001 milliseconds with 0 bytes received
```

Com cinco segundos, a mesma requisição dá certo após 2,5 segundos com `{"delayMs":2500}`. Um atraso acima de 3000 é recusado com 400 e `{"detail":"Parameter delayMs must be an integer from 0 to 3000.","status":400,"title":"Bad Request","type":"about:blank"}`.

## Erros comuns

Deixar o padrão sem timeout total em scripts e serviços. Usar um único timeout enorme para tudo. Repetir um POST que estourou o timeout sem Idempotency-Key e criar uma duplicata. Definir no cliente um timeout maior que o do proxy no meio do caminho, que então sempre desiste antes com 504.

## Segurança

Timeouts protegem o seu próprio serviço: uma dependência lenta sem eles pode esgotar threads e conexões e derrubar o seu serviço também. Nunca teste timeouts inundando um serviço real.

## Atividade guiada

Uma página de produto chama três APIs internas que normalmente respondem em 80, 120 e 300 milissegundos, e a página precisa carregar em até dois segundos. Proponha timeouts de conexão e totais para cada chamada e diga o que a página mostra quando um deles expira.

## Resumo

Sempre defina timeouts de conexão e totais. Um timeout significa resultado desconhecido, então repita só requisições idempotentes, e escolha os valores a partir da latência medida e do orçamento de quem chama.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Compressão e tamanho do payload](../compression/README.pt-BR.md) · [Próxima: Retries e backoff exponencial](../retries-backoff/README.pt-BR.md)
