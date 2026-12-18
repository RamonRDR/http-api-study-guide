# O que são HTTP e APIs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar o que são HTTP e API e como uma API web usa o HTTP para trocar dados

## Pré-requisitos

Nenhum. Esta é a primeira lição do guia; você só precisa de um editor de texto ou de um navegador para lê-la.

## Conceitos

HTTP (Hypertext Transfer Protocol) é um protocolo textual de requisição e resposta. Um cliente envia uma mensagem de requisição que indica um método e um alvo; o servidor responde com uma mensagem de resposta que traz um código de status de três dígitos, campos de cabeçalho e, muitas vezes, um corpo.

Uma API (interface de programação de aplicações) é um contrato que permite a um programa usar outro. Uma API web publica esse contrato sobre HTTP: cada recurso tem uma URL, cada operação usa um método como GET e os dados trafegam em um formato como JSON.

O HTTP não guarda estado: cada requisição leva tudo de que o servidor precisa para respondê-la. As mesmas mensagens funcionam a partir de um navegador, do curl, de um script ou de outro servidor, e é por isso que o HTTP é a língua comum das APIs web.

## Exemplos

A troca abaixo é o que um cliente e a Inventory Practice API deste guia enviam um ao outro quando o cliente pede o produto 1. Você vai reproduzi-la na lição Suas primeiras requisições com curl.

```http
GET /products/1 HTTP/1.1
Host: 127.0.0.1:8080
Accept: */*

HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 102
Cache-Control: no-store

{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"}
```

## Resultados esperados

Leia a troca de cima para baixo: a linha de requisição GET /products/1 HTTP/1.1, o cabeçalho Host e uma linha vazia encerram a requisição. A resposta começa com a linha de status HTTP/1.1 200 OK, depois vêm os cabeçalhos, uma linha vazia e um corpo JSON que descreve o USB-C cable 1 m com 120 unidades em estoque.

## Erros comuns

Achar que HTTP e navegador são a mesma coisa: o navegador é só um dos clientes HTTP. Achar que toda API é uma API web: bibliotecas e sistemas operacionais também têm APIs que nunca usam HTTP. Tratar o HTTP como linguagem de programação: ele é um formato de mensagem e um conjunto de regras, não código.

## Segurança

Esta lição apenas lê texto. Em todo o guia, cada requisição vai para a Practice API local no endereço de loopback 127.0.0.1, com dados fictícios; você nunca precisa de conta real, token ou serviço de terceiros.

## Atividade guiada

Escreva, com suas palavras, as cinco partes da resposta acima: linha de status, cabeçalhos, linha vazia, corpo e os campos do JSON. Depois cite dois programas que você usa todo dia e que provavelmente conversam com uma API web.

## Resumo

O HTTP é um protocolo de requisição e resposta sem estado; uma API web é um contrato publicado sobre HTTP com URLs, métodos, códigos de status e formatos de dados.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Clientes, servidores e o ciclo requisição–resposta](../clients-and-servers/README.pt-BR.md)
