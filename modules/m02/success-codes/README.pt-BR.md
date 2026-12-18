# 2xx Sucesso

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escolher entre 200, 201, 202 e 204 para respostas de sucesso

## Pré-requisitos

[Classes de status code](../status-code-classes/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais. O recurso /lab/status existe só para prática: ele responde com o código de status do caminho.

## Conceitos

200 OK devolve a representação pedida ou o resultado de uma ação. 201 Created informa um novo recurso; o cabeçalho Location aponta para ele. 202 Accepted significa que a requisição foi enfileirada e será processada depois, então o cliente precisa consultar de novo. 204 No Content significa sucesso sem nada a devolver.

Escolha o código mais específico: uma criação que responde 200 esconde a nova URL, e um 200 com corpo vazio é menos claro que um 204.

## Exemplos

Ler, criar, aceitar e excluir (no Windows use curl.exe e envie o JSON de um arquivo, como na lição de POST):

```bash
curl -i http://127.0.0.1:8080/products/1
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl -i http://127.0.0.1:8080/lab/status/202
curl -i -X DELETE http://127.0.0.1:8080/products/7
```

```powershell
curl.exe -i -H "Content-Type: application/json" --data-binary "@product.json" http://127.0.0.1:8080/products
```

## Resultados esperados

O GET devolve 200 com o produto 1. O POST devolve:

```text
HTTP/1.1 201 Created
Server: InventoryPracticeAPI/0.4.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 98
Cache-Control: no-store
Location: /products/7

{"category":"tools","id":7,"name":"Cable crimper","priceCents":2990,"quantity":25,"sku":"TOL-003"}
```

O lab devolve HTTP/1.1 202 Accepted com `{"code":202,"reason":"Accepted"}`, e o DELETE devolve HTTP/1.1 204 No Content sem corpo e sem Content-Length.

## Erros comuns

Ignorar o Location depois de um 201 e adivinhar a nova URL. Tratar 202 como concluído: o trabalho ainda pode falhar depois. Esperar corpo de um 204. Devolver 200 com uma mensagem de erro dentro do corpo, o que esconde falhas de todo cliente que confere o status.

## Segurança

O POST e o DELETE mudam apenas dados na memória, restaurados quando você reinicia a Practice API.

## Atividade guiada

Reinicie o servidor, crie um produto com um sku novo e siga o Location com GET. Depois exclua-o, repita o GET e explique o 404.

## Resumo

200 devolve conteúdo, 201 cria e aponta com Location, 202 aceita para depois, 204 dá certo sem corpo.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Classes de status code](../status-code-classes/README.pt-BR.md) · [Próxima: 3xx Redirecionamento](../redirects/README.pt-BR.md)
