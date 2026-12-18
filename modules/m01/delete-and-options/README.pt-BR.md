# DELETE e OPTIONS

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Remover um recurso com DELETE e descobrir os métodos permitidos com OPTIONS

## Pré-requisitos

[PUT e PATCH](../put-and-patch/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais.

## Conceitos

O DELETE pede ao servidor que remova o recurso de destino. Um sucesso costuma devolver 204 No Content. O DELETE é idempotente: depois do primeiro sucesso o recurso não existe mais, então repetir a requisição deixa o mesmo estado, mesmo que esta API responda a repetição com 404.

O OPTIONS pergunta quais métodos um recurso suporta. A resposta os lista no cabeçalho Allow. O mesmo cabeçalho aparece em uma resposta 405 Method Not Allowed, então o cliente sempre consegue descobrir o que pode fazer.

## Exemplos

Descubra, exclua duas vezes e tente um método que a coleção não permite (curl.exe no Windows):

```bash
curl -i -X OPTIONS http://127.0.0.1:8080/products/6
curl -i -X DELETE http://127.0.0.1:8080/products/6
curl -i -X DELETE http://127.0.0.1:8080/products/6
curl -i -X DELETE http://127.0.0.1:8080/products
```

## Resultados esperados

A requisição OPTIONS devolve:

```text
HTTP/1.1 204 No Content
Server: InventoryPracticeAPI/0.3.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Cache-Control: no-store
Allow: GET, HEAD, PUT, PATCH, DELETE, OPTIONS
```

O primeiro DELETE devolve HTTP/1.1 204 No Content sem corpo. O segundo devolve HTTP/1.1 404 Not Found com `{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}`. O DELETE na coleção devolve HTTP/1.1 405 Method Not Allowed com o cabeçalho Allow: GET, HEAD, POST, OPTIONS e `{"detail":"This resource does not support DELETE.","status":405,"title":"Method Not Allowed","type":"about:blank"}`.

## Erros comuns

Ler o 404 de um DELETE repetido como falha de idempotência: o estado é o mesmo, só a resposta muda. Esperar corpo de um 204. Enviar DELETE para a coleção para apagar tudo. Adivinhar os métodos permitidos em vez de perguntar com OPTIONS ou ler o Allow.

## Segurança

O DELETE é destrutivo. A Practice API restaura os produtos excluídos quando você a reinicia, mas em sistemas reais uma exclusão pode ser permanente: confirme o id exato antes.

## Atividade guiada

Reinicie o servidor, exclua o produto 3 e peça GET /products para contar os itens restantes. Depois envie OPTIONS para /health e compare o cabeçalho Allow com o de /products/1.

## Resumo

O DELETE remove um recurso e é idempotente; o OPTIONS e o cabeçalho Allow dizem ao cliente quais métodos um recurso suporta.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: PUT e PATCH](../put-and-patch/README.pt-BR.md) · [Próxima: Métodos seguros, idempotentes e cacheáveis](../safe-idempotent-cacheable/README.pt-BR.md)
