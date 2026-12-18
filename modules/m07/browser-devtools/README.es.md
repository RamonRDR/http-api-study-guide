# Inspeccionar tráfico en las DevTools del navegador

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Inspeccionar solicitudes, respuestas y tiempos en el panel de red del navegador

## Prerrequisitos

[urllib de Python como cliente HTTP](../python-urllib/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales y contadores sin usar. Pon entre comillas las URLs con ? o &, para que el shell las pase sin cambios.

## Conceptos

Todo navegador tiene herramientas de desarrollo con un panel Network que registra cada solicitud HTTP que hace una página: método, URL, estado, cabeceras de ambos lados, cuerpo, tamaño y un desglose del tiempo. Es la forma más rápida de ver lo que un front-end web envía realmente a una API.

```text
Network panel column   What it shows
Name / Path            the request URL
Method, Status         GET, 200, 304 ...
Type / Initiator       fetch, document, script, and who started it
Size                   bytes transferred (small for 304 or compressed)
Time / Waterfall       DNS, connection, waiting (time to first byte), download
```

Dos funciones conectan el navegador con el resto de este módulo: la Console ejecuta llamadas fetch contra el propio origen de la página, y Copy as cURL convierte cualquier solicitud registrada en un comando curl, normalmente con muchas cabeceras extra que puedes quitar hasta dejar solo las que importan.

## Ejemplos

Sigue estos pasos en un navegador de tu propio ordenador; las comprobaciones de esta guía no pueden ejecutar un navegador.

```text
1. Inicia una Practice API nueva y abre http://127.0.0.1:8080/lab/cache/catalog en Chrome, Edge o Firefox.
2. Abre las DevTools (F12 o Ctrl+Shift+I; Cmd+Option+I en macOS) y selecciona el panel Network (Red).
3. Recarga la página (F5, no una recarga forzada). Selecciona la solicitud del catálogo y lee la pestaña Headers.
4. En el panel Console, ejecuta: fetch('/products?limit=2').then(r => r.json()).then(console.log)
5. Haz clic derecho en una solicitud del panel Network y elige Copy y luego Copy as cURL (bash).
```

Copy as cURL produce comandos como los dos primeros de abajo, con más cabeceras; el tercero es el fetch de la consola en curl. Se comprueban:

```bash
curl -i 'http://127.0.0.1:8080/lab/cache/catalog'
curl -i 'http://127.0.0.1:8080/lab/cache/catalog' -H 'If-None-Match: "catalog-v1"'
curl -s 'http://127.0.0.1:8080/products?limit=2'
```

## Resultados esperados

La primera carga muestra el estado 200 y luego la recarga muestra 304 Not Modified con un tamaño transferido pequeño, porque el navegador revalidó su copia en caché con If-None-Match. El comando copiado de la recarga da la misma respuesta:

```text
HTTP/1.1 304 Not Modified
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Cache-Control: public, max-age=300
ETag: "catalog-v1"
Last-Modified: Tue, 01 Dec 2026 09:00:00 GMT
```

El fetch imprime un objeto con items, count, total, limit y next, el mismo JSON que curl imprime como `{"count":2,"items":[{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"},{"category":"cables","id":2,"name":"HDMI cable 2 m","priceCents":2450,"quantity":45,"sku":"CBL-002"}],"limit":2,"next":"/products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19","total":6}`.

## Errores comunes

Probar con una recarga forzada o con Disable cache marcado y esperar 304. Leer la columna Size sin saber que es el tamaño transferido. Pegar un comando de Copy as cURL con cookies o tokens en un ticket. Olvidar que el fetch de la consola solo funciona en el origen de la página salvo que la API permita CORS.

## Seguridad

Copy as cURL incluye cookies y cabeceras Authorization de tu sesión real. Comparte solo copias de este servidor de práctica y quita las credenciales de cualquier otra antes de compartirla.

## Actividad guiada

Con el panel Network abierto, pide /lab/report y luego recarga con Disable cache marcado. Compara las columnas Size y Time con y sin compresión (el navegador siempre pide gzip) y explica qué muestra el Waterfall en la fase de espera.

## Resumen

El panel Network muestra cada solicitud y respuesta de una página, la Console puede enviar llamadas fetch y Copy as cURL convierte una solicitud del navegador en un comando reproducible.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: urllib de Python como cliente HTTP](../python-urllib/README.es.md) · [Siguiente: Leer un documento OpenAPI](../openapi-reading/README.es.md)
