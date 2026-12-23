# Inventory API Contract (OpenAPI)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escrever e conferir um contrato OpenAPI para os recursos do estoque

## Pré-requisitos

[Escrevendo um contrato OpenAPI](../../modules/m07/openapi-writing/README.pt-BR.md).

Inicie uma Practice API nova (python practice-api/inventory_api.py) antes da validação: os comandos supõem os dados originais e contadores ainda não usados, e rodam na ordem mostrada. No Windows, digite curl.exe; os comandos foram escritos para bash, então use Git Bash ou WSL com o Windows PowerShell 5.1.

## Cenário

O time de estoque quer um único contrato OpenAPI que cubra os recursos de produto e as configurações de estoque baixo, para que clientes e o verificador de contrato usem uma única fonte da verdade. Você vai ampliar o documento publicado com o recurso de configurações e provar que toda resposta documentada corresponde ao servidor em execução.

## Instruções

Baixe o documento publicado com o primeiro comando de validação e salve uma cópia como inventory-contract.json. Mantenha info, servers, paths e components como estão.

Acrescente o caminho /lab/settings com GET (200 com cabeçalho ETag e corpo Settings, 304 sem corpo) e PUT (If-Match obrigatório, 200, 412, 422 e 428). Crie um schema Settings com um inteiro obrigatório, lowStockThreshold, de 0 a 1000, e reutilize o schema Problem existente nas respostas de erro.

Use o segundo e o terceiro comandos de validação para confirmar os formatos que você documentou e depois rode o verificador de contrato com o seu arquivo. Corrija o contrato, nunca o servidor, até toda requisição passar.

## Resultados esperados

O recurso de configurações responde `{"lowStockThreshold":5}` com ETag: "settings-v1", e um PUT sem If-Match responde `{"detail":"Send If-Match with the ETag from your last GET.","status":428,"title":"Precondition Required","type":"about:blank"}`:

```text
Passo  Status   Media type
1      200      application/json
2      200      application/json
3      428      application/problem+json
```

Com um contrato completo, o verificador informa nove requisições aprovadas e nada pulado:

```text
PASS GET /health -> 200 application/json
PASS GET /products -> 200 application/json
PASS GET /products?limit=2 -> 200 application/json
PASS GET /products/1 -> 200 application/json
PASS GET /products/99 -> 404 application/problem+json
PASS GET /products?sort=price -> 400 application/problem+json
PASS POST /products -> 422 application/problem+json
PASS GET /lab/settings -> 200 application/json
PASS PUT /lab/settings -> 428 application/problem+json
Checked 9 requests: 9 passed, 0 failed, 0 skipped.
```

## Validação

Rode estes comandos e compare cada status e media type com a tabela de Resultados esperados. Qualquer diferença indica que suas anotações ou seu ambiente precisam de uma segunda olhada; reinicie o servidor e rode tudo de novo desde o início.

```bash
curl -s -o openapi.json http://127.0.0.1:8080/openapi.json
curl -i http://127.0.0.1:8080/lab/settings
curl -i -X PUT -H 'Content-Type: application/json' -d '{"lowStockThreshold":8}' http://127.0.0.1:8080/lab/settings
```

Depois confira seu contrato a partir da raiz do repositório (no Windows, digite py se python não for encontrado):

```bash
python practice-api/contract_check.py --contract inventory-contract.json
```

Uma linha SKIP indica um caminho que falta no seu arquivo; uma linha FAIL aponta o status, o media type ou o campo que não corresponde.

Quando terminar, compare seu trabalho com a [solução de referência](solution/README.pt-BR.md).

## Rubrica

Pontue cada critério como 0 (ausente), 1 (parcial) ou 2 (completo); 8 ou mais de 10 é aprovado.

- O arquivo é JSON válido e mantém sem mudanças os caminhos de produto publicados.
- /lab/settings documenta todo status que o recurso pode devolver no GET e no PUT.
- O schema Settings tem o tipo, os limites e o campo obrigatório certos, e os erros reutilizam Problem.
- O verificador informa nove aprovadas, zero falhas e zero puladas.
- Cada mudança é explicada em uma nota curta, incluindo por que o servidor não foi alterado.

## Segurança

Trabalhe somente com a Practice API local em 127.0.0.1 e seus dados fictícios. Não aponte estes comandos para serviços reais e não cole credenciais reais nas suas anotações.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Status & Error Triage](../status-error-triage/README.pt-BR.md) · [Próxima: Paginated Sync Client](../paginated-sync-client/README.pt-BR.md)
