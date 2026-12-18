# Query strings e parâmetros

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Montar query strings com percent-encoding correto dos valores dos parâmetros

## Pré-requisitos

[Métodos seguros, idempotentes e cacheáveis](../safe-idempotent-cacheable/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais.

## Conceitos

Uma query string vem depois do caminho, após um ponto de interrogação, e contém pares nome=valor separados por e comercial. Os servidores a usam para filtrar, buscar ou paginar coleções. Na Practice API, category filtra pelo id da categoria e q busca nos nomes dos produtos sem diferenciar maiúsculas.

Os valores precisam ser codificados com porcentagem: um espaço vira %20, um e comercial %26 e um sinal de mais %2B. No curl, -G junto com --data-urlencode monta e codifica a query para você.

Coloque entre aspas as URLs com query no shell: um e comercial sem aspas inicia um processo em segundo plano no Bash e é erro de sintaxe no PowerShell.

## Exemplos

Filtre, busque com um valor codificado, deixe o curl codificar e repita um parâmetro (macOS e Linux):

```bash
curl 'http://127.0.0.1:8080/products?category=storage'
curl 'http://127.0.0.1:8080/products?q=box%20large'
curl -G --data-urlencode 'q=box large' http://127.0.0.1:8080/products
curl -i 'http://127.0.0.1:8080/products?category=tools&category=cables'
```

No Windows, digite curl.exe e use aspas duplas, por exemplo:

```powershell
curl.exe "http://127.0.0.1:8080/products?category=storage"
curl.exe -G --data-urlencode "q=box large" http://127.0.0.1:8080/products
```

## Resultados esperados

O filtro por categoria devolve os dois produtos de storage: `{"count":2,"items":[{"category":"storage","id":3,"name":"Storage box small","priceCents":890,"quantity":300,"sku":"STO-001"},{"category":"storage","id":4,"name":"Storage box large","priceCents":1590,"quantity":0,"sku":"STO-002"}]}`. A busca codificada e a busca montada pelo curl enviam q=box%20large e devolvem `{"count":1,"items":[{"category":"storage","id":4,"name":"Storage box large","priceCents":1590,"quantity":0,"sku":"STO-002"}]}`. O parâmetro repetido devolve HTTP/1.1 400 Bad Request com `{"detail":"Parameter category must appear at most once.","status":400,"title":"Bad Request","type":"about:blank"}`.

## Erros comuns

Deixar a URL sem aspas e o shell cortá-la no e comercial. Digitar um espaço cru em uma URL. Codificar duas vezes, como %2520 para um espaço. Supor que toda API trata parâmetros repetidos do mesmo jeito: algumas pegam o primeiro, outras o último, outras uma lista, e esta os rejeita.

## Segurança

Nunca coloque segredos em query strings: URLs vão parar em logs, no histórico do navegador e em proxies. Use cabeçalhos para credenciais, como mostra o módulo de segurança.

## Atividade guiada

Busque produtos cujo nome contém cable e filtre o resultado para a categoria tools em uma só requisição. Depois busque USB-C com --data-urlencode e confira a URL codificada com curl -v.

## Resumo

Query strings passam parâmetros nome=valor depois do caminho; codifique os valores, coloque a URL entre aspas no shell e deixe o curl -G --data-urlencode fazer a codificação.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Métodos seguros, idempotentes e cacheáveis](../safe-idempotent-cacheable/README.pt-BR.md)
