# Estrutura de uma mensagem HTTP

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Distinguir linha inicial, seção de cabeçalhos e corpo em requisições e respostas

## Pré-requisitos

[Lendo uma troca HTTP crua](../../m00/reading-an-exchange/README.pt-BR.md), com a Practice API rodando na porta 8080. Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais.

## Conceitos

Toda mensagem HTTP/1.1 tem as mesmas três partes. A linha inicial vem primeiro: uma linha de requisição (método, alvo e versão, como GET /products/3 HTTP/1.1) na requisição, ou uma linha de status (versão, código de status e frase, como HTTP/1.1 200 OK) na resposta.

Em seguida vem a seção de cabeçalhos: um campo por linha, no formato Nome: valor, terminando com uma linha vazia. A linha vazia é obrigatória, porque diz a quem recebe onde os cabeçalhos terminam.

Por último vem um corpo opcional. Requisições que enviam dados, como POST, têm um; requisições GET geralmente não. No fio as linhas terminam com retorno de carro e quebra de linha, o que o curl esconde de você.

## Exemplos

Peça um produto com uma transcrição verbosa (curl.exe no Windows):

```bash
curl -v http://127.0.0.1:8080/products/3
```

Uma requisição com corpo, como ela trafega no fio quando você cria um produto na lição sobre POST:

```http
POST /products HTTP/1.1
Host: 127.0.0.1:8080
Content-Type: application/json
Content-Length: 91

{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}
```

## Resultados esperados

A transcrição mostra a linha de requisição GET /products/3 HTTP/1.1, três cabeçalhos de requisição e uma linha vazia, depois a linha de status, cinco cabeçalhos de resposta, uma linha vazia e o corpo:

```text
*   Trying 127.0.0.1:8080...
* Connected to 127.0.0.1 (127.0.0.1) port 8080
> GET /products/3 HTTP/1.1
> Host: 127.0.0.1:8080
> User-Agent: curl/8.5.0
> Accept: */*
>
< HTTP/1.1 200 OK
< Server: InventoryPracticeAPI/0.8.0
< Date: Fri, 18 Dec 2026 12:00:00 GMT
< Content-Type: application/json
< Content-Length: 104
< Cache-Control: no-store
<
{"category":"storage","id":3,"name":"Storage box small","priceCents":890,"quantity":300,"sku":"STO-001"}
```

Na mensagem POST, a linha de requisição, dois cabeçalhos e a linha vazia são seguidos de um corpo de exatamente 91 bytes, o valor de Content-Length.

## Erros comuns

Esquecer a linha vazia entre cabeçalhos e corpo ao escrever uma mensagem crua à mão. Colocar um espaço antes dos dois-pontos no nome de um cabeçalho. Esperar que uma requisição GET leve corpo. Ler os marcadores do curl (asterisco, sinais de maior e menor) como parte da mensagem.

## Segurança

Ler mensagens é inofensivo. Requisições cruas digitadas à mão vão somente para 127.0.0.1, nunca para um serviço real.

## Atividade guiada

Rode curl -v para /products/5 e classifique cada linha da transcrição como linha inicial, cabeçalho, linha vazia ou corpo. Depois escreva à mão a linha de requisição e os cabeçalhos que um GET para /products?category=tools enviaria.

## Resumo

Uma mensagem HTTP é uma linha inicial, campos de cabeçalho, uma linha vazia e um corpo opcional, nessa ordem.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Campos de cabeçalho](../headers/README.pt-BR.md)
