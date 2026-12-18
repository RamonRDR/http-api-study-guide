# Claves de idempotencia y reintentos seguros

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar claves de idempotencia para que las solicitudes POST repetidas sean seguras

## Prerrequisitos

[Versionado y evolución](../versioning/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales. Pon entre comillas las URLs con ? o &, para que el shell las pase sin cambios.

## Conceptos

POST no es idempotente: si se pierde una respuesta y el cliente reintenta, el servidor puede crear el elemento dos veces. Una clave de idempotencia lo resuelve: el cliente envía una cabecera Idempotency-Key única con la solicitud, y el servidor recuerda el resultado de esa clave. Un reintento con la misma clave y el mismo cuerpo recibe la respuesta guardada en lugar de una segunda creación.

Esta API marca las respuestas repetidas con Idempotent-Replayed: true, responde 422 cuando se reutiliza una clave con otro cuerpo, acepta de 1 a 255 caracteres ASCII visibles y solo recuerda las creaciones correctas, para que una solicitud fallida pueda corregirse y reenviarse con la misma clave. Genera una clave aleatoria nueva, como un UUID, para cada operación nueva.

## Ejemplos

Crea con una clave, reintenta, reutiliza la clave con otro cuerpo, envía una clave inválida y cuenta los productos. En Windows, escribe curl.exe, usa comillas dobles en las URLs y envía los cuerpos JSON desde un archivo, como en la lección de POST.

```bash
curl -i -H 'Idempotency-Key: order-2026-0001' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl -i -H 'Idempotency-Key: order-2026-0001' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl -i -H 'Idempotency-Key: order-2026-0001' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":30}' http://127.0.0.1:8080/products
curl -i -H 'Idempotency-Key: order 1' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl -i 'http://127.0.0.1:8080/products?q=crimper'
```

## Resultados esperados

La primera solicitud devuelve 201 con el producto 7. El reintento devuelve la misma respuesta sin crear nada:

```text
HTTP/1.1 201 Created
Server: InventoryPracticeAPI/0.5.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 98
Cache-Control: no-store
Location: /products/7
Idempotent-Replayed: true

{"category":"tools","id":7,"name":"Cable crimper","priceCents":2990,"quantity":25,"sku":"TOL-003"}
```

El cuerpo modificado devuelve 422 con `{"detail":"This Idempotency-Key was already used with a different request.","status":422,"title":"Unprocessable Content","type":"about:blank"}`, la clave con un espacio devuelve 400, y la búsqueda encuentra exactamente una crimpadora: `{"count":1,"items":[{"category":"tools","id":7,"name":"Cable crimper","priceCents":2990,"quantity":25,"sku":"TOL-003"}]}`.

## Errores comunes

Reutilizar una clave para operaciones distintas. Generar la clave en cada reintento, lo que la anula. Reintentar un POST sin clave tras un timeout. Esperar que el servidor recuerde las claves para siempre; los servicios reales las caducan.

## Seguridad

Las claves que guarda esta API viven en memoria y desaparecen al reiniciar. Los servicios reales deben separar las claves por cliente para que un cliente no reciba la respuesta de otro.

## Actividad guiada

Simula una respuesta perdida: envía un POST con una clave, haz como si no hubieras visto la respuesta y reintenta tres veces. Luego explica qué habría pasado sin la clave y diseña la clave que debería enviar una app móvil cuando el usuario pulsa Comprar dos veces.

## Resumen

Una Idempotency-Key hace seguro reintentar un POST: la misma clave y el mismo cuerpo repiten el primer resultado; otro cuerpo con la misma clave se rechaza.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Versionado y evolución](../versioning/README.es.md)
