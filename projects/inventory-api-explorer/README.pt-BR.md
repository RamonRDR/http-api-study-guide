# Inventory API Explorer

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explorar e documentar a Inventory Practice API com requisições curl e respostas registradas

## Pré-requisitos

[Query strings e parâmetros](../../modules/m01/query-strings/README.pt-BR.md) e [Sintaxe e tipos do JSON](../../modules/m03/json-syntax/README.pt-BR.md).

Inicie uma Practice API nova (python practice-api/inventory_api.py) antes da validação: os comandos supõem os dados originais e contadores ainda não usados, e rodam na ordem mostrada. No Windows, digite curl.exe; os comandos foram escritos para bash, então use Git Bash ou WSL com o Windows PowerShell 5.1.

## Cenário

Uma nova colega entra no time de estoque na semana que vem e nunca usou a API. Você vai explorar a Practice API local com curl e escrever anotações da API que ela consiga seguir sem perguntar: o que cada requisição faz, o que devolve e o que pode dar errado.

## Instruções

Crie um arquivo api-notes.md fora do repositório. Para cada requisição da lista de validação, registre o comando exato, o status code, o media type e uma frase sobre o significado da resposta.

Acrescente uma seção curta por recurso (/health e /products) listando os parâmetros de query (category, q, sort, limit), com um exemplo de cada, e explique como q=box large é codificado na URL.

Termine com uma seção sobre erros: mostre o corpo de problem details do produto inexistente e explique qual campo o cliente deve ler primeiro.

## Resultados esperados

Suas anotações devem conter sete requisições com estes resultados; a lista de produtos tem seis produtos e a página ordenada começa pelo mais caro:

```text
Passo  Status   Media type
1      200      application/json
2      200      application/json
3      200      application/json
4      200      application/json
5      200      application/json
6      200      application/json
7      404      application/problem+json
```

O health check devolve `{"apiVersion":"0.8.0","status":"ok"}`, o produto 3 devolve `{"category":"storage","id":3,"name":"Storage box small","priceCents":890,"quantity":300,"sku":"STO-001"}` e o produto inexistente devolve `{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}`.

## Validação

Rode estes comandos e compare cada status e media type com a tabela de Resultados esperados. Qualquer diferença indica que suas anotações ou seu ambiente precisam de uma segunda olhada; reinicie o servidor e rode tudo de novo desde o início.

```bash
curl -i http://127.0.0.1:8080/health
curl -i http://127.0.0.1:8080/products
curl -i http://127.0.0.1:8080/products/3
curl 'http://127.0.0.1:8080/products?category=storage'
curl -G --data-urlencode 'q=box large' http://127.0.0.1:8080/products
curl -i 'http://127.0.0.1:8080/products?sort=-priceCents&limit=2'
curl -i http://127.0.0.1:8080/products/99
```

Quando terminar, compare seu trabalho com a [solução de referência](solution/README.pt-BR.md).

## Rubrica

Pontue cada critério como 0 (ausente), 1 (parcial) ou 2 (completo); 8 ou mais de 10 é aprovado.

- Toda requisição está registrada com comando exato, status e media type.
- Cada parâmetro de query é explicado com um exemplo que funciona, incluindo a codificação de q na URL.
- O corpo de problem details aparece e seus campos são explicados.
- As anotações estão em uma ordem que uma colega consegue seguir do início ao fim sem ajuda.
- As anotações contêm apenas dados fictícios e URLs locais.

## Segurança

Trabalhe somente com a Practice API local em 127.0.0.1 e seus dados fictícios. Não aponte estes comandos para serviços reais e não cole credenciais reais nas suas anotações.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Próxima: HTTP Message Inspector](../http-message-inspector/README.pt-BR.md)
