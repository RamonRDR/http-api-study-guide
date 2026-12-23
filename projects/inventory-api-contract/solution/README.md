# Inventory API Contract (OpenAPI): reference solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## How to use this page

Finish your own inventory-contract.json first. This is one complete answer, not the only one: compare the facts and the reasons, not the wording.

The complete document is in [inventory-contract.json](inventory-contract.json). It is the published contract plus the parts shown below.

## The path to add

Add this entry inside paths, next to the products paths:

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

## The components to add

Settings goes inside components, schemas. Problem goes inside components, responses, and points to the Problem schema that the document already has:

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

## Check it

With a fresh server running, run the checker from the repository folder. It must report nine passed, zero failed and zero skipped:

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

## Notes on each change

- GET 200 declares the ETag header because the client needs it for the next PUT.
- GET 304 has no content because a 304 never has a body.
- If-Match is required in PUT. Without it the server answers 428, and with an old ETag it answers 412.
- Settings requires lowStockThreshold, an integer from 0 to 1000, and refuses other fields. A value outside that range answers 422.
- The three errors share one response, so the media type and the schema are written once.
- The server was not changed: it already worked, and the contract was the part that did not describe it.

## Other good answers

Other summaries, descriptions and component names are fine, and so are the three errors written one by one. The checker sends only two requests to the settings resource, so compare the 200, 304, 412 and 422 of your file with this one by reading.

## Navigation

[Back to the project](../README.md)
