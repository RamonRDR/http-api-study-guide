# Content types e negociação

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar Content-Type e Accept para declarar e negociar representações

## Pré-requisitos

[Codificação de caracteres e UTF-8](../encoding-utf8/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais. O recurso /lab/echo existe só para prática: ele informa como o servidor interpretou o corpo enviado e não muda nada.

## Conceitos

O Content-Type descreve o corpo realmente enviado, em uma requisição ou resposta. O Accept lista os media types que o cliente aceita receber, com peso opcional q de 0 a 1; q=0 quer dizer nunca. A faixa correspondente mais específica decide: application/json vence application/* e */*.

Quando o servidor não consegue enviar nada que o cliente aceite, ele responde 406 Not Acceptable. Quando não consegue ler o corpo que o cliente enviou, responde 415 Unsupported Media Type. Esta API serve produtos como application/json e o schema de produto como application/schema+json, e confere o Accept em GET e HEAD.

Sem cabeçalho Accept, qualquer tipo é aceitável. O curl envia Accept: */* por padrão.

## Exemplos

Peça JSON, CSV, HTML com um curinga de baixa prioridade e o schema com e sem um tipo compatível:

```bash
curl -i -H 'Accept: application/json' http://127.0.0.1:8080/products/1
curl -i -H 'Accept: text/csv' http://127.0.0.1:8080/products/1
curl -i -H 'Accept: text/html, */*;q=0.1' http://127.0.0.1:8080/products/1
curl -i http://127.0.0.1:8080/schemas/product
curl -i -H 'Accept: application/json' http://127.0.0.1:8080/schemas/product
```

No Windows, digite curl.exe, por exemplo:

```powershell
curl.exe -i -H "Accept: text/csv" http://127.0.0.1:8080/products/1
```

## Resultados esperados

A primeira e a terceira requisições devolvem o produto 1 como application/json; o curinga com q=0.1 ainda corresponde. A requisição de CSV devolve:

```text
HTTP/1.1 406 Not Acceptable
Server: InventoryPracticeAPI/0.6.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 124
Cache-Control: no-store

{"detail":"This resource is only available as application/json.","status":406,"title":"Not Acceptable","type":"about:blank"}
```

A requisição do schema devolve HTTP/1.1 200 OK com Content-Type: application/schema+json, e pedir o schema como application/json devolve 406 com `{"detail":"This resource is only available as application/schema+json.","status":406,"title":"Not Acceptable","type":"about:blank"}`.

## Erros comuns

Confundir Content-Type com Accept. Responder 415 quando o problema é o Accept, ou 406 quando é o corpo. Enviar Accept: application/json para um endpoint cuja representação tem outro tipo. Ignorar q=0.

## Segurança

A negociação só escolhe uma representação; ela nunca concede acesso. Não conte com o Accept para esconder dados de um cliente.

## Atividade guiada

Preveja o status de Accept: application/*;q=0, */* em /products/1 e depois confira. Escreva o cabeçalho Accept que um cliente enviaria se preferisse application/json, mas também aceitasse qualquer outra coisa.

## Resumo

O Content-Type descreve o que é enviado, o Accept o que é desejado; 406 quer dizer nenhuma representação aceitável, 415 quer dizer corpo ilegível.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Codificação de caracteres e UTF-8](../encoding-utf8/README.pt-BR.md) · [Próxima: Formulários e uploads multipart](../forms-and-multipart/README.pt-BR.md)
