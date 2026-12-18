# Reintentos y backoff exponencial

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Decidir cuándo reintentar y aplicar backoff exponencial con jitter

## Prerrequisitos

[Timeouts](../timeouts/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales y contadores sin usar. Pon entre comillas las URLs con ? o &, para que el shell las pase sin cambios.

## Conceptos

Algunos fallos son temporales: una conexión caída, un timeout, 502, 503 o 504 mientras un servicio se reinicia, o 429 cuando se alcanza un límite. Reintentarlos puede convertir un fallo en un éxito. Otros son permanentes: reintentar 400, 401, 403, 404 o 422 envía el mismo error otra vez.

```text
Retry?                                  Status or error
yes, with backoff                      connection errors, timeouts, 502, 503, 504
yes, after Retry-After                 429, 503 with Retry-After
only if idempotent (or with a key)     the same failures on POST or PATCH
no                                     400, 401, 403, 404, 409, 412, 422
```

Los reintentos no deben empeorar las cosas. El backoff exponencial duplica la espera tras cada intento fallido, hasta un tope, y se detiene tras unos pocos intentos. El jitter hace aleatoria cada espera dentro de ese rango, para que miles de clientes que fallaron juntos no vuelvan todos en el mismo instante. Cuando el servidor envía Retry-After, espera al menos ese tiempo.

```text
attempt  base delay (0.5 s * 2^n, cap 8 s)  with full jitter
1        0.5 s                              random 0 to 0.5 s
2        1 s                                random 0 to 1 s
3        2 s                                random 0 to 2 s
4        4 s                                random 0 to 4 s
5        8 s                                random 0 to 8 s, then give up
```

## Ejemplos

El recurso de práctica falla dos veces con 503 y luego se recupera; su contador se reinicia con el servidor. Envía la misma solicitud tres veces, con una pausa de un segundo aproximadamente entre ellas, como pide Retry-After. En Windows, escribe curl.exe y usa comillas dobles en las URLs y las cabeceras.

```bash
curl -i http://127.0.0.1:8080/lab/flaky
curl -i http://127.0.0.1:8080/lab/flaky
curl -i http://127.0.0.1:8080/lab/flaky
```

## Resultados esperados

Los dos primeros intentos se rechazan con la misma respuesta:

```text
HTTP/1.1 503 Service Unavailable
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 138
Cache-Control: no-store
Retry-After: 1

{"detail":"The practice service is temporarily unavailable; retry later.","status":503,"title":"Service Unavailable","type":"about:blank"}
```

El tercero devuelve `{"attempt":3,"message":"Recovered after 2 failed attempts."}`. Un cliente con backoff habría esperado al menos 1 segundo, luego al menos 1 segundo más (Retry-After prevalece sobre un backoff menor), y habría tenido éxito sin que nadie lo notara.

## Errores comunes

Reintentar de inmediato en un bucle cerrado. Reintentar para siempre. Reintentar cualquier error, incluidos 400 y 422. Reintentar escrituras no idempotentes sin Idempotency-Key. Reintentar en todas las capas (navegador, gateway, servicio), lo que multiplica los intentos.

## Seguridad

Los reintentos agresivos de muchos clientes pueden mantener caído un servicio que se está recuperando; es una denegación de servicio autoinfligida. Limita los intentos, añade jitter y respeta Retry-After.

## Actividad guiada

Escribe pseudocódigo para una función que llama a /lab/flaky con un máximo de cuatro intentos, full jitter, una base de 0,5 segundos y soporte de Retry-After, y que se detiene ante los errores que no deben reintentarse. Luego calcula la espera total más larga que tu función puede producir.

## Resumen

Reintenta solo fallos temporales y solicitudes idempotentes, con backoff exponencial limitado, jitter y respeto a Retry-After.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Timeouts](../timeouts/README.es.md) · [Siguiente: Webhooks y callbacks](../webhooks/README.es.md)
