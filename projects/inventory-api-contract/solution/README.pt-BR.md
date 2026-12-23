# Inventory API Contract (OpenAPI): solução de referência

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Como usar esta página

Termine primeiro o seu inventory-contract.json. Esta é uma resposta completa, não a única: compare os fatos e os motivos, não as palavras.

O documento completo está em [inventory-contract.json](inventory-contract.json). Ele é o contrato publicado mais as partes mostradas abaixo.

## O caminho a acrescentar

Acrescente esta entrada dentro de paths, ao lado dos caminhos de products:

```json
{
  "/lab/settings": {
    "get": {
      "summary": "Read the settings and their ETag.",
      "responses": {
        "200": {
          "description": "Current settings.",
          "headers": {
            "ETag": {
              "schema": {
                "type": "string"
              }
            }
          },
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/Settings"
              }
            }
          }
        },
        "304": {
          "description": "Unchanged since the ETag sent in If-None-Match."
        }
      }
    },
    "put": {
      "summary": "Replace the settings if nobody changed them since your GET.",
      "parameters": [
        {
          "name": "If-Match",
          "in": "header",
          "required": true,
          "schema": {
            "type": "string"
          }
        }
      ],
      "requestBody": {
        "required": true,
        "content": {
          "application/json": {
            "schema": {
              "$ref": "#/components/schemas/Settings"
            }
          }
        }
      },
      "responses": {
        "200": {
          "description": "Saved; a new ETag is returned.",
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/Settings"
              }
            }
          }
        },
        "412": {
          "$ref": "#/components/responses/Problem"
        },
        "422": {
          "$ref": "#/components/responses/Problem"
        },
        "428": {
          "$ref": "#/components/responses/Problem"
        }
      }
    }
  }
}
```

## Os componentes a acrescentar

Settings entra em components, schemas. Problem entra em components, responses, e aponta para o schema Problem que o documento já tem:

```json
{
  "schemas": {
    "Settings": {
      "type": "object",
      "required": [
        "lowStockThreshold"
      ],
      "additionalProperties": false,
      "properties": {
        "lowStockThreshold": {
          "type": "integer",
          "minimum": 0,
          "maximum": 1000
        }
      }
    }
  },
  "responses": {
    "Problem": {
      "description": "An RFC 9457 problem.",
      "content": {
        "application/problem+json": {
          "schema": {
            "$ref": "#/components/schemas/Problem"
          }
        }
      }
    }
  }
}
```

## Confira

Com um servidor recém-iniciado, rode o verificador na pasta do repositório. Ele deve informar nove aprovadas, zero falhas e zero ignoradas:

```bash
python practice-api/contract_check.py --contract projects/inventory-api-contract/solution/inventory-contract.json
```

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

## Notas sobre cada mudança

- O GET 200 declara o cabeçalho ETag porque o cliente precisa dele no próximo PUT.
- O GET 304 não tem content porque um 304 nunca tem corpo.
- If-Match é obrigatório no PUT. Sem ele o servidor responde 428, e com um ETag antigo responde 412.
- Settings exige lowStockThreshold, um inteiro de 0 a 1000, e recusa outros campos. Um valor fora dessa faixa responde 422.
- Os três erros usam a mesma resposta, então o media type e o schema são escritos uma vez só.
- O servidor não mudou: ele já funcionava, e era o contrato que não o descrevia.

## Outras respostas boas

Outros summaries, descriptions e nomes de componentes servem, e também os três erros escritos um a um. O verificador envia só duas requisições ao recurso settings, então compare por leitura o 200, o 304, o 412 e o 422 do seu arquivo com este.

## Navegação

[Voltar ao projeto](../README.pt-BR.md)
