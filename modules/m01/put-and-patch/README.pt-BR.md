# PUT e PATCH

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escolher entre substituição completa com PUT e atualização parcial com PATCH

## Pré-requisitos

[POST](../post/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais.

## Conceitos

O PUT substitui a representação inteira de um recurso pelo corpo enviado. Todos os campos precisam estar presentes; um campo omitido não é mantido, por isso esta API rejeita corpos de PUT incompletos com 422. Enviar o mesmo PUT duas vezes deixa o mesmo estado, então o PUT é idempotente.

O PATCH muda apenas os campos enviados. Com JSON Merge Patch (media type application/merge-patch+json), o corpo lista os campos a mudar e seus novos valores. Esta API também aceita application/json no PATCH, rejeita valores null e nunca cria um recurso com PUT ou PATCH.

Escolha PUT quando o cliente tem a representação completa, e PATCH para uma mudança pequena que não deve sobrescrever campos que outra pessoa possa ter alterado.

## Exemplos

Substitua o produto 4, mude só o preço e depois tente um PUT com um campo (macOS e Linux; no Windows coloque cada corpo em um arquivo, como na lição de POST):

```bash
curl -i -X PUT -H 'Content-Type: application/json' -d '{"sku":"STO-002","name":"Storage box large","category":"storage","priceCents":1590,"quantity":40}' http://127.0.0.1:8080/products/4
curl -i -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"priceCents":1490}' http://127.0.0.1:8080/products/4
curl -i -X PUT -H 'Content-Type: application/json' -d '{"quantity":40}' http://127.0.0.1:8080/products/4
```

## Resultados esperados

O PUT devolve 200 com o produto substituído, agora com 40 unidades: `{"category":"storage","id":4,"name":"Storage box large","priceCents":1590,"quantity":40,"sku":"STO-002"}`. O PATCH devolve 200 e mantém todos os campos exceto o preço: `{"category":"storage","id":4,"name":"Storage box large","priceCents":1490,"quantity":40,"sku":"STO-002"}`. O PUT incompleto devolve HTTP/1.1 422 Unprocessable Content com `{"detail":"Missing field: sku.","status":422,"title":"Unprocessable Content","type":"about:blank"}`.

## Erros comuns

Enviar um corpo parcial com PUT e esperar que os outros campos continuem. Usar PATCH com Content-Type text/plain, que devolve 415. Enviar null em um merge patch para limpar um campo: esta API rejeita com 422. Supor que todo PATCH é idempotente: um patch que diz some 5 não seria, enquanto um merge patch que define um valor é.

## Segurança

PUT e PATCH sobrescrevem dados. Na Practice API a mudança dura até o próximo reinício; em sistemas reais, leia o recurso antes e envie somente o que pretende mudar.

## Atividade guiada

Reinicie o servidor. Use PATCH para definir a quantidade do produto 1 como 100 e confirme com GET. Depois use PUT para restaurar todos os campos do produto 1 aos valores originais das lições do M00.

## Resumo

O PUT substitui o recurso inteiro e é idempotente; o PATCH muda apenas os campos enviados.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: POST](../post/README.pt-BR.md) · [Próxima: DELETE e OPTIONS](../delete-and-options/README.pt-BR.md)
