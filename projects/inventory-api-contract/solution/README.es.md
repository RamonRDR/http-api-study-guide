# Inventory API Contract (OpenAPI): solución de referencia

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Cómo usar esta página

Termina primero tu inventory-contract.json. Esta es una respuesta completa, no la única: compara los hechos y los motivos, no las palabras.

El documento completo está en [inventory-contract.json](inventory-contract.json). Es el contrato publicado más las partes que se muestran abajo.

## La ruta que se añade

Añade esta entrada dentro de paths, junto a las rutas de products:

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

## Los componentes que se añaden

Settings va dentro de components, schemas. Problem va dentro de components, responses, y apunta al schema Problem que el documento ya tiene:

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

## Compruébalo

Con un servidor recién iniciado, ejecuta el verificador desde la carpeta del repositorio. Debe informar nueve aprobadas, cero fallos y cero omitidas:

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

## Notas sobre cada cambio

- GET 200 declara la cabecera ETag porque el cliente lo necesita para el siguiente PUT.
- GET 304 no tiene content porque un 304 nunca tiene cuerpo.
- If-Match es obligatorio en PUT. Sin él el servidor responde 428, y con un ETag antiguo responde 412.
- Settings exige lowStockThreshold, un entero de 0 a 1000, y rechaza otros campos. Un valor fuera de ese rango responde 422.
- Los tres errores comparten una respuesta, así que el media type y el schema se escriben una sola vez.
- El servidor no cambió: ya funcionaba, y era el contrato el que no lo describía.

## Otras respuestas buenas

Otros summaries, descriptions y nombres de componentes sirven, y también los tres errores escritos uno por uno. El verificador envía solo dos solicitudes al recurso settings, así que compara leyendo el 200, el 304, el 412 y el 422 de tu archivo con este.

## Navegación

[Volver al proyecto](../README.es.md)
