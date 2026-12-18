# Lendo um documento OpenAPI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Encontrar paths, operações, parâmetros, schemas e respostas em um documento OpenAPI

## Pré-requisitos

[Inspecionando tráfego no DevTools do navegador](../browser-devtools/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais e contadores ainda não usados. Coloque entre aspas as URLs com ? ou &, para o shell repassá-las sem mudanças.

## Conceitos

OpenAPI é uma descrição padronizada e legível por máquinas de uma API HTTP, escrita em JSON ou YAML. A versão 3.1 usa JSON Schema para os dados, então os schemas que você viu no M03 aparecem de novo. Ferramentas leem o mesmo documento para gerar páginas de referência, clientes e servidores, montar mocks e testar respostas.

```text
OpenAPI part                    Answers
info, servers                   what API, which version, where it runs
paths -> /products/{id}         which URLs exist
  get, put, patch, delete       which operations, with operationId and summary
  parameters                    path, query and header inputs with schemas
  requestBody                   what to send, by media type
  responses -> 200, 404 ...     what comes back, by status and media type
components -> schemas           reusable data shapes, referenced with $ref
```

Leia uma operação de fora para dentro: o caminho e o método, depois os parâmetros, depois o corpo da requisição, depois cada resposta por status. Um $ref como #/components/schemas/Product aponta para uma definição compartilhada em outra parte do documento.

## Exemplos

A Practice API publica o próprio contrato dos recursos de produtos. Baixe-o, abra o openapi.json em um editor (ele também está no repositório como practice-api/openapi.json) e compare uma resposta documentada com a real. No Windows, digite curl.exe e use aspas duplas nas URLs e nos cabeçalhos.

```bash
curl -s -o openapi.json http://127.0.0.1:8080/openapi.json
curl -i http://127.0.0.1:8080/products/99
```

Esta é a operação GET de /products/{id}, tirada do documento:

```json
{
  "operationId": "getProduct",
  "summary": "Read one product.",
  "responses": {
    "200": {
      "description": "The product.",
      "content": {
        "application/json": {
          "schema": {
            "$ref": "#/components/schemas/Product"
          }
        }
      }
    },
    "404": {
      "$ref": "#/components/responses/Problem404"
    },
    "406": {
      "$ref": "#/components/responses/Problem406"
    }
  }
}
```

## Resultados esperados

O primeiro comando salva o documento inteiro, que começa com openapi 3.1.0 e info.version 0.8.0. O 404 documentado aponta para uma resposta Problem, e o real corresponde a ela:

```text
HTTP/1.1 404 Not Found
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 90
Cache-Control: no-store

{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}
```

## Erros comuns

Ler só a resposta 200 e ignorar os erros documentados. Confundir parâmetros de caminho ({id}) com parâmetros de query. Não perceber que um schema com additionalProperties false rejeita campos desconhecidos. Confiar em um contrato que ninguém testa contra a API em execução.

## Segurança

Contratos publicados também contam a atacantes o que existe; nunca documente por engano endpoints internos ou de administração em um contrato público, e nunca coloque credenciais reais ou nomes de hosts internos nos exemplos.

## Atividade guiada

Usando o openapi.json, responda: quais operações aceitam corpo na requisição, qual parâmetro de query seleciona a paginação por cursor, quais status o createProduct pode devolver e o que o schema ProductPage exige. Depois encontre um recurso /lab do M06 que o documento não descreve.

## Resumo

Um documento OpenAPI lista caminhos, operações, parâmetros, corpos de requisição, respostas e schemas compartilhados; leia-o do caminho até cada status e siga os links $ref até os components.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Inspecionando tráfego no DevTools do navegador](../browser-devtools/README.pt-BR.md) · [Próxima: Escrevendo um contrato OpenAPI](../openapi-writing/README.pt-BR.md)
