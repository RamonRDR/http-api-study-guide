# Cuerpo del mensaje y Content-Length

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar cómo se delimita el cuerpo y cuándo un mensaje no tiene cuerpo

## Prerrequisitos

[Campos de cabecera](../headers/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales.

## Conceptos

El receptor debe saber dónde termina un cuerpo. En HTTP/1.1 la forma habitual es Content-Length, el tamaño exacto del cuerpo en bytes (no en caracteres: una letra con tilde en UTF-8 ocupa dos bytes). La otra forma es Transfer-Encoding: chunked, que envía el cuerpo en trozos de tamaño anunciado.

Algunos mensajes nunca tienen cuerpo: las respuestas a HEAD, las respuestas con estado 204 No Content o 304 Not Modified y la mayoría de las solicitudes GET y DELETE. Una respuesta con estado 204 no envía cuerpo ni Content-Length.

La Practice API solo lee cuerpos de solicitud con un único Content-Length válido de hasta 1 MiB; un cuerpo chunked o roto se rechaza y la conexión se cierra.

## Ejemplos

Compara una respuesta con cuerpo y otra sin él (curl.exe en Windows):

```bash
curl -i http://127.0.0.1:8080/products/4
curl -i -X OPTIONS http://127.0.0.1:8080/products
```

## Resultados esperados

La primera respuesta anuncia el tamaño de su cuerpo:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.4.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 103
Cache-Control: no-store

{"category":"storage","id":4,"name":"Storage box large","priceCents":1590,"quantity":0,"sku":"STO-002"}
```

La respuesta a OPTIONS tiene estado 204, una cabecera Allow y ningún cuerpo, así que tampoco tiene Content-Type ni Content-Length:

```text
HTTP/1.1 204 No Content
Server: InventoryPracticeAPI/0.4.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Cache-Control: no-store
Allow: GET, HEAD, POST, OPTIONS
```

## Errores comunes

Contar caracteres en lugar de bytes al fijar Content-Length a mano. Enviar un Content-Length que no coincide con el cuerpo, lo que hace que el receptor espere o corte el mensaje. Esperar un cuerpo en una respuesta 204 o HEAD. Tratar un cuerpo vacío como un error.

## Seguridad

Un Content-Length incorrecto puede desincronizar una conexión, así que deja que curl lo calcule. La Practice API cierra la conexión cuando un cuerpo no se puede leer con seguridad.

## Actividad guiada

Mide el cuerpo de /products/4 con curl -s y un contador de bytes (wc -c en macOS y Linux) y compara el número con Content-Length. Luego ejecuta curl -i -X OPTIONS contra /products/1 y enumera lo que falta en comparación con una respuesta GET.

## Resumen

Content-Length delimita un cuerpo en bytes; las respuestas a HEAD, 204 y 304 no llevan cuerpo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Campos de cabecera](../headers/README.es.md) · [Siguiente: GET y HEAD](../get-and-head/README.es.md)
