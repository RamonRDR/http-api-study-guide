# Paginated Sync Client

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Sincronizar uma coleção paginada com requisições condicionais

## Pré-requisitos

[Paginação](../../modules/m04/pagination/README.pt-BR.md) e [ETags e requisições condicionais](../../modules/m06/conditional-requests/README.pt-BR.md).

Inicie uma Practice API nova (python practice-api/inventory_api.py) antes da validação: os comandos supõem os dados originais e contadores ainda não usados, e rodam na ordem mostrada. No Windows, digite curl.exe; os comandos foram escritos para bash, então use Git Bash ou WSL com o Windows PowerShell 5.1.

## Cenário

Um tablet do armazém mantém uma cópia offline da lista de produtos e do catálogo de categorias. Toda manhã ele precisa baixar todos os produtos página por página e atualizar o catálogo só quando ele mudou. Você vai projetar essa sincronização e escrever um pequeno cliente Python com urllib que a executa.

## Instruções

Percorra as páginas por cursor à mão com os três primeiros comandos de validação: comece com limit=2 e sempre peça a URL em next (ou no cabeçalho Link) até next ser null. Nunca monte um cursor por conta própria.

Busque o catálogo, guarde seu ETag e peça de novo com If-None-Match, como fazem os dois últimos comandos. Explique por que a segunda resposta não tem corpo e o que o cliente mantém.

Escreva sync.py com urllib da biblioteca padrão: ele percorre /products?limit=2, junta todos os ids e depois revalida o catálogo com o ETag guardado. Ele precisa imprimir exatamente as três linhas mostradas em Resultados esperados, parar em qualquer status diferente de 200 ou 304 e usar timeout em toda requisição.

## Resultados esperados

Três páginas de dois produtos cada, depois o catálogo completo e um 304:

```text
Passo  Status   Media type
1      200      application/json
2      200      application/json
3      200      application/json
4      200      application/json
5      304      -
```

A primeira página termina com next igual a /products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19, a terceira com next null. O catálogo devolve `{"catalog":"winter-2026","categories":["cables","storage","tools"]}` com ETag: "catalog-v1". Seu script deve imprimir:

```text
pages: 3
products: 1, 2, 3, 4, 5, 6
catalog: not modified (304)
```

## Validação

Rode estes comandos e compare cada status e media type com a tabela de Resultados esperados. Qualquer diferença indica que suas anotações ou seu ambiente precisam de uma segunda olhada; reinicie o servidor e rode tudo de novo desde o início.

```bash
curl -i 'http://127.0.0.1:8080/products?limit=2'
curl -i 'http://127.0.0.1:8080/products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19'
curl -i 'http://127.0.0.1:8080/products?limit=2&cursor=eyJmIjoiIiwiayI6WzQsNF19'
curl -i http://127.0.0.1:8080/lab/cache/catalog
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

Quando terminar, compare seu trabalho com a [solução de referência](solution/README.pt-BR.md).

## Rubrica

Pontue cada critério como 0 (ausente), 1 (parcial) ou 2 (completo); 8 ou mais de 10 é aprovado.

- As páginas são seguidas por next ou Link até next ser null, nunca calculando offsets ou cursores.
- Todo id de produto aparece exatamente uma vez e a contagem de páginas está certa.
- O catálogo é revalidado com If-None-Match e um 304 mantém a cópia guardada.
- Status inesperados param a execução com uma mensagem clara, e toda requisição tem timeout.
- O script usa só a biblioteca padrão e o servidor local.

## Segurança

Trabalhe somente com a Practice API local em 127.0.0.1 e seus dados fictícios. Não aponte estes comandos para serviços reais e não cole credenciais reais nas suas anotações.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Inventory API Contract (OpenAPI)](../inventory-api-contract/README.pt-BR.md) · [Próxima: Secure Access Workflow](../secure-access-workflow/README.pt-BR.md)
