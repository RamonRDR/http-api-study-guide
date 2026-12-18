# Escrevendo um contrato OpenAPI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escrever um contrato OpenAPI 3.1 para um recurso pequeno

## Pré-requisitos

[Lendo um documento OpenAPI](../openapi-reading/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais e contadores ainda não usados. Coloque entre aspas as URLs com ? ou &, para o shell repassá-las sem mudanças.

## Conceitos

Escrever um contrato significa descrever o que a API promete, não como ela é construída. Comece por trocas reais: para cada operação, liste as entradas, todo status que um cliente precisa tratar e o formato de cada corpo. Coloque formatos compartilhados em components e referencie-os, para uma mudança atualizar todos os usos.

Bons contratos são precisos onde os clientes dependem deles: campos obrigatórios, tipos e faixas, additionalProperties false quando campos desconhecidos são rejeitados, cabeçalhos como ETag e If-Match, e todo status de erro com seu media type (aqui, application/problem+json). Descreva o comportamento em summaries e descriptions e mantenha os exemplos fictícios.

## Exemplos

Olhe de novo o recurso de configurações do M06 e escreva o contrato dele. Este documenta o GET com 200 e 304, e o PUT com If-Match e as respostas 200, 412, 422 e 428. Salve-o como settings-openapi.json e verifique a API em execução contra ele. Rode os comandos Python a partir da raiz do repositório; no Windows, digite py se python não for encontrado.

```bash
curl -i http://127.0.0.1:8080/lab/settings
```

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "Practice settings",
    "version": "1.0.0"
  },
  "paths": {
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
  },
  "components": {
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
      },
      "Problem": {
        "type": "object",
        "required": [
          "type",
          "title",
          "status",
          "detail"
        ],
        "properties": {
          "type": {
            "type": "string"
          },
          "title": {
            "type": "string"
          },
          "status": {
            "type": "integer"
          },
          "detail": {
            "type": "string"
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
}
```

```bash
python practice-api/contract_check.py --contract settings-openapi.json
```

## Resultados esperados

As configurações respondem `{"lowStockThreshold":5}` com ETag: "settings-v1". O verificador pula toda requisição fora do seu contrato e confirma as duas requisições de configurações que envia:

```text
SKIP GET /health: not in the contract
SKIP GET /products: not in the contract
SKIP GET /products?limit=2: not in the contract
SKIP GET /products/1: not in the contract
SKIP GET /products/99: not in the contract
SKIP GET /products?sort=price: not in the contract
SKIP POST /products: not in the contract
PASS GET /lab/settings -> 200 application/json
PASS PUT /lab/settings -> 428 application/problem+json
Checked 9 requests: 2 passed, 0 failed, 7 skipped.
```

O PUT sem If-Match recebeu 428, um status documentado cujo corpo correspondeu ao schema Problem.

## Erros comuns

Documentar só respostas de sucesso. Copiar uma resposta real como schema em vez de declarar as regras. Esquecer o required, e todo campo parece opcional. Usar additionalProperties false no contrato quando o servidor aceita campos extras, ou o contrário. Deixar contrato e código divergirem porque nada os verifica.

## Segurança

Contratos muitas vezes são publicados ou compartilhados com parceiros. Mantenha nomes de hosts internos, dados reais e credenciais fora de servers, exemplos e descrições.

## Atividade guiada

Acrescente as respostas 400 e 415 que o PUT também pode devolver e depois documente o /lab/flaky do M06 com as respostas 200 e 503, incluindo o cabeçalho Retry-After. Rode o verificador de novo com o seu arquivo e explique por que ele não informa nada sobre /lab/flaky: veja a lista fixa de requisições que ele envia.

## Resumo

Um bom contrato OpenAPI declara com precisão as entradas, todo status e o formato de cada corpo, reaproveita components por meio de $ref e é verificado contra a API em execução.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Lendo um documento OpenAPI](../openapi-reading/README.pt-BR.md) · [Próxima: Testes de contrato e mocks](../contract-testing/README.pt-BR.md)
