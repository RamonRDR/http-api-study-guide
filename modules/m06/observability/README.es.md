# Request IDs, logs y observabilidad

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Rastrear una solicitud con request IDs y registrar datos útiles sin filtrar secretos

## Prerrequisitos

[Webhooks y callbacks](../webhooks/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales y contadores sin usar. Pon entre comillas las URLs con ? o &, para que el shell las pase sin cambios.

## Conceptos

Cuando una solicitud falla en algún punto entre un navegador, un gateway y tres servicios, necesitas encontrar todas las líneas de log que produjo. Un request ID lo hace posible: el primer componente acepta un ID bien formado del llamador o genera uno, lo devuelve en una cabecera de respuesta como X-Request-ID, lo pasa a cada servicio que llama y lo escribe en cada línea de log. Estándares como W3C Trace Context (la cabecera traceparent) llevan la misma idea entre herramientas de trazas.

La observabilidad combina logs estructurados, métricas (tasa de solicitudes, tasa de errores, percentiles de latencia) y trazas. Los logs deben ser útiles sin convertirse en una fuga: registra método, ruta, estado, duración y el request ID, y oculta credenciales y datos personales antes de escribirlos.

```text
Log it                                   Never log it
request ID, method, path, status         Authorization header, cookies
duration, response size                  passwords, tokens, API keys
client ID, error type                    full card numbers, personal data
redacted query parameters                secrets in query strings or bodies
```

## Ejemplos

El recurso de práctica devuelve el request ID y la entrada de log que escribiría. Envía tu propio ID, no envíes ninguno, envía un token en la cabecera y en la query string, y envía un ID con un espacio. En Windows, escribe curl.exe y usa comillas dobles en las URLs y las cabeceras.

```bash
curl -i -H 'X-Request-ID: checkout-42' http://127.0.0.1:8080/lab/trace
curl -i http://127.0.0.1:8080/lab/trace
curl -i -H 'Authorization: Bearer practice-token-reader' 'http://127.0.0.1:8080/lab/trace?view=summary&token=practice-token-reader'
curl -i -H 'X-Request-ID: two words' http://127.0.0.1:8080/lab/trace
```

## Resultados esperados

Tu propio ID se conserva y se repite en la cabecera y en el cuerpo:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 115
Cache-Control: no-store
X-Request-ID: checkout-42

{"log":{"authorization":null,"method":"GET","path":"/lab/trace","query":{},"status":200},"requestId":"checkout-42"}
```

Sin ID, el servidor genera uno, empezando por req-000001. Con credenciales, la entrada de log conserva solo lo que es seguro:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 166
Cache-Control: no-store
X-Request-ID: req-000002

{"log":{"authorization":"Bearer [redacted]","method":"GET","path":"/lab/trace","query":{"token":"[redacted]","view":"summary"},"status":200},"requestId":"req-000002"}
```

El ID con espacio no es un ID válido, así que el servidor lo sustituye por req-000003 en lugar de copiar texto no confiable en sus logs.

## Errores comunes

Registrar solicitudes completas, incluidas cabeceras Authorization, cookies y cuerpos con datos personales. Poner tokens en la query string, donde todos los logs de proxy los guardan. Confiar en cualquier ID del llamador sin comprobar su longitud y sus caracteres, lo que permite inyección en logs. Generar un ID nuevo en cada servicio, de modo que ya no se puede seguir la solicitud.

## Seguridad

Los logs se copian, se envían y se guardan mucho tiempo; trátalos como públicos dentro de tu organización. Oculta en el origen y nunca pegues logs reales con tokens en tickets, chats o herramientas de IA.

## Actividad guiada

Un cliente dice que el checkout falló a las 14:03 y muestra la página de error con el request ID checkout-42. Describe cómo encontrarías la causa pasando por el gateway, el servicio de pedidos y el de pagos, y enumera los campos que debería tener cada línea de log. Luego reescribe esta línea de log para que sea segura: GET /orders?token=abc123 Authorization: Bearer abc123 200 35ms.

## Resumen

Los request IDs unen todas las líneas de log de una solicitud; valídalos o genéralos, devuélvelos al llamador y registra campos útiles ocultando secretos y datos personales.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Webhooks y callbacks](../webhooks/README.es.md)
