# Escribir un contrato OpenAPI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escribir un contrato OpenAPI 3.1 para un recurso pequeño

## Prerrequisitos

[Leer un documento OpenAPI](../openapi-reading/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales y contadores sin usar. Pon entre comillas las URLs con ? o &, para que el shell las pase sin cambios.

## Conceptos

Escribir un contrato significa describir lo que la API promete, no cómo está construida. Empieza por intercambios reales: para cada operación, enumera las entradas, todo estado que un cliente debe manejar y la forma de cada cuerpo. Pon las formas compartidas en components y referéncialas, para que un cambio actualice todos los usos.

Los buenos contratos son precisos donde los clientes dependen de ellos: campos obligatorios, tipos y rangos, additionalProperties false cuando se rechazan campos desconocidos, cabeceras como ETag e If-Match, y todo estado de error con su media type (aquí, application/problem+json). Describe el comportamiento en summaries y descriptions y mantén los ejemplos ficticios.

## Ejemplos

Vuelve a mirar el recurso de configuración del M06 y escribe su contrato. Este documenta GET con 200 y 304, y PUT con If-Match y las respuestas 200, 412, 422 y 428. Guárdalo como settings-openapi.json y comprueba la API en ejecución contra él. Ejecuta los comandos de Python desde la raíz del repositorio; en Windows, escribe py si no se encuentra python.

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

La configuración responde `{"lowStockThreshold":5}` con ETag: "settings-v1". El comprobador omite toda solicitud fuera de tu contrato y confirma las dos solicitudes de configuración que envía:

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

El PUT sin If-Match recibió 428, un estado documentado cuyo cuerpo coincidió con el esquema Problem.

## Errores comunes

Documentar solo las respuestas de éxito. Copiar una respuesta real como esquema en lugar de declarar las reglas. Olvidar required, de modo que todo campo parece opcional. Usar additionalProperties false en el contrato cuando el servidor acepta campos extra, o lo contrario. Dejar que contrato y código diverjan porque nada los comprueba.

## Seguridad

Los contratos a menudo se publican o se comparten con socios. Mantén los nombres de hosts internos, los datos reales y las credenciales fuera de servers, ejemplos y descripciones.

## Actividad guiada

Añade las respuestas 400 y 415 que PUT también puede devolver y luego documenta /lab/flaky del M06 con sus respuestas 200 y 503, incluida la cabecera Retry-After. Ejecuta de nuevo el comprobador con tu archivo y explica por qué no informa nada sobre /lab/flaky: mira la lista fija de solicitudes que envía.

## Resumen

Un buen contrato OpenAPI declara con precisión las entradas, todo estado y la forma de cada cuerpo, reutiliza components mediante $ref y se comprueba contra la API en ejecución.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Leer un documento OpenAPI](../openapi-reading/README.es.md) · [Siguiente: Pruebas de contrato y mocks](../contract-testing/README.es.md)
