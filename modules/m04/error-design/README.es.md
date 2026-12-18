# Diseñar errores consistentes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Diseñar un modelo de error consistente en todos los endpoints

## Prerrequisitos

[Filtros, ordenación y búsqueda](../filtering-sorting/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales. Pon entre comillas las URLs con ? o &, para que el shell las pase sin cambios.

## Conceptos

Un modelo de error coherente permite a los clientes tratar cada fallo con el mismo código. Esta API responde a todo error con problem details: el mismo media type, los mismos miembros (type, title, status, detail), el estado repetido en el cuerpo y las cabeceras que exige el estado, como Allow en el 405.

Elige el estado según quién debe actuar: 400 para solicitudes ilegibles o parámetros incorrectos, 404 para recursos desconocidos, 405 para métodos equivocados, 409 para conflictos con el estado, 415 para cuerpos no admitidos y 422 para contenido inválido. Mantén el detail específico, corto y seguro, y documenta cada error que puede devolver un endpoint.

## Ejemplos

Cuatro fallos distintos en tres endpoints. En Windows, escribe curl.exe, usa comillas dobles en las URLs y envía los cuerpos JSON desde un archivo, como en la lección de POST.

```bash
curl -i http://127.0.0.1:8080/products/99
curl -i -X DELETE http://127.0.0.1:8080/products
curl -i 'http://127.0.0.1:8080/products?limit=abc'
curl -i -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"priceCents":-5}' http://127.0.0.1:8080/products/1
```

## Resultados esperados

Todas las respuestas tienen Content-Type: application/problem+json y los mismos cuatro miembros. La respuesta 405 además enumera los métodos permitidos:

```text
HTTP/1.1 405 Method Not Allowed
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 114
Cache-Control: no-store
Allow: GET, HEAD, POST, OPTIONS

{"detail":"This resource does not support DELETE.","status":405,"title":"Method Not Allowed","type":"about:blank"}
```

Las demás devuelven `{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}`, `{"detail":"Parameter limit must be an integer from 1 to 100.","status":400,"title":"Bad Request","type":"about:blank"}` y `{"detail":"Field priceCents must be an integer from 0 to 100000000.","status":422,"title":"Unprocessable Content","type":"about:blank"}`.

## Errores comunes

Devolver 200 con un indicador de error en el cuerpo. Usar una forma de error distinta por endpoint. Filtrar stack traces o SQL en detail. Informar de todo problema como 400 o de todo problema como 500.

## Seguridad

Los mensajes de error no deben revelar si existe un recurso oculto ni detallar por qué falló la autenticación; esa información ayuda a los atacantes.

## Actividad guiada

Escribe los problem details que devolvería un endpoint de pedidos ficticio para un pedido desconocido, un pedido cancelado que no puede cambiar y una cantidad inválida. Elige el estado de cada uno y justifícalo.

## Resumen

Una sola forma de error, el estado adecuado para quien debe actuar y detalles específicos pero seguros hacen que los errores sean previsibles.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Filtros, ordenación y búsqueda](../filtering-sorting/README.es.md) · [Siguiente: Versionado y evolución](../versioning/README.es.md)
