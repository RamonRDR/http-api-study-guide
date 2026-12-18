# Sprint 08 · Caché, rendimiento y confiabilidad

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: las ocho lecciones del M06 (24 documentos Markdown) y la Inventory Practice API 0.7.0. La API añade recursos de práctica de caché y confiabilidad en `/lab`: `/lab/cache/catalog` y `/lab/cache/profile` (Cache-Control, ETag, Last-Modified y revalidación con 304), `/lab/settings` (protección contra actualizaciones perdidas con If-Match, 412 y 428), `/lab/report` (negociación de gzip con Vary), `/lab/slow` (un retraso acotado para timeouts), `/lab/flaky` (dos respuestas 503 con Retry-After y luego éxito), `/lab/webhooks` (entregas firmadas con HMAC e ids duplicados) y `/lab/trace` (request IDs y entradas de log ocultas). El secreto de webhook es un valor de práctica publicado. Todos los recursos anteriores siguen iguales, así que las lecciones del M00 al M05 solo cambian la versión. Los productos, el dataset, los IDs estables, los prerrequisitos, el inventario Standard y las 36 entradas planificadas restantes no cambian.

## Alcance de la evidencia

Los casos de contrato 0.7.0 (148 casos, ejecutados en orden en un servidor nuevo) cubren todo estado, validador y condición nuevos, la comparación débil y fuerte de ETags, la negociación de gzip, un timeout real del cliente, la secuencia de reintentos, firmas y duplicados de webhook, y la generación y ocultación de request IDs, con `urllib` y curl. El smoke del M06 ejecuta en orden los comandos curl publicados en cada lección, en un servidor recién iniciado, con `urllib` y curl; `--compressed` y `--max-time` son las opciones añadidas al subconjunto revisado (una solicitud que agota el timeout debe terminar con el código de salida 28 de curl o un timeout de `urllib`). Las pruebas exigen que toda solicitud curl en los bloques de código del M06, en los tres idiomas, sea una de esas solicitudes, que todo cuerpo JSON, `Content-Length`, línea de estado y cabecera de caché o de trazas mostrados coincidan, que las transcripciones de 304 no muestren cabeceras de cuerpo, que la firma de webhook mostrada sea la que calcula el servidor y que toda credencial mostrada sea un ejemplo publicado. Pruebas unitarias cubren la lectura de entity tags, los validadores de fecha, los pesos de `Accept-Encoding`, el troceado del gzip, la validación del retraso, el manejo silencioso de clientes que agotan el timeout, escritores concurrentes con un mismo ETag, webhooks rechazados y la ocultación en logs. El Markdown de las lecciones nunca se ejecuta. Las CDN, los proxies, los proveedores reales de webhooks y los sistemas de trazas se explican, no se ejecutan; la comprobación de la antigüedad de la marca de tiempo se explica pero no se aplica, para que los ejemplos fijos sigan funcionando; otros shells y clientes siguen sin verificar.

## Criterios de aceptación

- [ ] AC-08.01 · Estado de la Sprint 07 registrado y gobernanza sin cambios
- [ ] AC-08.02 · Especificación trilingüe y alcance de la evidencia
- [ ] AC-08.03 · Recursos de caché y confiabilidad y casos de contrato de la Practice API 0.7.0
- [ ] AC-08.04 · Exactamente ocho lecciones del M06, 24 archivos localizados
- [ ] AC-08.05 · Estructura controlada de lección y navegación validadas
- [ ] AC-08.06 · 93 IDs, rutas y dependencias preservados; 36 entradas planificadas
- [ ] AC-08.07 · Comandos, resultados, validadores y cabeceras de trazas publicados coinciden con las comprobaciones fijas por lección
- [ ] AC-08.08 · Práctica solo en loopback, con datos ficticios y un secreto de webhook de práctica publicado
- [ ] AC-08.09 · Pruebas de regresión de validadores, compresión, timeouts, concurrencia, webhooks y ocultación
- [ ] AC-08.10 · Tres runners aprobados con logs reales
- [ ] AC-08.11 · Codex Review en el HEAD exacto y auditoría independiente
- [ ] AC-08.12 · Squash autorizado y cierre posterior al merge
