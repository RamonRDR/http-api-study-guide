# Resilient Integration

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Diseñar una integración que resista timeouts, reintentos y entregas duplicadas

## Prerrequisitos

[Claves de idempotencia y reintentos seguros](../../modules/m04/idempotency-keys/README.es.md) y [Reintentos y backoff exponencial](../../modules/m06/retries-backoff/README.es.md) y [Webhooks y callbacks](../../modules/m06/webhooks/README.es.md).

Inicia una Practice API nueva (python practice-api/inventory_api.py) antes de la validación: los comandos suponen los datos originales y contadores sin usar, y se ejecutan en el orden mostrado. En Windows, escribe curl.exe; los comandos están escritos para bash, así que usa Git Bash o WSL con Windows PowerShell 5.1.

## Escenario

Un sistema de pedidos crea productos en la API de inventario y recibe de vuelta webhooks de inventario. La red entre ellos pierde respuestas, se vuelve lenta y a veces repite entregas. Vas a diseñar una integración que nunca cree un producto dos veces, abandone las llamadas lentas, reintente solo lo seguro y procese cada evento una sola vez.

## Instrucciones

Ejecuta los comandos de validación y registra lo que demuestra cada uno: el POST repetido con la misma Idempotency-Key, el 422 para la misma clave con otro cuerpo, el timeout del cliente, las dos respuestas 503 con Retry-After antes del éxito y la entrega duplicada del webhook.

Escribe design.md con: cuándo genera el cliente una Idempotency-Key y cuánto tiempo la guarda; el timeout de cada llamada; qué estados se reintentan, con backoff exponencial, tope y jitter, y cuáles nunca; y cómo se guardan los ids de webhook para que un duplicado se confirme pero no se procese de nuevo.

Añade un diagrama de secuencia en texto para un pedido: el POST agota el timeout, el cliente reintenta con la misma clave y más tarde llega un evento stock.low duplicado.

## Resultados esperados

Dos 201 para un solo producto, un 422, un timeout (curl termina con el código 28 y no imprime estado), dos 503, una recuperación y dos confirmaciones de webhook:

```text
Paso   Estado   Media type
1      201      application/json
2      201      application/json
3      422      application/problem+json
4      curl 28  -
5      503      application/problem+json
6      503      application/problem+json
7      200      application/json
8      200      application/json
9      200      application/json
```

El segundo POST devuelve el mismo producto con Idempotent-Replayed: true, así que el id 7 existe una sola vez. La tercera llamada a /lab/flaky devuelve `{"attempt":3,"message":"Recovered after 2 failed attempts."}`. La segunda entrega del webhook devuelve `{"duplicate":true,"id":"evt_0001","type":"stock.low"}`.

## Validación

Ejecuta estos comandos y compara cada estado y media type con la tabla de Resultados esperados. Cualquier diferencia indica que tus notas o tu entorno necesitan una segunda revisión; reinicia el servidor y ejecútalos de nuevo desde el principio.

```bash
curl -i -H 'Idempotency-Key: order-2026-0001' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl -i -H 'Idempotency-Key: order-2026-0001' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl -i -H 'Idempotency-Key: order-2026-0001' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":30}' http://127.0.0.1:8080/products
curl -i --max-time 1 'http://127.0.0.1:8080/lab/slow?delayMs=2500'
curl -i http://127.0.0.1:8080/lab/flaky
curl -i http://127.0.0.1:8080/lab/flaky
curl -i http://127.0.0.1:8080/lab/flaky
curl -i -H 'Content-Type: application/json' -H 'Webhook-Id: evt_0001' -H 'Webhook-Timestamp: 1798200000' -H 'Webhook-Signature: sha256=6f38f1604f8186a5669383221d34611e0f5a4b3aaf309baffa98b3a907e2b28f' -d '{"type":"stock.low","productId":3,"quantity":4}' http://127.0.0.1:8080/lab/webhooks
curl -i -H 'Content-Type: application/json' -H 'Webhook-Id: evt_0001' -H 'Webhook-Timestamp: 1798200000' -H 'Webhook-Signature: sha256=6f38f1604f8186a5669383221d34611e0f5a4b3aaf309baffa98b3a907e2b28f' -d '{"type":"stock.low","productId":3,"quantity":4}' http://127.0.0.1:8080/lab/webhooks
```

Cuando termines, compara tu trabajo con la [solución de referencia](solution/README.es.md).

## Rúbrica

Puntúa cada criterio como 0 (ausente), 1 (parcial) o 2 (completo); 8 o más de 10 aprueba.

- Las idempotency keys se generan por operación, se reutilizan al reintentar y nunca se comparten entre solicitudes distintas.
- Timeouts, condiciones de reintento, backoff, tope y jitter tienen números concretos, respetando Retry-After.
- Los errores 4xx distintos de 408 y 429 nunca se reintentan, y se explica el motivo.
- Se describe la deduplicación de webhooks por id, incluido qué se guarda y durante cuánto tiempo.
- El diagrama de secuencia es coherente con las respuestas observadas.

## Seguridad

Trabaja solo con la Practice API local en 127.0.0.1 y sus datos ficticios. No apuntes estos comandos a servicios reales y no pegues credenciales reales en tus notas.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Secure Access Workflow](../secure-access-workflow/README.es.md) · [Siguiente: API Review & Versioning Plan](../api-review-versioning/README.es.md)
