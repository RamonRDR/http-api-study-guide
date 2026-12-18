# Anatomia de uma URL

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Identificar esquema, host, porta, caminho, query e fragmento de uma URL

## Pré-requisitos

[Clientes, servidores e o ciclo requisição–resposta](../clients-and-servers/README.pt-BR.md).

## Conceitos

Uma URL (Uniform Resource Locator) diz ao cliente onde um recurso está e como chegar até ele. Suas partes, em ordem, são o esquema (http ou https), o host (um nome ou endereço IP), uma porta opcional, o caminho, uma query opcional que começa com ? e um fragmento opcional que começa com #.

Quando a porta é omitida, o esquema decide: 80 para http e 443 para https. A query é uma lista de pares nome=valor separados por &. O fragmento nunca sai do cliente: navegadores o usam para pular dentro de uma página e ele não é enviado na requisição.

Alguns caracteres têm significado especial em uma URL. Espaços e caracteres reservados dentro de um valor são codificados com porcentagem, então um espaço vira %20.

## Exemplos

Uma URL da Practice API, com todas as partes presentes:

```text
http://127.0.0.1:8080/products/1?view=summary#price
```

## Resultados esperados

Esquema `http`, host `127.0.0.1`, porta `8080`, caminho `/products/1`, query `view=summary` e fragmento `price`. A linha de requisição que o curl envia para essa URL é GET /products/1?view=summary HTTP/1.1, com o cabeçalho Host: 127.0.0.1:8080; o fragmento não faz parte dela.

## Erros comuns

Esquecer o esquema, e a ferramenta não sabe como conectar. Escrever uma porta diferente da do servidor. Colocar espaços ou caracteres especiais sem codificação em um valor da query. Esperar que o servidor veja o fragmento.

## Segurança

Leia uma URL antes de abri-la: o host decide qual computador recebe sua requisição. Neste guia o host é sempre 127.0.0.1 ou localhost, o seu próprio computador.

## Atividade guiada

Separe a URL http://localhost:8080/products?category=tools em suas partes. Quais partes estão ausentes, e qual porta seria usada se :8080 fosse removido?

## Resumo

Uma URL é esquema, host, porta opcional, caminho, query opcional e fragmento opcional; o fragmento fica no cliente.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Clientes, servidores e o ciclo requisição–resposta](../clients-and-servers/README.pt-BR.md) · [Próxima: DNS, TCP e TLS em visão geral](../dns-tcp-tls-overview/README.pt-BR.md)
