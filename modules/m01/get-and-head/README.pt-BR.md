# GET e HEAD

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Obter um recurso com GET e examinar só seus metadados com HEAD

## Pré-requisitos

[Corpo da mensagem e Content-Length](../message-body/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais.

## Conceitos

O GET pede a representação atual de um recurso. Ele não deve mudar nada no servidor, então pode ser repetido, salvo nos favoritos e guardado em cache.

O HEAD pede exatamente a mesma resposta do GET, sem o corpo. Use-o para verificar se um recurso existe, ler seu tamanho ou tipo, ou testar uma URL sem custo. O status e os cabeçalhos, inclusive o Content-Length, são os que um GET devolveria.

No curl, uma URL sozinha envia GET e -I envia HEAD. Não use -X HEAD: o curl ficaria esperando um corpo que nunca chega.

## Exemplos

Um GET, um HEAD para o mesmo produto e um HEAD para um produto que não existe (curl.exe no Windows):

```bash
curl -i http://127.0.0.1:8080/products/6
curl -I http://127.0.0.1:8080/products/6
curl -I http://127.0.0.1:8080/products/42
```

## Resultados esperados

O GET devolve status 200 com Content-Length: 96 e o corpo `{"category":"tools","id":6,"name":"Cable tester","priceCents":5490,"quantity":7,"sku":"TOL-002"}`. O primeiro HEAD devolve a mesma linha de status e os mesmos cabeçalhos, sem corpo:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.5.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 96
Cache-Control: no-store
```

O HEAD para o produto 42 devolve HTTP/1.1 404 Not Found com Content-Type: application/problem+json e, de novo, sem corpo.

## Erros comuns

Usar -X HEAD em vez de -I e esperar para sempre. Esperar que o HEAD devolva corpo. Usar GET para alterar dados, por exemplo uma URL como /products/6/delete: links e robôs podem segui-la. Esquecer que um 404 de HEAD não tem corpo explicando o erro.

## Segurança

GET e HEAD são somente leitura na Practice API, então você pode repeti-los à vontade.

## Atividade guiada

Use HEAD para descobrir o Content-Length de /products e de /products/1 sem baixá-los e depois confirme os dois números com GET. Explique por que uma ferramenta de monitoramento pode preferir HEAD para health checks.

## Resumo

O GET obtém uma representação sem efeitos colaterais; o HEAD devolve o mesmo status e os mesmos cabeçalhos, sem o corpo.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Corpo da mensagem e Content-Length](../message-body/README.pt-BR.md) · [Próxima: POST](../post/README.pt-BR.md)
