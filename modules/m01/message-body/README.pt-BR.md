# Corpo da mensagem e Content-Length

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar como o corpo é delimitado e quando uma mensagem não tem corpo

## Pré-requisitos

[Campos de cabeçalho](../headers/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais.

## Conceitos

Quem recebe precisa saber onde o corpo termina. No HTTP/1.1 o jeito usual é o Content-Length, o tamanho exato do corpo em bytes (não em caracteres: uma letra acentuada em UTF-8 ocupa dois bytes). O outro jeito é Transfer-Encoding: chunked, que envia o corpo em pedaços de tamanho anunciado.

Algumas mensagens nunca têm corpo: respostas a HEAD, respostas com status 204 No Content ou 304 Not Modified e a maioria das requisições GET e DELETE. Uma resposta com status 204 não envia corpo nem Content-Length.

A Practice API só lê corpos de requisição com um único Content-Length válido de até 1 MiB; um corpo chunked ou quebrado é recusado e a conexão é fechada.

## Exemplos

Compare uma resposta com corpo e outra sem (curl.exe no Windows):

```bash
curl -i http://127.0.0.1:8080/products/4
curl -i -X OPTIONS http://127.0.0.1:8080/products
```

## Resultados esperados

A primeira resposta anuncia o tamanho do corpo:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.6.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 103
Cache-Control: no-store

{"category":"storage","id":4,"name":"Storage box large","priceCents":1590,"quantity":0,"sku":"STO-002"}
```

A resposta ao OPTIONS tem status 204, um cabeçalho Allow e nenhum corpo, então também não tem Content-Type nem Content-Length:

```text
HTTP/1.1 204 No Content
Server: InventoryPracticeAPI/0.6.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Cache-Control: no-store
Allow: GET, HEAD, POST, OPTIONS
```

## Erros comuns

Contar caracteres em vez de bytes ao definir o Content-Length à mão. Enviar um Content-Length que não corresponde ao corpo, o que faz quem recebe esperar ou cortar a mensagem. Esperar corpo em uma resposta 204 ou HEAD. Tratar corpo vazio como erro.

## Segurança

Um Content-Length errado pode dessincronizar uma conexão, então deixe o curl calculá-lo. A Practice API fecha a conexão quando um corpo não pode ser lido com segurança.

## Atividade guiada

Meça o corpo de /products/4 com curl -s e um contador de bytes (wc -c no macOS e no Linux) e compare o número com o Content-Length. Depois rode curl -i -X OPTIONS contra /products/1 e liste o que falta em comparação com uma resposta GET.

## Resumo

O Content-Length delimita o corpo em bytes; respostas a HEAD, 204 e 304 não têm corpo.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Campos de cabeçalho](../headers/README.pt-BR.md) · [Próxima: GET e HEAD](../get-and-head/README.pt-BR.md)
