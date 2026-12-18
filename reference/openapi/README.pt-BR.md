# Elementos do OpenAPI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar as entradas da categoria Elementos do OpenAPI por intenção, sintaxe, efeito e diferenças entre clientes

## Como ler esta página

Cada entrada traz a intenção, a sintaxe, o efeito e as diferenças entre clientes (curl, PowerShell, urllib do Python e navegadores). Os exemplos rodam na Inventory Practice API local em 127.0.0.1, com seus dados fictícios; inicie um servidor novo antes de testá-los e digite curl.exe no Windows.

## Entradas

### openapi and info

Intenção: Indicar a versão do OpenAPI e descrever a API.

Sintaxe: `"openapi": "3.1.0", "info": {"title": "Inventory Practice API", "version": "0.8.0"}`

Efeito: openapi é a versão da especificação e decide quais regras valem; info.version é a versão deste documento da API.

Diferenças entre clientes: Ferramentas como o contract check da Practice API o leem como JSON; documentos YAML precisam de um parser YAML.

Exemplo na Practice API, status 200:

```bash
curl -s -o openapi.json http://127.0.0.1:8080/openapi.json
```

### servers

Intenção: Listar as URLs base às quais os paths são relativos.

Sintaxe: `"servers": [{"url": "http://127.0.0.1:8080"}]`

Efeito: Um path como /products é unido a uma URL de servidor para formar a URL da requisição.

Diferenças entre clientes: Geradores de código e visualizadores de documentação o usam como destino padrão; confira-o antes de enviar requisições reais.

Exemplo na Practice API, status 200:

```bash
curl -i http://127.0.0.1:8080/health
```

### paths

Intenção: Mapear cada template de path de URL para suas operações.

Sintaxe: `"paths": {"/products/{id}": {...}}`

Efeito: {id} é um parâmetro de path preenchido pelo cliente. Um path concreto como /products/search vence um template que também poderia corresponder.

Diferenças entre clientes: Substitua a parte do template você mesmo no curl, PowerShell e urllib, codificando o valor.

Exemplo na Practice API, status 200:

```bash
curl -i http://127.0.0.1:8080/products/3
```

### Operations

Intenção: Descrever um método em um path.

Sintaxe: `"get": {"operationId": "getProduct", "responses": {...}}`

Efeito: operationId é um nome único que geradores transformam em nome de função. Um método ausente no path não faz parte do contrato.

Diferenças entre clientes: O método que você envia precisa corresponder a uma operação; a Practice API responde 405 com Allow para os demais.

Exemplo na Practice API, status 405:

```bash
curl -i -X DELETE http://127.0.0.1:8080/products
```

### parameters

Intenção: Descrever entradas de path, query, cabeçalho e cookie.

Sintaxe: `{"name": "limit", "in": "query", "schema": {"type": "integer", "maximum": 100}}`

Efeito: in diz onde o valor vai e schema diz o que é válido. Parâmetros de path são sempre obrigatórios.

Diferenças entre clientes: Clientes não validam parâmetros por você, a menos que tenham sido gerados a partir do documento.

Exemplo na Practice API, status 400:

```bash
curl -i 'http://127.0.0.1:8080/products?limit=101'
```

### requestBody

Intenção: Descrever o corpo que uma operação aceita, por media type.

Sintaxe: `"requestBody": {"required": true, "content": {"application/json": {...}}}`

Efeito: Um media type não listado não é aceito, o que normalmente significa 415. O schema diz quais campos são obrigatórios.

Diferenças entre clientes: Envie o Content-Type que o documento lista, com -H, --json, -ContentType ou o cabeçalho do urllib.

Exemplo na Practice API, status 422:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990}' http://127.0.0.1:8080/products
```

### responses

Intenção: Listar os códigos de status que uma operação pode responder, com corpos e cabeçalhos.

Sintaxe: `"responses": {"200": {...}, "404": {"$ref": "#/components/responses/Problem404"}}`

Efeito: Um status não listado é quebra de contrato, a menos que exista uma resposta default. Cada resposta associa media types a schemas.

Diferenças entre clientes: Trate todo status listado no código cliente, inclusive os de erro.

Exemplo na Practice API, status 404:

```bash
curl -i http://127.0.0.1:8080/products/99
```

### components and $ref

Intenção: Reutilizar schemas e respostas por referência.

Sintaxe: `{"$ref": "#/components/schemas/Product"}`

Efeito: $ref aponta para um JSON Pointer dentro do documento. Resolva-o antes de ler o schema e cuidado com referências que apontam para si mesmas.

Diferenças entre clientes: Validadores e geradores resolvem referências; lendo à mão, siga o caminho depois de #.

Exemplo na Practice API, status 200:

```bash
curl -s -o openapi.json http://127.0.0.1:8080/openapi.json
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Formatos de erro e problem details](../problem-details/README.pt-BR.md)
