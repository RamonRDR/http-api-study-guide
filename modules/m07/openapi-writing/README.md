# Writing an OpenAPI Contract

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Write an OpenAPI 3.1 contract for a small resource

## Prerequisites

[Reading an OpenAPI Document](../openapi-reading/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data and unused counters. Quote URLs that contain ? or & so the shell passes them unchanged.

## Concepts

Writing a contract means describing what the API promises, not how it is built. Start from real exchanges: for each operation list the inputs, every status a client must handle and the shape of each body. Put shared shapes in components and reference them, so one change updates every use.

Good contracts are precise where clients depend on them: required fields, types and ranges, additionalProperties false when unknown fields are rejected, headers such as ETag and If-Match, and every error status with its media type (application/problem+json here). Describe behaviour in summaries and descriptions, and keep examples fictional.

## Examples

Look at the settings resource from M06 again, then write its contract. This one documents GET with 200 and 304, and PUT with If-Match and the 200, 412, 422 and 428 answers. Save it as settings-openapi.json and check the live API against it. Run the Python commands from the repository root; on Windows, type py if python is not found.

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

## Expected results

The settings answer `{"lowStockThreshold":5}` with ETag: "settings-v1". The checker skips every request outside your contract and confirms the two settings requests it sends:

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

The PUT without If-Match got 428, a documented status whose body matched the Problem schema.

## Common errors

Documenting only success responses. Copying a real response as the schema instead of stating the rules. Forgetting required, so every field looks optional. Using additionalProperties false in the contract when the server actually accepts extra fields, or the opposite. Letting the contract and the code drift because nothing checks them.

## Safety

Contracts are often published or shared with partners. Keep internal hostnames, real data and credentials out of servers, examples and descriptions.

## Guided activity

Add the 400 and 415 responses that PUT can also return, then document /lab/flaky from M06 with its 200 and 503 responses, including the Retry-After header. Run the checker with your file again and explain why it reports nothing about /lab/flaky: look at the fixed list of requests it sends.

## Summary

A good OpenAPI contract states inputs, every status and each body shape precisely, reuses components through $ref, and is checked against the running API.

## Navigation

[Guide](../../../README.md) · [Previous: Reading an OpenAPI Document](../openapi-reading/README.md) · [Next: Contract Testing and Mocks](../contract-testing/README.md)
