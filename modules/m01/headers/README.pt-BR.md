# Campos de cabeçalho

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ler e enviar campos comuns de cabeçalho de requisição e de resposta

## Pré-requisitos

[Estrutura de uma mensagem HTTP](../message-structure/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais.

## Conceitos

Os campos de cabeçalho levam metadados sobre a mensagem. Os nomes não diferenciam maiúsculas, então accept e Accept são o mesmo campo; os valores diferenciam, a não ser que o campo defina outra coisa.

Cabeçalhos de requisição comuns: Host (obrigatório no HTTP/1.1, acrescentado pelo curl), User-Agent (o software cliente), Accept (os media types que o cliente quer) e Content-Type (o media type do corpo da requisição). Cabeçalhos de resposta comuns: Content-Type, Content-Length, Cache-Control, Date, Server, Location e Allow.

No curl, -H acrescenta ou substitui um cabeçalho de requisição. O servidor ignora os cabeçalhos que não usa, por isso nomes personalizados são seguros de enviar, mas não fazem nada a menos que o servidor os leia.

## Exemplos

Envie um cabeçalho Accept e um User-Agent personalizado:

```bash
curl -i -H 'Accept: application/json' http://127.0.0.1:8080/products/5
curl -i -H 'User-Agent: inventory-lesson/1.0' http://127.0.0.1:8080/health
```

No Windows, digite curl.exe e use aspas duplas, por exemplo:

```powershell
curl.exe -i -H "Accept: application/json" http://127.0.0.1:8080/products/5
curl.exe -i -H "User-Agent: inventory-lesson/1.0" http://127.0.0.1:8080/health
```

## Resultados esperados

As duas requisições dão certo com 200. A primeira devolve o produto 5 com estes cabeçalhos de resposta e corpo:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.4.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 100
Cache-Control: no-store

{"category":"tools","id":5,"name":"Screwdriver set","priceCents":3990,"quantity":18,"sku":"TOL-001"}
```

A segunda devolve `{"apiVersion":"0.4.0","status":"ok"}` com Content-Length: 36. O User-Agent personalizado não muda a resposta; ele só apareceria no log do servidor.

## Erros comuns

Esquecer os dois-pontos no -H, como em -H 'Accept application/json', que o curl rejeita ou envia como campo malformado. Repetir um cabeçalho que deveria aparecer uma vez. Enviar Content-Type em uma requisição sem corpo e esperar que faça diferença. Confundir Accept (o que você quer receber) com Content-Type (o que você envia).

## Segurança

Cabeçalhos podem levar segredos, como tokens de Authorization e cookies. Nunca cole valores reais em comandos que vão parar no histórico do shell ou em transcrições compartilhadas; neste guia todos os cabeçalhos são fictícios.

## Atividade guiada

Envie GET /products/1 com -H 'Accept: text/html' e compare a resposta com a de Accept: application/json. Esta API negocia formatos? Depois liste os cabeçalhos de resposta de /products/1 e escreva o que cada um diz ao cliente.

## Resumo

Campos de cabeçalho são pares Nome: valor de metadados que não diferenciam maiúsculas no nome; -H define cabeçalhos de requisição e o servidor decide quais usa.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Estrutura de uma mensagem HTTP](../message-structure/README.pt-BR.md) · [Próxima: Corpo da mensagem e Content-Length](../message-body/README.pt-BR.md)
