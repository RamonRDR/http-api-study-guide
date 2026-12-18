# Paginação

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar paginação por offset e por cursor e percorrer todas as páginas de uma coleção

## Pré-requisitos

[Representações e nomes de campos](../representations/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais. Coloque entre aspas as URLs com ? ou &, para o shell repassá-las sem mudanças.

## Conceitos

Coleções grandes são devolvidas em páginas. A paginação por offset (limit e offset) é simples e permite pular para qualquer página, mas as páginas se deslocam quando itens entram ou saem entre requisições, então itens podem ser pulados ou repetidos. A paginação por cursor devolve um token opaco que marca o último item visto; a próxima página começa logo depois dele, mude o que mudar antes.

Nesta API, limit (1 a 100, padrão 20) liga a paginação. Com offset, os links next usam offsets; sem ele, levam um cursor. A página informa count, total e limit, e next é null na última página. A mesma URL next vai no cabeçalho Link com rel=next. Trate cursores como opacos e siga next até ele ser null.

## Exemplos

Duas páginas por cursor, duas por offset e um limit inválido:

```bash
curl -i 'http://127.0.0.1:8080/products?limit=2'
curl -i 'http://127.0.0.1:8080/products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19'
curl -i 'http://127.0.0.1:8080/products?limit=2&offset=2'
curl -i 'http://127.0.0.1:8080/products?limit=2&offset=4'
curl -i 'http://127.0.0.1:8080/products?limit=101'
```

## Resultados esperados

A primeira página:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.6.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 304
Cache-Control: no-store
Link: </products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19>; rel="next"

{"count":2,"items":[{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"},{"category":"cables","id":2,"name":"HDMI cable 2 m","priceCents":2450,"quantity":45,"sku":"CBL-002"}],"limit":2,"next":"/products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19","total":6}
```

Seguir o cursor devolve os produtos 3 e 4 com um novo cursor. As páginas por offset devolvem os produtos 3 e 4, depois 5 e 6, com next null e sem cabeçalho Link. limit=101 devolve 400 com `{"detail":"Parameter limit must be an integer from 1 to 100.","status":400,"title":"Bad Request","type":"about:blank"}`.

## Erros comuns

Decodificar ou montar cursores no cliente. Parar quando uma página tem menos itens que o limit em vez de quando next é null. Usar offsets grandes em tabelas grandes, o que fica mais lento. Supor que total não muda enquanto você pagina.

## Segurança

Sempre limite o tamanho das páginas no servidor; uma página sem limite é um jeito fácil de sobrecarregar um serviço.

## Atividade guiada

Reinicie o servidor, leia a primeira página por cursor, exclua o produto 1, depois siga o cursor e peça também limit=2 e offset=2. Explique por que a página por offset pula o produto 3 e a por cursor não.

## Resumo

Páginas por offset são simples, mas se deslocam quando os dados mudam; páginas por cursor continuam depois do último item visto. Siga next até ele ser null.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Representações e nomes de campos](../representations/README.pt-BR.md) · [Próxima: Filtros, ordenação e busca](../filtering-sorting/README.pt-BR.md)
