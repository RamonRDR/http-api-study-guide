# Compresión y tamaño del payload

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Negociar compresión y reducir el tamaño del payload

## Prerrequisitos

[ETags y solicitudes condicionales](../conditional-requests/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales y contadores sin usar. Pon entre comillas las URLs con ? o &, para que el shell las pase sin cambios.

## Conceptos

Los formatos de texto como JSON se comprimen bien. El cliente indica en Accept-Encoding las codificaciones que sabe decodificar; el servidor puede comprimir el cuerpo y dice cómo en Content-Encoding. Como la misma URL pasa a tener varias representaciones, el servidor envía Vary: Accept-Encoding para que las cachés no entreguen un cuerpo comprimido a un cliente que no puede leerlo.

```text
Content-Encoding   Notes
gzip               supported almost everywhere
br                 Brotli: smaller text, common in browsers and CDNs
zstd               fast, newer; check client support
identity           no compression (the default)
```

Un servidor que comprime al vuelo a menudo no conoce el tamaño final de antemano, así que en lugar de Content-Length envía el cuerpo en fragmentos con Transfer-Encoding: chunked. La compresión consume CPU y ayuda poco con cuerpos pequeños o ya comprimidos (imágenes, archivos comprimidos). El payload también se reduce enviando menos: paginación, selección de campos y omisión de campos que no se usan.

## Ejemplos

Pide el informe de inventario de tres maneras: sin pedir compresión, con la opción --compressed de curl (curl envía Accept-Encoding y descomprime la respuesta por ti) y rechazando gzip explícitamente con q=0. En Windows, escribe curl.exe y usa comillas dobles en las URLs y las cabeceras.

```bash
curl -i http://127.0.0.1:8080/lab/report
curl -i --compressed http://127.0.0.1:8080/lab/report
curl -i -H 'Accept-Encoding: gzip;q=0' http://127.0.0.1:8080/lab/report
```

## Resultados esperados

La primera y la tercera respuesta son idénticas y sin comprimir, con Content-Length y Vary; el informe JSON sigue a estas cabeceras y no se repite aquí:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 415
Cache-Control: no-store
Vary: Accept-Encoding
```

Con --compressed el servidor envía gzip en fragmentos; curl imprime las cabeceras recibidas y luego el cuerpo descomprimido, el mismo informe de 415 bytes:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Encoding: gzip
Transfer-Encoding: chunked
Cache-Control: no-store
Vary: Accept-Encoding
```

## Errores comunes

Enviar Accept-Encoding: gzip a mano sin --compressed y luego imprimir datos binarios en la terminal. Olvidar Vary: Accept-Encoding, de modo que una caché entrega gzip a un cliente que no lo pidió. Comprimir respuestas diminutas o imágenes JPEG. Medir el tamaño del payload antes de la compresión y sacar conclusiones sobre la red.

## Seguridad

Comprimir respuestas que mezclan secretos con texto controlado por un atacante puede filtrar el secreto a través del tamaño comprimido (el ataque BREACH sobre HTTPS). Evita comprimir esas respuestas o mantén los secretos fuera de ellas.

## Actividad guiada

Compara las dos descargas con curl -s -o report.json -w '%{size_download}' y lo mismo añadiendo --compressed, y calcula el ahorro en porcentaje. Luego enumera tres formas de reducir el tamaño del listado /products sin compresión.

## Resumen

Accept-Encoding y Content-Encoding negocian la compresión, Vary: Accept-Encoding mantiene correctas las cachés, y los payloads más pequeños también vienen de enviar solo los datos que el cliente necesita.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: ETags y solicitudes condicionales](../conditional-requests/README.es.md) · [Siguiente: Timeouts](../timeouts/README.es.md)
