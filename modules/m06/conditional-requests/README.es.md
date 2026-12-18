# ETags y solicitudes condicionales

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar ETag, If-None-Match e If-Match para revalidación y protección contra actualizaciones perdidas

## Prerrequisitos

[Directivas Cache-Control](../cache-control/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales y contadores sin usar. Pon entre comillas las URLs con ? o &, para que el shell las pase sin cambios.

## Conceptos

Un ETag es una etiqueta opaca de versión de una representación, enviada como texto entre comillas ("settings-v1"); el prefijo W/ marca un ETag débil, que solo promete contenido equivalente. Los clientes lo devuelven en cabeceras condicionales y el servidor evalúa la condición antes de hacer el trabajo.

```text
Request header       Compared with     Used for                  When it fails
If-None-Match        ETag (weak)       revalidating a cache      304 Not Modified (GET)
If-Modified-Since    Last-Modified     revalidating a cache      304 Not Modified (GET)
If-Match             ETag (strong)     safe updates              412 Precondition Failed
(none on a write)    -                 servers that require one  428 Precondition Required
```

Las lecturas usan If-None-Match (o If-Modified-Since con la fecha de Last-Modified): si la versión aún coincide, la respuesta es 304 Not Modified sin cuerpo. Las escrituras usan If-Match para evitar actualizaciones perdidas: si alguien cambió el recurso después de tu lectura, el ETag ya no coincide y el servidor rechaza con 412 Precondition Failed en lugar de sobrescribir su cambio. Un servidor puede exigir la condición y responder 428 Precondition Required cuando falta.

## Ejemplos

Revalida el catálogo por ETag y por fecha. Luego lee la configuración, intenta una escritura sin condición, escribe con el ETag leído y repite esa escritura como si un segundo cliente todavía tuviera el ETag antiguo. Estos comandos están escritos para bash. PowerShell 7.3 o posterior pasa a curl.exe los valores entre comillas simples con sus comillas dobles internas intactas; Windows PowerShell 5.1 elimina esas comillas internas, así que usa Git Bash o WSL en él.

```bash
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
curl -i -H 'If-Modified-Since: Tue, 01 Dec 2026 09:00:00 GMT' http://127.0.0.1:8080/lab/cache/catalog
curl -i http://127.0.0.1:8080/lab/settings
curl -i -X PUT -H 'Content-Type: application/json' -d '{"lowStockThreshold":8}' http://127.0.0.1:8080/lab/settings
curl -i -X PUT -H 'Content-Type: application/json' -H 'If-Match: "settings-v1"' -d '{"lowStockThreshold":8}' http://127.0.0.1:8080/lab/settings
curl -i -X PUT -H 'Content-Type: application/json' -H 'If-Match: "settings-v1"' -d '{"lowStockThreshold":10}' http://127.0.0.1:8080/lab/settings
```

## Resultados esperados

Ambas revalidaciones devuelven 304 sin cuerpo. La configuración devuelve `{"lowStockThreshold":5}` con ETag: "settings-v1" y Cache-Control: no-cache. La escritura sin condición se rechaza:

```text
HTTP/1.1 428 Precondition Required
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 126
Cache-Control: no-store

{"detail":"Send If-Match with the ETag from your last GET.","status":428,"title":"Precondition Required","type":"about:blank"}
```

La escritura condicional devuelve `{"lowStockThreshold":8}` con el nuevo ETag "settings-v2". La segunda escritura todavía lleva "settings-v1", así que se rechaza y nada cambia:

```text
HTTP/1.1 412 Precondition Failed
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 130
Cache-Control: no-store
ETag: "settings-v2"

{"detail":"The settings changed since that ETag; GET them again.","status":412,"title":"Precondition Failed","type":"about:blank"}
```

## Errores comunes

Enviar el ETag sin sus comillas dobles. Usar un ETag débil con If-Match, que exige coincidencia fuerte. Tratar el 412 como un error en lugar de volver a leer el recurso, combinar los cambios y reintentar. Generar ETags a partir de datos que cambian en cada solicitud, como una marca de tiempo, de modo que nada coincide nunca.

## Seguridad

Las actualizaciones perdidas destruyen en silencio el trabajo de otras personas. Todo recurso editado por más de una persona o proceso merece If-Match; vuelve a leer y decide, nunca repitas un 412 a ciegas con el nuevo ETag.

## Actividad guiada

Dos administradores abren la configuración a la vez y ambos parten de "settings-v1". Escribe la secuencia de solicitudes y respuestas cuando el primero guarda 8 y el segundo guarda 12, y di qué debería ver el segundo administrador. Luego explica por qué If-None-Match usa comparación débil e If-Match usa comparación fuerte.

## Resumen

Los ETag identifican versiones. If-None-Match e If-Modified-Since permiten revalidaciones baratas con 304; If-Match hace seguras las escrituras, con 412 para una versión obsoleta y 428 cuando falta la condición.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Directivas Cache-Control](../cache-control/README.es.md) · [Siguiente: Compresión y tamaño del payload](../compression/README.es.md)
