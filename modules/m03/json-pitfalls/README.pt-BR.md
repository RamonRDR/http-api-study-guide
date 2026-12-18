# Números, datas e null em JSON

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Evitar armadilhas de precisão, formato de data e null versus ausente em JSON

## Pré-requisitos

[Sintaxe e tipos do JSON](../json-syntax/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais. O recurso /lab/echo existe só para prática: ele informa como o servidor interpretou o corpo enviado e não muda nada.

## Conceitos

O JSON tem um único tipo numérico e não fala nada de inteiros ou precisão. Muitos clientes, inclusive o JavaScript, leem todo número como float de 64 bits, que só é exato até 9007199254740991; identificadores maiores mudam em silêncio. Envie identificadores grandes e valores em dinheiro como strings ou como centavos inteiros, como esta API faz com priceCents.

Números JSON são valores, não grafias: 2.99e3 e 2990.0 significam 2990, e esta API, como o JSON Schema, os aceita como o inteiro 2990 e guarda 2990. Um valor com parte fracionária, como 29.9, não é inteiro, e um número grande demais para um float, como 1e400, é rejeitado como JSON inválido. O JSON não tem tipo de data: envie datas como strings no formato RFC 3339 com deslocamento explícito, como Z para UTC.

Null e ausente são coisas diferentes. Em um JSON Merge Patch, um membro ausente quer dizer deixe como está e null quer dizer remova; um campo obrigatório como quantity não pode ser removido, então o servidor responde 422.

## Exemplos

Um preço com fração, um preço inteiro escrito com expoente, um número grande, uma data, um null e um patch vazio. No Windows, digite curl.exe e envie corpos JSON de um arquivo salvo em UTF-8, como na lição de POST; o Windows PowerShell 5.1 pode remover as aspas internas de argumentos -d.

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":29.9,"quantity":25}' http://127.0.0.1:8080/products
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2.99e3,"quantity":25}' http://127.0.0.1:8080/products
curl -i -H 'Content-Type: application/json' -d '{"id":12345678901234567890,"ratio":0.1}' http://127.0.0.1:8080/lab/echo
curl -i -H 'Content-Type: application/json' -d '{"shippedAt":"2026-12-18T12:00:00Z"}' http://127.0.0.1:8080/lab/echo
curl -i -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"quantity":null}' http://127.0.0.1:8080/products/1
curl -i -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{}' http://127.0.0.1:8080/products/1
```

## Resultados esperados

O preço 29.9 devolve HTTP/1.1 422 Unprocessable Content com `{"detail":"Field priceCents must be an integer from 0 to 100000000.","status":422,"title":"Unprocessable Content","type":"about:blank"}`; o preço 2.99e3 devolve 201 Created, e o novo produto 7 é guardado com priceCents 2990. O eco mantém o número grande e a data exatamente como enviados, porque este servidor interpreta inteiros de qualquer tamanho:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.4.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 91
Cache-Control: no-store

{"json":{"id":12345678901234567890,"ratio":0.1},"length":39,"mediaType":"application/json"}
```

A data volta como uma string comum, `{"json":{"shippedAt":"2026-12-18T12:00:00Z"},"length":36,"mediaType":"application/json"}`. O quantity nulo devolve 422 com `{"detail":"Field quantity must be an integer from 0 to 100000000.","status":422,"title":"Unprocessable Content","type":"about:blank"}`, e o patch vazio devolve 200 com o produto 1 sem mudanças.

## Erros comuns

Guardar dinheiro em ponto flutuante. Enviar identificadores longos como números para clientes que usam float. Enviar datas sem deslocamento ou em formato local. Tratar null e membro ausente como a mesma coisa em um patch.

## Segurança

Os exemplos de criação e de patch mudam apenas dados na memória, restaurados quando você reinicia a Practice API; os que falham não mudam nada.

## Atividade guiada

No console de um navegador ou em qualquer runtime JavaScript de confiança, interprete o número grande do eco e compare com o texto original. Depois escreva um preço de produto de 19.99 na forma que esta API aceita.

## Resumo

Mantenha inteiros como inteiros, identificadores grandes como strings, datas como strings RFC 3339, e lembre que null e ausente significam coisas diferentes.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Sintaxe e tipos do JSON](../json-syntax/README.pt-BR.md) · [Próxima: Codificação de caracteres e UTF-8](../encoding-utf8/README.pt-BR.md)
