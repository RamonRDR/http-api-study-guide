# GET y HEAD

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Obtener un recurso con GET e inspeccionar solo sus metadatos con HEAD

## Prerrequisitos

[Cuerpo del mensaje y Content-Length](../message-body/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales.

## Conceptos

GET pide la representación actual de un recurso. No debe cambiar nada en el servidor, así que se puede repetir, guardar en marcadores y almacenar en caché.

HEAD pide exactamente la misma respuesta que GET, sin el cuerpo. Úsalo para comprobar que un recurso existe, leer su tamaño o tipo, o probar una URL sin coste. El estado y las cabeceras, incluido Content-Length, son los que devolvería un GET.

Con curl, una URL sola envía GET y -I envía HEAD. No uses -X HEAD: curl se quedaría esperando un cuerpo que nunca llega.

## Ejemplos

Un GET, un HEAD para el mismo producto y un HEAD para un producto que no existe (curl.exe en Windows):

```bash
curl -i http://127.0.0.1:8080/products/6
curl -I http://127.0.0.1:8080/products/6
curl -I http://127.0.0.1:8080/products/42
```

## Resultados esperados

El GET devuelve el estado 200 con Content-Length: 96 y el cuerpo `{"category":"tools","id":6,"name":"Cable tester","priceCents":5490,"quantity":7,"sku":"TOL-002"}`. El primer HEAD devuelve la misma línea de estado y las mismas cabeceras, sin cuerpo:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.3.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 96
Cache-Control: no-store
```

El HEAD para el producto 42 devuelve HTTP/1.1 404 Not Found con Content-Type: application/problem+json y, de nuevo, sin cuerpo.

## Errores comunes

Usar -X HEAD en lugar de -I y esperar para siempre. Esperar que HEAD devuelva un cuerpo. Usar GET para modificar datos, por ejemplo una URL como /products/6/delete: los enlaces y los robots pueden seguirla. Olvidar que un 404 de HEAD no tiene cuerpo que explique el error.

## Seguridad

GET y HEAD son de solo lectura en la Practice API, así que puedes repetirlos libremente.

## Actividad guiada

Usa HEAD para averiguar el Content-Length de /products y de /products/1 sin descargarlos y luego confirma ambos números con GET. Explica por qué una herramienta de monitoreo podría preferir HEAD para los health checks.

## Resumen

GET obtiene una representación sin efectos secundarios; HEAD devuelve el mismo estado y las mismas cabeceras, sin el cuerpo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Cuerpo del mensaje y Content-Length](../message-body/README.es.md) · [Siguiente: POST](../post/README.es.md)
