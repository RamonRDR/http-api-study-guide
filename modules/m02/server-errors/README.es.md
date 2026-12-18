# 5xx Errores del servidor

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reconocer 500, 502, 503 y 504 y decidir si tiene sentido reintentar

## Prerrequisitos

[4xx Errores del cliente](../client-errors/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales. El recurso /lab/status existe solo para practicar: responde con el código de estado de su ruta.

## Conceptos

Una respuesta 5xx indica que el servidor falló en una solicitud que pudo ser válida. 500 Internal Server Error: un fallo inesperado. 502 Bad Gateway: un proxy o gateway recibió una respuesta inválida del servidor que tiene detrás. 503 Service Unavailable: sobrecarga temporal o mantenimiento, a menudo con Retry-After. 504 Gateway Timeout: un gateway dejó de esperar al servidor que tiene detrás.

Reintentar o no depende del método y del código. Reintentar una solicitud segura o idempotente tras 502, 503 o 504 suele ser razonable, con una espera creciente y un límite; reintentar un POST puede duplicar un trabajo que en realidad tuvo éxito detrás del gateway.

## Ejemplos

Pide al lab cada error de servidor (curl.exe en Windows):

```bash
curl -i http://127.0.0.1:8080/lab/status/500
curl -i http://127.0.0.1:8080/lab/status/502
curl -i http://127.0.0.1:8080/lab/status/503
curl -i http://127.0.0.1:8080/lab/status/504
```

## Resultados esperados

Cada solicitud devuelve su línea de estado, como HTTP/1.1 502 Bad Gateway, con un cuerpo de problem details cuyo title coincide con la frase. Solo la respuesta 503 añade una pista sobre cuándo volver a intentarlo:

```text
HTTP/1.1 503 Service Unavailable
Server: InventoryPracticeAPI/0.6.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 112
Cache-Control: no-store
Retry-After: 30

{"detail":"The lab simulated this status code.","status":503,"title":"Service Unavailable","type":"about:blank"}
```

## Errores comunes

Culpar a tu propia solicitud de un 5xx sin comprobarlo: un 500 es un error del servidor. Reintentar de inmediato y para siempre, lo que convierte una caída en una avalancha. Reintentar un POST tras un 504 sin clave de idempotencia. Mostrar stack traces de respuestas 500 a los usuarios finales.

## Seguridad

Estas respuestas son simuladas. Un servidor real no debe filtrar detalles internos, como rutas de archivos o consultas, en sus cuerpos 5xx.

## Actividad guiada

Para cada uno de los cuatro códigos, decide si un cliente debería reintentar un GET, un PUT y un POST, y tras cuánto tiempo. Usa el valor de Retry-After del 503 en tu respuesta.

## Resumen

Los códigos 5xx son fallos del servidor; reintenta solo las solicitudes que se pueden repetir sin riesgo, con espera creciente, y respeta Retry-After.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: 4xx Errores del cliente](../client-errors/README.es.md) · [Siguiente: Problem Details (RFC 9457)](../problem-details/README.es.md)
