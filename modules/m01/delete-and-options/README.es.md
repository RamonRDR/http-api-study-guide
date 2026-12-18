# DELETE y OPTIONS

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Eliminar un recurso con DELETE y descubrir los métodos permitidos con OPTIONS

## Prerrequisitos

[PUT y PATCH](../put-and-patch/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales.

## Conceptos

DELETE pide al servidor que elimine el recurso de destino. Un éxito suele devolver 204 No Content. DELETE es idempotente: después del primer éxito el recurso ya no existe, así que repetir la solicitud deja el mismo estado, aunque esta API responda a la repetición con 404.

OPTIONS pregunta qué métodos admite un recurso. La respuesta los enumera en la cabecera Allow. La misma cabecera aparece en una respuesta 405 Method Not Allowed, así que el cliente siempre puede descubrir qué puede hacer.

## Ejemplos

Descubre, elimina dos veces y prueba un método que la colección no permite (curl.exe en Windows):

```bash
curl -i -X OPTIONS http://127.0.0.1:8080/products/6
curl -i -X DELETE http://127.0.0.1:8080/products/6
curl -i -X DELETE http://127.0.0.1:8080/products/6
curl -i -X DELETE http://127.0.0.1:8080/products
```

## Resultados esperados

La solicitud OPTIONS devuelve:

```text
HTTP/1.1 204 No Content
Server: InventoryPracticeAPI/0.5.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Cache-Control: no-store
Allow: GET, HEAD, PUT, PATCH, DELETE, OPTIONS
```

El primer DELETE devuelve HTTP/1.1 204 No Content sin cuerpo. El segundo devuelve HTTP/1.1 404 Not Found con `{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}`. El DELETE sobre la colección devuelve HTTP/1.1 405 Method Not Allowed con la cabecera Allow: GET, HEAD, POST, OPTIONS y `{"detail":"This resource does not support DELETE.","status":405,"title":"Method Not Allowed","type":"about:blank"}`.

## Errores comunes

Leer el 404 de un DELETE repetido como un fallo de idempotencia: el estado es el mismo, solo cambia la respuesta. Esperar un cuerpo en un 204. Enviar DELETE a la colección para borrarlo todo. Adivinar los métodos permitidos en lugar de preguntar con OPTIONS o leer Allow.

## Seguridad

DELETE es destructivo. La Practice API restaura los productos eliminados al reiniciarla, pero en sistemas reales una eliminación puede ser permanente: confirma antes el id exacto.

## Actividad guiada

Reinicia el servidor, elimina el producto 3 y pide GET /products para contar los elementos restantes. Luego envía OPTIONS a /health y compara su cabecera Allow con la de /products/1.

## Resumen

DELETE elimina un recurso y es idempotente; OPTIONS y la cabecera Allow le dicen al cliente qué métodos admite un recurso.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: PUT y PATCH](../put-and-patch/README.es.md) · [Siguiente: Métodos seguros, idempotentes y cacheables](../safe-idempotent-cacheable/README.es.md)
