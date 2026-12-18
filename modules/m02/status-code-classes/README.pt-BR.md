# Classes de status code

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Interpretar as cinco classes de status code e o que cada uma indica ao cliente

## Pré-requisitos

[Estrutura de uma mensagem HTTP](../../m01/message-structure/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais. O recurso /lab/status existe só para prática: ele responde com o código de status do caminho.

## Conceitos

Toda resposta traz um código de status de três dígitos. O primeiro dígito é a classe, e um cliente que não conhece um código específico deve tratá-lo como o código x00 da sua classe: um 299 desconhecido é tratado como 200, um 499 como 400.

Os códigos 1xx são informativos e antecedem a resposta final; o curl raramente os mostra. 2xx significa que a requisição deu certo, 3xx que o cliente precisa procurar em outro lugar, 4xx que a requisição tem um problema que o cliente deve corrigir e 5xx que o servidor falhou ao atender uma requisição válida.

A frase depois do código, como OK ou Not Found, é só uma dica para pessoas. Programas devem decidir pelo número.

## Exemplos

Peça ao lab um código de três classes:

```bash
curl -i http://127.0.0.1:8080/lab/status/200
curl -i http://127.0.0.1:8080/lab/status/404
curl -i http://127.0.0.1:8080/lab/status/503
```

No Windows, digite curl.exe, por exemplo:

```powershell
curl.exe -i http://127.0.0.1:8080/lab/status/503
```

As cinco classes em resumo:

```text
Class  Meaning        What the client should do
1xx    Informational  Wait for the final response
2xx    Success        Use the response
3xx    Redirection    Look at Location or reuse a cached copy
4xx    Client error   Fix the request (429: wait, then repeat)
5xx    Server error   Retry later only if the request is safe to repeat
```

## Resultados esperados

A primeira requisição devolve HTTP/1.1 200 OK com `{"code":200,"reason":"OK"}`. A segunda devolve HTTP/1.1 404 Not Found com um corpo de problem details. A terceira devolve:

```text
HTTP/1.1 503 Service Unavailable
Server: InventoryPracticeAPI/0.5.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 112
Cache-Control: no-store
Retry-After: 30

{"detail":"The lab simulated this status code.","status":503,"title":"Service Unavailable","type":"about:blank"}
```

## Erros comuns

Testar a frase em vez do número. Tratar todo código diferente de 200 como falha: 201 e 204 são sucessos. Tratar 4xx e 5xx do mesmo jeito: só algumas respostas 5xx valem nova tentativa, enquanto a maioria das respostas 4xx exige mudar a requisição; 429 pede para esperar e enviar a mesma requisição de novo. Esperar que o curl falhe em 404 ou 503: sem opções extras ele considera sucesso qualquer resposta HTTP.

## Segurança

O lab só devolve respostas prontas; nada quebra no servidor quando você pede 500 ou 503.

## Atividade guiada

Peça /lab/status/201, /lab/status/308 e /lab/status/422 e escreva a classe e a ação esperada do cliente para cada um. Depois peça /lab/status/418 e explique por que o lab responde 404.

## Resumo

O primeiro dígito do código de status é a classe; clientes decidem pelo número e tratam códigos desconhecidos como o x00 da classe.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: 2xx Sucesso](../success-codes/README.pt-BR.md)
