# Leer un documento OpenAPI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Encontrar paths, operaciones, parámetros, schemas y respuestas en un documento OpenAPI

## Prerrequisitos

[Inspeccionar tráfico en las DevTools del navegador](../browser-devtools/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales y contadores sin usar. Pon entre comillas las URLs con ? o &, para que el shell las pase sin cambios.

## Conceptos

OpenAPI es una descripción estándar y legible por máquinas de una API HTTP, escrita en JSON o YAML. La versión 3.1 usa JSON Schema para los datos, así que los esquemas que viste en el M03 vuelven a aparecer. Las herramientas leen el mismo documento para generar páginas de referencia, clientes y servidores, montar mocks y probar respuestas.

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

Lee una operación de fuera hacia dentro: la ruta y el método, luego sus parámetros, luego el cuerpo de la solicitud y luego cada respuesta por estado. Un $ref como #/components/schemas/Product apunta a una definición compartida en otra parte del documento.

## Ejemplos

La Practice API publica su propio contrato de los recursos de productos. Descárgalo, abre openapi.json en un editor (también está en el repositorio como practice-api/openapi.json) y compara una respuesta documentada con la real. En Windows, escribe curl.exe y usa comillas dobles en las URLs y las cabeceras.

```bash
curl -s -o openapi.json http://127.0.0.1:8080/openapi.json
curl -i http://127.0.0.1:8080/products/99
```

Esta es la operación GET de /products/{id}, tomada del documento:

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

El primer comando guarda el documento completo, que empieza con openapi 3.1.0 e info.version 0.8.0. El 404 documentado apunta a una respuesta Problem, y la real coincide con ella:

```text
HTTP/1.1 404 Not Found
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 90
Cache-Control: no-store

{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}
```

## Errores comunes

Leer solo la respuesta 200 e ignorar los errores documentados. Confundir parámetros de ruta ({id}) con parámetros de query. No ver que un esquema con additionalProperties false rechaza campos desconocidos. Confiar en un contrato que nadie prueba contra la API en ejecución.

## Seguridad

Los contratos publicados también dicen a los atacantes lo que existe; nunca documentes por error endpoints internos o de administración en un contrato público, y nunca pongas credenciales reales ni nombres de hosts internos en los ejemplos.

## Actividad guiada

Con openapi.json, responde: qué operaciones aceptan un cuerpo en la solicitud, qué parámetro de query selecciona la paginación por cursor, qué estados puede devolver createProduct y qué exige el esquema ProductPage. Luego encuentra un recurso /lab del M06 que el documento no describe.

## Resumen

Un documento OpenAPI enumera rutas, operaciones, parámetros, cuerpos de solicitud, respuestas y esquemas compartidos; léelo desde la ruta hasta cada estado y sigue los enlaces $ref hasta los components.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Inspeccionar tráfico en las DevTools del navegador](../browser-devtools/README.es.md) · [Siguiente: Escribir un contrato OpenAPI](../openapi-writing/README.es.md)
