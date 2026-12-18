# Filtros, ordenação e busca

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Projetar e usar parâmetros de filtro, ordenação e busca

## Pré-requisitos

[Paginação](../pagination/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais. Coloque entre aspas as URLs com ? ou &, para o shell repassá-las sem mudanças.

## Conceitos

Filtros, ordenação e busca são parâmetros de query na coleção. Esta API filtra por categoria exata, busca nomes com q (trecho sem diferenciar maiúsculas), limita preços com minPriceCents e maxPriceCents e ordena com sort=campo ou sort=-campo para ordem decrescente; empates são resolvidos pelo id, então a ordem é sempre a mesma.

Dê aos parâmetros o nome dos campos que filtram, rejeite valores inválidos com 400 em vez de ignorá-los, permita cada parâmetro uma vez e mantenha a paginação funcionando em resultados filtrados e ordenados: o cursor lembra a query a que pertence.

## Exemplos

Filtre, limite, ordene com paginação, combine e envie uma ordenação inválida. No Windows, digite curl.exe, use aspas duplas nas URLs e envie corpos JSON de um arquivo, como na lição de POST.

```bash
curl -i 'http://127.0.0.1:8080/products?category=tools'
curl -i 'http://127.0.0.1:8080/products?minPriceCents=1000&maxPriceCents=3000'
curl -i 'http://127.0.0.1:8080/products?sort=-priceCents&limit=2'
curl -i 'http://127.0.0.1:8080/products?category=cables&sort=name'
curl -i 'http://127.0.0.1:8080/products?sort=price'
```

## Resultados esperados

O filtro tools devolve os produtos 5 e 6, a faixa de preço os produtos 1, 2 e 4, a ordem decrescente os produtos 6 e 5 com um cursor next, e a requisição combinada os cabos ordenados por nome: o produto 2 (HDMI) antes do produto 1 (USB-C). A ordenação inválida devolve 400 com `{"detail":"Parameter sort must be one of id, sku, name, priceCents, quantity, optionally prefixed with - for descending order.","status":400,"title":"Bad Request","type":"about:blank"}`.

## Erros comuns

Ignorar em silêncio campos de ordenação desconhecidos. Ordenar sem critério de desempate, fazendo páginas repetirem itens. Reutilizar um cursor com outros filtros. Montar SQL com os valores dos parâmetros em vez de usar uma lista fixa de campos.

## Segurança

Mapeie parâmetros de ordenação e filtro para uma lista fixa de campos permitidos no servidor; passá-los direto para uma consulta ao banco abre espaço para injeção.

## Atividade guiada

Encontre todos os produtos abaixo de 30 euros (maxPriceCents=2999), ordenados por preço decrescente, dois por página, e siga todas as páginas. Depois reutilize o primeiro cursor com category=tools e explique o 400.

## Resumo

Parâmetros de query filtram, buscam e ordenam coleções; valide-os, resolva empates e mantenha os cursores ligados à sua query.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Paginação](../pagination/README.pt-BR.md) · [Próxima: Projetando erros consistentes](../error-design/README.pt-BR.md)
