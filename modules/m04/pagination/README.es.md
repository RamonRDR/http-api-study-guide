# Paginación

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar paginación por offset y por cursor y recorrer todas las páginas de una colección

## Prerrequisitos

[Representaciones y nombres de campos](../representations/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales. Pon entre comillas las URLs con ? o &, para que el shell las pase sin cambios.

## Conceptos

Las colecciones grandes se devuelven por páginas. La paginación por offset (limit y offset) es sencilla y permite saltar a cualquier página, pero las páginas se desplazan cuando se añaden o eliminan elementos entre solicitudes, así que pueden saltarse o repetirse elementos. La paginación por cursor devuelve un token opaco que marca el último elemento visto; la página siguiente empieza justo después, cambie lo que cambie antes.

En esta API, limit (de 1 a 100, por defecto 20) activa la paginación. Con offset, los enlaces next usan offsets; si no, llevan un cursor. La página informa count, total y limit, y next es null en la última página. La misma URL next se envía en una cabecera Link con rel=next. Trata los cursores como opacos y sigue next hasta que sea null.

## Ejemplos

Dos páginas por cursor, dos por offset y un limit inválido:

```bash
curl -i 'http://127.0.0.1:8080/products?limit=2'
curl -i 'http://127.0.0.1:8080/products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19'
curl -i 'http://127.0.0.1:8080/products?limit=2&offset=2'
curl -i 'http://127.0.0.1:8080/products?limit=2&offset=4'
curl -i 'http://127.0.0.1:8080/products?limit=101'
```

## Resultados esperados

La primera página:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.6.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 304
Cache-Control: no-store
Link: </products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19>; rel="next"

{"count":2,"items":[{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"},{"category":"cables","id":2,"name":"HDMI cable 2 m","priceCents":2450,"quantity":45,"sku":"CBL-002"}],"limit":2,"next":"/products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19","total":6}
```

Seguir el cursor devuelve los productos 3 y 4 con un nuevo cursor. Las páginas por offset devuelven los productos 3 y 4, y luego 5 y 6 con next en null y sin cabecera Link. limit=101 devuelve 400 con `{"detail":"Parameter limit must be an integer from 1 to 100.","status":400,"title":"Bad Request","type":"about:blank"}`.

## Errores comunes

Decodificar o construir cursores en el cliente. Parar cuando una página tiene menos elementos que el limit en lugar de cuando next es null. Usar offsets grandes en tablas grandes, que se vuelve más lento. Suponer que total no cambia mientras paginas.

## Seguridad

Limita siempre el tamaño de página en el servidor; una página sin límite es una forma fácil de sobrecargar un servicio.

## Actividad guiada

Reinicia el servidor, lee la primera página por cursor, elimina el producto 1, luego sigue el cursor y pide también limit=2 y offset=2. Explica por qué la página por offset se salta el producto 3 y la de cursor no.

## Resumen

Las páginas por offset son sencillas pero se desplazan cuando cambian los datos; las páginas por cursor continúan tras el último elemento visto. Sigue next hasta que sea null.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Representaciones y nombres de campos](../representations/README.es.md) · [Siguiente: Filtros, ordenación y búsqueda](../filtering-sorting/README.es.md)
