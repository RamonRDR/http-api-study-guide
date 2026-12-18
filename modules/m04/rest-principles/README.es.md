# Principios y restricciones de REST

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar las restricciones de REST y lo que significan para una API HTTP

## Prerrequisitos

[Problem Details (RFC 9457)](../../m02/problem-details/README.es.md) y [Content types y negociación](../../m03/content-negotiation/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales. Pon entre comillas las URLs con ? o &, para que el shell las pase sin cambios.

## Conceptos

REST es un estilo de arquitectura con unas pocas restricciones. Cliente y servidor están separados. Toda solicitud es stateless: lleva todo lo que el servidor necesita, así que cualquier instancia del servidor puede responderla. Las respuestas indican si se pueden guardar en caché. Puede haber capas, como proxies, en medio sin que el cliente lo note. Y la interfaz es uniforme.

Interfaz uniforme significa que los recursos se identifican con URIs, se manipulan mediante representaciones como JSON, se describen con mensajes autodescriptivos (método, estado, media type, cabeceras) y se conectan con enlaces, para que un cliente siga un enlace next en lugar de construir URLs por su cuenta.

## Ejemplos

Lee un recurso, pregunta qué métodos admite una colección y sigue un enlace que da el servidor. En Windows, escribe curl.exe, usa comillas dobles en las URLs y envía los cuerpos JSON desde un archivo, como en la lección de POST.

```bash
curl -i http://127.0.0.1:8080/products/1
curl -i -X OPTIONS http://127.0.0.1:8080/products
curl -i 'http://127.0.0.1:8080/products?limit=2'
```

## Resultados esperados

El GET devuelve el producto 1, OPTIONS responde 204 No Content con Allow: GET, HEAD, POST, OPTIONS, y la solicitud paginada lleva un enlace a la página siguiente en el cuerpo y en la cabecera Link:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 304
Cache-Control: no-store
Link: </products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19>; rel="next"

{"count":2,"items":[{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"},{"category":"cables","id":2,"name":"HDMI cable 2 m","priceCents":2450,"quantity":45,"sku":"CBL-002"}],"limit":2,"next":"/products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19","total":6}
```

## Errores comunes

Llamar REST a cualquier JSON sobre HTTP. Guardar estado de sesión en el servidor entre solicitudes. Poner verbos en las URIs, como /getProducts. Ignorar los enlaces y fijar patrones de URL en los clientes.

## Seguridad

Stateless significa que cada solicitud lleva sus propias credenciales; los módulos siguientes muestran cómo enviarlas de forma segura. Estos ejemplos solo leen datos.

## Actividad guiada

Para cada restricción de REST, nombra algo de la Practice API que la cumple o la rompe. Luego explica qué gana un cliente al seguir el enlace next en lugar de calcular el siguiente offset.

## Resumen

REST restringe la interacción entre clientes y servidores: solicitudes stateless, respuestas cacheables, capas y una interfaz uniforme de URIs, representaciones, mensajes autodescriptivos y enlaces.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Recursos y diseño de URIs](../resources-and-uris/README.es.md)
