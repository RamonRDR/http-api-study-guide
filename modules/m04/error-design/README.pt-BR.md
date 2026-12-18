# Projetando erros consistentes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Projetar um modelo de erro consistente em todos os endpoints

## Pré-requisitos

[Filtros, ordenação e busca](../filtering-sorting/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais. Coloque entre aspas as URLs com ? ou &, para o shell repassá-las sem mudanças.

## Conceitos

Um modelo de erro consistente permite que os clientes tratem toda falha com o mesmo código. Esta API responde todo erro com problem details: o mesmo media type, os mesmos membros (type, title, status, detail), o status repetido no corpo e os cabeçalhos que o status exige, como Allow no 405.

Escolha o status por quem precisa agir: 400 para requisições ilegíveis ou parâmetros ruins, 404 para recursos desconhecidos, 405 para métodos errados, 409 para conflitos com o estado, 415 para corpos não suportados, 422 para conteúdo inválido. Mantenha o detail específico, curto e seguro, e documente todo erro que um endpoint pode devolver.

## Exemplos

Quatro falhas diferentes em três endpoints. No Windows, digite curl.exe, use aspas duplas nas URLs e envie corpos JSON de um arquivo, como na lição de POST.

```bash
curl -i http://127.0.0.1:8080/products/99
curl -i -X DELETE http://127.0.0.1:8080/products
curl -i 'http://127.0.0.1:8080/products?limit=abc'
curl -i -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"priceCents":-5}' http://127.0.0.1:8080/products/1
```

## Resultados esperados

Toda resposta tem Content-Type: application/problem+json e os mesmos quatro membros. A resposta 405 também lista os métodos permitidos:

```text
HTTP/1.1 405 Method Not Allowed
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 114
Cache-Control: no-store
Allow: GET, HEAD, POST, OPTIONS

{"detail":"This resource does not support DELETE.","status":405,"title":"Method Not Allowed","type":"about:blank"}
```

As demais devolvem `{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}`, `{"detail":"Parameter limit must be an integer from 1 to 100.","status":400,"title":"Bad Request","type":"about:blank"}` e `{"detail":"Field priceCents must be an integer from 0 to 100000000.","status":422,"title":"Unprocessable Content","type":"about:blank"}`.

## Erros comuns

Devolver 200 com um indicador de erro no corpo. Usar um formato de erro diferente por endpoint. Vazar stack traces ou SQL no detail. Informar todo problema como 400 ou todo problema como 500.

## Segurança

Mensagens de erro não devem revelar se um recurso oculto existe nem detalhar por que a autenticação falhou; essa informação ajuda atacantes.

## Atividade guiada

Escreva os problem details que um endpoint de pedidos fictício devolveria para um pedido desconhecido, um pedido cancelado que não pode mudar e uma quantidade inválida. Escolha o status de cada um e justifique.

## Resumo

Um formato de erro, o status certo para quem precisa agir e detalhes específicos mas seguros tornam os erros previsíveis.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Filtros, ordenação e busca](../filtering-sorting/README.pt-BR.md) · [Próxima: Versionamento e evolução](../versioning/README.pt-BR.md)
