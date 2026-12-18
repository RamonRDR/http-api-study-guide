# POST

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Criar um recurso com POST e ler o Location do resultado

## Pré-requisitos

[GET e HEAD](../get-and-head/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais.

## Conceitos

O POST pede ao servidor que processe o corpo enviado de acordo com o recurso de destino. Enviar um documento JSON para uma coleção como /products geralmente cria um novo membro.

Uma criação bem-sucedida responde 201 Created, um cabeçalho Location com a URL do novo recurso e, muitas vezes, a representação criada. O servidor atribui o id; o cliente não o escolhe.

O POST não é seguro nem idempotente: enviar a mesma requisição duas vezes pode criar dois recursos ou, como aqui, falhar na segunda vez porque o sku precisa ser único.

## Exemplos

Crie um produto, leia-o de volta e repita a criação (macOS e Linux; o curl envia POST por causa do -d):

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl http://127.0.0.1:8080/products/7
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

No Windows, o Windows PowerShell 5.1 pode remover as aspas duplas de dentro de um argumento JSON, então salve o corpo em um arquivo chamado product.json com exatamente este conteúdo:

```text
{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}
```

e envie-o com --data-binary:

```powershell
curl.exe -i -H "Content-Type: application/json" --data-binary "@product.json" http://127.0.0.1:8080/products
```

## Resultados esperados

A primeira requisição cria o produto 7:

```text
HTTP/1.1 201 Created
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 98
Cache-Control: no-store
Location: /products/7

{"category":"tools","id":7,"name":"Cable crimper","priceCents":2990,"quantity":25,"sku":"TOL-003"}
```

O GET de /products/7 imprime o mesmo JSON. O POST repetido devolve HTTP/1.1 409 Conflict com o corpo `{"detail":"A product with this sku already exists.","status":409,"title":"Conflict","type":"about:blank"}`.

## Erros comuns

Esquecer -H 'Content-Type: application/json': o curl então envia application/x-www-form-urlencoded e a API responde 415 Unsupported Media Type. JSON inválido, como aspas simples dentro do corpo, devolve 400. Um campo ausente ou errado devolve 422 com o primeiro problema em detail. Enviar um id no corpo: o servidor atribui os ids e rejeita campos desconhecidos.

## Segurança

O POST muda o estado do servidor. Aqui a mudança vive só na memória e desaparece quando você reinicia a Practice API; com serviços reais, confira a URL de destino antes de enviar.

## Atividade guiada

Reinicie o servidor e crie um produto com o sku TOL-004 na categoria tools. Leia o cabeçalho Location e peça essa URL. Depois envie o mesmo corpo com a categoria food e explique a resposta 422.

## Resumo

O POST envia um corpo para o servidor processar; criar um recurso devolve 201 Created com um cabeçalho Location, e repeti-lo não é seguro.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: GET e HEAD](../get-and-head/README.pt-BR.md) · [Próxima: PUT e PATCH](../put-and-patch/README.pt-BR.md)
