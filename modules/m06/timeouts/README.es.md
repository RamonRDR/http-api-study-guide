# Timeouts

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Definir timeouts de conexión y totales y explicar qué ocurre cuando vencen

## Prerrequisitos

[Compresión y tamaño del payload](../compression/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales y contadores sin usar. Pon entre comillas las URLs con ? o &, para que el shell las pase sin cambios.

## Conceptos

Un timeout es lo máximo que un cliente acepta esperar. Sin él, una solicitud a un servidor que nunca responde puede colgar un programa, retener una conexión y bloquear las siguientes solicitudes para siempre. Define al menos dos: un timeout de conexión corto para alcanzar el servidor y un timeout total para todo el intercambio.

```text
Timeout       curl option             Covers
connect       --connect-timeout 2     DNS, TCP and TLS setup
total         --max-time 10           the whole transfer, start to end
(read/idle)   --speed-time/-limit     a transfer that stalls midway
```

Cuando un timeout vence, el cliente se rinde e informa un error; curl termina con el código 28. El cliente no sabe si el servidor procesó la solicitud: pudo terminar un instante después. Por eso una escritura que agotó el timeout solo debe reintentarse si es idempotente o lleva una Idempotency-Key. Elige los valores a partir de mediciones: algo por encima del extremo lento de los tiempos normales de respuesta y por debajo de la paciencia de quien espera la respuesta.

## Ejemplos

El recurso de práctica espera delayMs milisegundos antes de responder (como máximo 3000). Haz una solicitud rápida, luego una lenta con un límite de un segundo, la misma con un límite de cinco segundos y por último pide más de lo que el servidor permite. En Windows, escribe curl.exe y usa comillas dobles en las URLs y las cabeceras.

```bash
curl -i 'http://127.0.0.1:8080/lab/slow?delayMs=500'
curl -i --max-time 1 'http://127.0.0.1:8080/lab/slow?delayMs=2500'
curl -i --max-time 5 'http://127.0.0.1:8080/lab/slow?delayMs=2500'
curl -i 'http://127.0.0.1:8080/lab/slow?delayMs=9000'
```

## Resultados esperados

La solicitud rápida devuelve `{"delayMs":500}`. El segundo comando no imprime respuesta; tras un segundo aproximadamente curl se detiene e informa (los milisegundos varían un poco):

```text
curl: (28) Operation timed out after 1001 milliseconds with 0 bytes received
```

Con cinco segundos, la misma solicitud funciona tras 2,5 segundos con `{"delayMs":2500}`. Un retraso superior a 3000 se rechaza con 400 y `{"detail":"Parameter delayMs must be an integer from 0 to 3000.","status":400,"title":"Bad Request","type":"about:blank"}`.

## Errores comunes

Dejar el valor por defecto sin timeout total en scripts y servicios. Usar un único timeout enorme para todo. Reintentar un POST que agotó el timeout sin Idempotency-Key y crear un duplicado. Poner en el cliente un timeout mayor que el del proxy intermedio, que entonces siempre se rinde antes con 504.

## Seguridad

Los timeouts protegen tu propio servicio: una dependencia lenta sin ellos puede agotar hilos y conexiones y tumbar también tu servicio. Nunca pruebes timeouts inundando un servicio real.

## Actividad guiada

Una página de producto llama a tres APIs internas que normalmente responden en 80, 120 y 300 milisegundos, y la página debe cargar en dos segundos como máximo. Propón timeouts de conexión y totales para cada llamada y di qué muestra la página cuando uno de ellos vence.

## Resumen

Define siempre timeouts de conexión y totales. Un timeout significa resultado desconocido, así que reintenta solo solicitudes idempotentes, y elige los valores a partir de la latencia medida y del presupuesto de quien llama.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Compresión y tamaño del payload](../compression/README.es.md) · [Siguiente: Reintentos y backoff exponencial](../retries-backoff/README.es.md)
