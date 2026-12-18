# Fundamentos de caché HTTP

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar frescura, validación y dónde están las cachés HTTP

## Prerrequisitos

[Representaciones y nombres de campos](../../m04/representations/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales y contadores sin usar. Pon entre comillas las URLs con ? o &, para que el shell las pase sin cambios.

## Conceptos

Una caché HTTP guarda respuestas para que una solicitud posterior se atienda sin rehacer todo el trabajo. Hay cachés en el navegador, en proxies y CDN compartidos y en gateways delante de una API. Ahorran tiempo, ancho de banda y carga del servidor, pero solo cuando el servidor dice cuánto tiempo sigue siendo válida una respuesta.

```text
Cache                 Where it lives                    Stores responses for
private (browser)     on the user's device              that user only
shared (proxy, CDN)   between many clients and server   every client that asks
gateway / reverse     in front of the API, same owner   every client that asks
```

Dos ideas deciden lo que hace una caché. Frescura: mientras una respuesta guardada está fresca (Cache-Control: max-age), la caché responde sola. Validación: cuando queda obsoleta, la caché pregunta al servidor si cambió, enviando el validador que guardó (un ETag o una fecha Last-Modified). Si nada cambió, el servidor responde 304 Not Modified sin cuerpo y la caché reutiliza su copia.

```text
time 0      response stored (Cache-Control: max-age=300)
0 to 300 s  fresh: the cache answers without asking the server
after 300 s stale: the cache revalidates with If-None-Match
            304 Not Modified -> fresh again, body reused
            200 OK           -> new body stored
```

## Ejemplos

Lee el catálogo, que el servidor permite guardar en caché, luego un producto, que no lo permite; por último revalida el catálogo con el ETag recibido. Estos comandos están escritos para bash. PowerShell 7.3 o posterior pasa a curl.exe los valores entre comillas simples con sus comillas dobles internas intactas; Windows PowerShell 5.1 elimina esas comillas internas, así que usa Git Bash o WSL en él.

```bash
curl -i http://127.0.0.1:8080/lab/cache/catalog
curl -i http://127.0.0.1:8080/products/1
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

## Resultados esperados

El catálogo llega con frescura y validadores:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 67
Cache-Control: public, max-age=300
ETag: "catalog-v1"
Last-Modified: Tue, 01 Dec 2026 09:00:00 GMT

{"catalog":"winter-2026","categories":["cables","storage","tools"]}
```

El producto tiene el mismo tipo de cuerpo, pero Cache-Control: no-store, así que ninguna caché puede guardarlo. La revalidación recibe 304 con los mismos validadores y sin cuerpo:

```text
HTTP/1.1 304 Not Modified
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Cache-Control: public, max-age=300
ETag: "catalog-v1"
Last-Modified: Tue, 01 Dec 2026 09:00:00 GMT
```

## Errores comunes

Suponer que la ausencia de Cache-Control significa sin caché: las cachés pueden entonces estimar una vigencia a partir de Last-Modified. Guardar en caché respuestas que dependen del usuario sin private ni Vary. Olvidar que un 304 no tiene cuerpo y tratarlo como un resultado vacío.

## Seguridad

Una caché compartida que guarda una respuesta personal o autenticada puede mostrársela al siguiente cliente. Ante la duda, marca las respuestas con datos personales como no-store o private.

## Actividad guiada

Para cada una de las tres respuestas anteriores, di si un navegador puede guardarla, cuánto tiempo está fresca y cómo se revalidaría. Luego explica qué haría una CDN con el catálogo durante los primeros 300 segundos y después.

## Resumen

Las cachés reutilizan respuestas mientras están frescas y las revalidan con ETag o Last-Modified cuando quedan obsoletas; un 304 confirma que la copia guardada sigue siendo buena.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Directivas Cache-Control](../cache-control/README.es.md)
