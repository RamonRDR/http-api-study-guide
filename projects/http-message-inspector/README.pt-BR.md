# HTTP Message Inspector

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Anotar trocas HTTP cruas e explicar cada linha

## Pré-requisitos

[Campos de cabeçalho](../../modules/m01/headers/README.pt-BR.md) e [Classes de status code](../../modules/m02/status-code-classes/README.pt-BR.md).

Inicie uma Practice API nova (python practice-api/inventory_api.py) antes da validação: os comandos supõem os dados originais e contadores ainda não usados, e rodam na ordem mostrada. No Windows, digite curl.exe; os comandos foram escritos para bash, então use Git Bash ou WSL com o Windows PowerShell 5.1.

## Cenário

Chamados de suporte costumam trazer saídas de curl -i coladas, e o time quer uma referência que explique cada linha de uma troca HTTP crua. Você vai capturar cinco trocas de formatos diferentes, com corpo, sem corpo, um redirecionamento e uma revalidação, e anotá-las linha por linha.

## Instruções

Rode cada comando de validação e salve a saída completa em exchanges.md, um bloco por troca. Abaixo de cada bloco, explique cada linha: a linha de status, cada cabeçalho e se vem corpo.

Na requisição HEAD, explique por que o Content-Length aparece mesmo sem corpo. No OPTIONS, explique o que o Allow diz ao cliente. No 301, explique o que o cliente faz com o Location. No 304, explique por que não há corpo e qual cabeçalho tornou isso possível.

Anote também as linhas de requisição: rode uma troca com curl -v e explique as linhas que começam com o sinal de maior como a requisição que o curl enviou.

## Resultados esperados

Cinco trocas com estes status codes; só a primeira traz corpo, `{"category":"storage","id":3,"name":"Storage box small","priceCents":890,"quantity":300,"sku":"STO-001"}`:

```text
Passo  Status   Media type
1      200      application/json
2      200      application/json
3      204      -
4      301      -
5      304      -
```

A resposta do HEAD mostra Content-Length: 96, o tamanho que o corpo do GET teria. O OPTIONS responde com Allow: GET, HEAD, POST, OPTIONS, o redirecionamento com Location: /products, e o 304 repete ETag: "catalog-v1" sem corpo.

## Validação

Rode estes comandos e compare cada status e media type com a tabela de Resultados esperados. Qualquer diferença indica que suas anotações ou seu ambiente precisam de uma segunda olhada; reinicie o servidor e rode tudo de novo desde o início.

```bash
curl -i http://127.0.0.1:8080/products/3
curl -I http://127.0.0.1:8080/products/6
curl -i -X OPTIONS http://127.0.0.1:8080/products
curl -i http://127.0.0.1:8080/lab/status/301
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

Quando terminar, compare seu trabalho com a [solução de referência](solution/README.pt-BR.md).

## Rubrica

Pontue cada critério como 0 (ausente), 1 (parcial) ou 2 (completo); 8 ou mais de 10 é aprovado.

- Cada uma das cinco trocas foi capturada por completo.
- Toda linha de status e todo cabeçalho são explicados com suas palavras.
- A diferença entre GET e HEAD é explicada usando o Content-Length.
- O redirecionamento e o 304 são explicados pelos cabeçalhos que os produzem.
- Uma requisição é anotada a partir da saída do curl -v.

## Segurança

Trabalhe somente com a Practice API local em 127.0.0.1 e seus dados fictícios. Não aponte estes comandos para serviços reais e não cole credenciais reais nas suas anotações.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Inventory API Explorer](../inventory-api-explorer/README.pt-BR.md) · [Próxima: Status & Error Triage](../status-error-triage/README.pt-BR.md)
