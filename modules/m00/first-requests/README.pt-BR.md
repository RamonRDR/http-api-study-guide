# Suas primeiras requisições com curl

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Enviar requisições GET com curl e ler status, cabeçalhos e corpo de cada resposta

## Pré-requisitos

[Executando a Inventory Practice API](../practice-api-setup/README.pt-BR.md), com o servidor rodando na porta 8080.

## Conceitos

Sem opções, o curl envia uma requisição GET e imprime apenas o corpo da resposta. A opção -i (include) imprime também a linha de status e os cabeçalhos da resposta antes do corpo.

A Practice API tem três recursos: /health, a coleção /products e um produto por id em /products/. A resposta de uma coleção embrulha os itens em um objeto com uma contagem. Um produto que não existe retorna status 404 com um corpo de problem details, um formato JSON padrão para erros.

## Exemplos

Quatro requisições no macOS ou no Linux:

```bash
curl http://127.0.0.1:8080/health
curl http://127.0.0.1:8080/products
curl -i http://127.0.0.1:8080/products/1
curl -i http://127.0.0.1:8080/products/999
```

No Windows, digite curl.exe em vez de curl, por exemplo:

```powershell
curl.exe http://127.0.0.1:8080/health
curl.exe -i http://127.0.0.1:8080/products/1
```

## Resultados esperados

O primeiro comando imprime `{"apiVersion":"0.1.0","status":"ok"}`. O segundo imprime uma linha de JSON que começa assim, com seis produtos e uma contagem de 6:

```text
{"count":6,"items":[{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"},...]}
```

O terceiro imprime a linha de status HTTP/1.1 200 OK, cabeçalhos como Content-Type: application/json e Content-Length: 102, uma linha vazia e o corpo `{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"}`. O quarto imprime HTTP/1.1 404 Not Found, Content-Type: application/problem+json e o corpo `{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}`.

## Erros comuns

Connection refused ou Failed to connect: o servidor não está rodando ou usa outra porta. Esperar que um 404 faça o curl falhar: o curl considera sucesso qualquer resposta HTTP, então leia a linha de status com -i. Digitar uma barra no final ou um caminho com erro como /product/1: a API responde 404 para caminhos que não conhece.

## Segurança

Requisições GET apenas leem dados, então você pode repeti-las quantas vezes quiser. As quatro requisições ficam em 127.0.0.1.

## Atividade guiada

Peça os produtos 3 e 4 com -i. Qual produto tem zero unidades em estoque? Depois peça /products/0 e /products/abc e compare os códigos de status e as mensagens de detail com o 404 acima.

## Resumo

O curl envia GET por padrão e imprime o corpo; -i acrescenta a linha de status e os cabeçalhos, que dizem se a requisição deu certo.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Executando a Inventory Practice API](../practice-api-setup/README.pt-BR.md) · [Próxima: Lendo uma troca HTTP crua](../reading-an-exchange/README.pt-BR.md)
