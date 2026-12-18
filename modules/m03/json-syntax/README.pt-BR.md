# Sintaxe e tipos do JSON

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escrever JSON válido e reconhecer seus seis tipos de valor

## Pré-requisitos

[Corpo da mensagem e Content-Length](../../m01/message-body/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais. O recurso /lab/echo existe só para prática: ele informa como o servidor interpretou o corpo enviado e não muda nada.

## Conceitos

O JSON (RFC 8259) tem seis tipos de valor: objeto, array, string, número, booleano e null. Objetos guardam pares de nome e valor entre chaves, arrays guardam valores ordenados entre colchetes, strings usam aspas duplas, e true, false e null são palavras minúsculas.

O JSON é mais rígido que o JavaScript: sem comentários, sem vírgula final, sem aspas simples, sem zeros à esquerda, sem NaN ou Infinity. Os nomes de um objeto devem ser únicos; esta API rejeita duplicados, porque os parsers discordam sobre qual valor vence.

## Exemplos

Leia um produto, ecoe um documento com todos os tipos e envie dois documentos inválidos. No Windows, digite curl.exe e envie corpos JSON de um arquivo salvo em UTF-8, como na lição de POST; o Windows PowerShell 5.1 pode remover as aspas internas de argumentos -d.

```bash
curl -i http://127.0.0.1:8080/products/1
curl -i -H 'Content-Type: application/json' -d '{"text":"USB-C","count":2,"price":12.9,"active":true,"tags":["cable","usb"],"note":null}' http://127.0.0.1:8080/lab/echo
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003",}' http://127.0.0.1:8080/lab/echo
curl -i -H 'Content-Type: application/json' -d '{"quantity":1,"quantity":2}' http://127.0.0.1:8080/lab/echo
```

Os seis tipos em resumo:

```text
Type     Example
object   {"sku": "CBL-001"}
array    ["cable", "usb"]
string   "USB-C"
number   2, 12.9, -1, 1.5e3
boolean  true, false
null     null
```

## Resultados esperados

O GET devolve o produto 1, um objeto com valores string e número. O eco devolve o documento interpretado sem mudanças:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 140
Cache-Control: no-store

{"json":{"active":true,"count":2,"note":null,"price":12.9,"tags":["cable","usb"],"text":"USB-C"},"length":88,"mediaType":"application/json"}
```

Aqui length conta os bytes do corpo enviado. Os dois documentos inválidos devolvem HTTP/1.1 400 Bad Request com `{"detail":"Request body is not valid JSON.","status":400,"title":"Bad Request","type":"about:blank"}`.

## Erros comuns

Deixar uma vírgula depois do último membro. Usar aspas simples nos nomes. Escrever True ou None de outra linguagem. Esperar que comentários sejam ignorados. Supor que todo servidor resolve nomes duplicados do mesmo jeito.

## Segurança

O recurso de eco não guarda nada. Nunca cole dados reais de clientes em requisições de prática, nem para um servidor local.

## Atividade guiada

Escreva um documento JSON para um fornecedor fictício com um valor de cada tipo, envie para /lab/echo e confira o membro json ecoado. Depois quebre-o de três jeitos diferentes e confirme que cada resposta é 400.

## Resumo

O JSON tem seis tipos e sintaxe rígida; uma única vírgula final ou um nome duplicado faz esta API responder 400.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Números, datas e null em JSON](../json-pitfalls/README.pt-BR.md)
