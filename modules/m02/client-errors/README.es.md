# 4xx Errores del cliente

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Diagnosticar respuestas 400, 401, 403, 404, 405, 409, 415, 422 y 429

## Prerrequisitos

[3xx Redirección](../redirects/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales. El recurso /lab/status existe solo para practicar: responde con el código de estado de su ruta.

## Conceptos

Una respuesta 4xx indica que el servidor no procesará la solicitud tal como se envió. Normalmente la solicitud debe cambiar; 429 es la excepción, en la que la misma solicitud puede tener éxito tras una pausa. 400 Bad Request: sintaxis o parámetros mal formados. 401 Unauthorized: credenciales ausentes o inválidas, con una cabecera WWW-Authenticate que indica cómo autenticarse. 403 Forbidden: autenticado, pero sin permiso. 404 Not Found: no existe el recurso. 405 Method Not Allowed: método incorrecto, con Allow.

409 Conflict: la solicitud choca con el estado actual, como un sku duplicado. 415 Unsupported Media Type: el servidor no acepta el Content-Type del cuerpo. 422 Unprocessable Content: datos bien formados pero inválidos. 429 Too Many Requests: reduce el ritmo, a menudo con Retry-After.

## Ejemplos

Dos errores reales del recurso de productos y tres simulados (en Windows pon el JSON en un archivo y usa curl.exe):

```bash
curl -i -H 'Content-Type: text/plain' -d 'hello' http://127.0.0.1:8080/products
curl -i -X PUT -H 'Content-Type: application/json' -d '{"quantity":1}' http://127.0.0.1:8080/products/1
curl -i http://127.0.0.1:8080/lab/status/401
curl -i http://127.0.0.1:8080/lab/status/403
curl -i http://127.0.0.1:8080/lab/status/429
```

## Resultados esperados

El POST con text/plain devuelve HTTP/1.1 415 Unsupported Media Type con `{"detail":"Send the body as application/json.","status":415,"title":"Unsupported Media Type","type":"about:blank"}`. El PUT incompleto devuelve 422 con `{"detail":"Missing field: sku.","status":422,"title":"Unprocessable Content","type":"about:blank"}`. La respuesta 401 le dice al cliente cómo autenticarse:

```text
HTTP/1.1 401 Unauthorized
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 105
Cache-Control: no-store
WWW-Authenticate: Bearer realm="practice-api"

{"detail":"The lab simulated this status code.","status":401,"title":"Unauthorized","type":"about:blank"}
```

La respuesta 403 no tiene cabecera WWW-Authenticate, y la respuesta 429 lleva Retry-After: 30 con `{"detail":"The lab simulated this status code.","status":429,"title":"Too Many Requests","type":"about:blank"}`.

## Errores comunes

Confundir 401 y 403: 401 significa quién eres, 403 significa no puedes. Devolver 404 para ocultar un recurso a usuarios sin permiso es una decisión deliberada, no un accidente. Repetir sin cambios un 4xx que no sea 429: volverá a fallar. Ignorar Retry-After en un 429 y empeorar el límite de tasa.

## Seguridad

Las respuestas 401, 403 y 429 de aquí son simuladas; la Practice API no tiene credenciales hasta el módulo de seguridad.

## Actividad guiada

Produce un 400, un 404, un 405 y un 409 reales en el recurso de productos con comandos de las lecciones del M01. Para cada uno, escribe qué parte de la solicitud cambiarías para tener éxito.

## Resumen

Los códigos 4xx piden al cliente que cambie la solicitud, o que espere, en el caso del 429; 401 y 403, 409 y 422, y 429 con Retry-After apuntan cada uno a una corrección distinta.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: 3xx Redirección](../redirects/README.es.md) · [Siguiente: 5xx Errores del servidor](../server-errors/README.es.md)
