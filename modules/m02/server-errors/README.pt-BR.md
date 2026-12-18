# 5xx Erros do servidor

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reconhecer 500, 502, 503 e 504 e decidir se uma nova tentativa faz sentido

## Pré-requisitos

[4xx Erros do cliente](../client-errors/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais. O recurso /lab/status existe só para prática: ele responde com o código de status do caminho.

## Conceitos

Uma resposta 5xx diz que o servidor falhou em uma requisição que pode ter sido válida. 500 Internal Server Error: uma falha inesperada. 502 Bad Gateway: um proxy ou gateway recebeu uma resposta inválida do servidor por trás dele. 503 Service Unavailable: sobrecarga temporária ou manutenção, muitas vezes com Retry-After. 504 Gateway Timeout: um gateway desistiu de esperar pelo servidor por trás dele.

Repetir ou não depende do método e do código. Repetir uma requisição segura ou idempotente depois de 502, 503 ou 504 costuma ser razoável, com espera crescente e um limite; repetir um POST pode duplicar um trabalho que de fato deu certo por trás do gateway.

## Exemplos

Peça ao lab cada erro de servidor (curl.exe no Windows):

```bash
curl -i http://127.0.0.1:8080/lab/status/500
curl -i http://127.0.0.1:8080/lab/status/502
curl -i http://127.0.0.1:8080/lab/status/503
curl -i http://127.0.0.1:8080/lab/status/504
```

## Resultados esperados

Cada requisição devolve sua linha de status, como HTTP/1.1 502 Bad Gateway, com um corpo de problem details cujo title corresponde à frase. Só a resposta 503 acrescenta uma dica de quando tentar de novo:

```text
HTTP/1.1 503 Service Unavailable
Server: InventoryPracticeAPI/0.3.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 112
Cache-Control: no-store
Retry-After: 30

{"detail":"The lab simulated this status code.","status":503,"title":"Service Unavailable","type":"about:blank"}
```

## Erros comuns

Culpar a própria requisição por um 5xx sem verificar: um 500 é defeito do servidor. Repetir imediatamente e para sempre, o que transforma uma queda em uma enxurrada. Repetir um POST depois de 504 sem chave de idempotência. Mostrar stack traces de respostas 500 para usuários finais.

## Segurança

Essas respostas são simuladas. Um servidor real não deve vazar detalhes internos, como caminhos de arquivo ou consultas, nos corpos 5xx.

## Atividade guiada

Para cada um dos quatro códigos, decida se um cliente deve repetir um GET, um PUT e um POST, e depois de quanto tempo. Use o valor de Retry-After do 503 na resposta.

## Resumo

Códigos 5xx são falhas do servidor; repita apenas requisições seguras de repetir, com espera crescente, e respeite o Retry-After.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: 4xx Erros do cliente](../client-errors/README.pt-BR.md) · [Próxima: Problem Details (RFC 9457)](../problem-details/README.pt-BR.md)
