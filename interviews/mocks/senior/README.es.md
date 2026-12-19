# Simulacro de entrevista Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Completar un simulacro de entrevista Senior de 60 minutos y autoevaluarse con su rúbrica

## Cómo hacer este simulacro

Haz el simulacro con una persona compañera que hace de entrevistadora y lee este guion, o a solas, grabándote y respondiendo en voz alta. Mide el tiempo de cada parte y sigue cuando termine. Quien es entrevistado no debe leer antes las notas Qué observar ni la rúbrica. Inicia una Practice API nueva (python practice-api/inventory_api.py) antes de la parte práctica; en Windows, escribe curl.exe. El comando que se muestra en el guion lo comprueba la guía.

## Guion de la entrevista

Escenario: Estás en una entrevista para un puesto sénior. La API de inventario se está convirtiendo en una plataforma pública: los socios reciben webhooks de stock y se planea una segunda versión de la API. Quien entrevista quiere ver cómo manejas un incidente, la seguridad y el diseño a largo plazo.

Duración: 60 minutos.

### 1. Calentamiento · 5 min

Consigna: Describe un incidente en producción que ayudaste a resolver: qué viste primero, qué comprobaste y qué cambió después.

Qué observar: Una historia estructurada, con evidencias, una causa raíz y una corrección duradera, no solo un parche rápido.

### 2. Conceptos del banco de preguntas · 15 min

Consigna: Quien entrevista hace las tres preguntas de abajo, unos cinco minutos cada una, e insiste en al menos dos preguntas de seguimiento.

Preguntas del banco:

- [Sénior 2 · ¿Qué riesgos de seguridad de API buscarías primero en una revisión de diseño?](../../questions/README.es.md)
- [Sénior 3 · ¿Cómo diseñas webhooks seguros y fiables?](../../questions/README.es.md)
- [Sénior 7 · Una dependencia upstream se vuelve lenta. ¿Cómo evitas que tumbe tu API con ella?](../../questions/README.es.md)

Qué observar: Respuestas que cubren los puntos clave del banco de preguntas y nombran riesgos, límites y modos de fallo concretos.

### 3. Investigación de incidente · 15 min

Consigna: Un socio informa de que cada webhook de stock que envía al receptor de prueba de la Practice API se rechaza. Reproduce su entrega, que tiene id y marca de tiempo pero no firma, explica la respuesta y di qué deben cambiar ambas partes.

Qué observar: La entrega devuelve 400 con un cuerpo problem details que pide la cabecera Webhook-Signature. La persona explica la firma HMAC sobre el id, la marca de tiempo y el cuerpo en bruto, la protección contra reenvíos, la deduplicación por id y cómo desplegar la corrección junto con el socio.

Comprobación en la Practice API, estado 400:

```bash
curl -i -H 'Content-Type: application/json' -H 'Webhook-Id: evt_0001' -H 'Webhook-Timestamp: 1798200000' -d '{"type":"stock.low","productId":3,"quantity":4}' http://127.0.0.1:8080/lab/webhooks
```

### 4. Diseño de sistemas · 20 min

Consigna: Diseña la versión 2 de la API pública de inventario para socios: cómo se versiona y se retira, cómo se autentican los socios, cómo se limita el uso y cómo la observarás en producción.

Preguntas del banco:

- [Sénior 1 · ¿Cómo evolucionas una API pública sin romper a los clientes existentes?](../../questions/README.es.md)
- [Sénior 4 · Una solicitud es lenta en algún punto entre varios servicios. ¿Cómo lo haces rastreable?](../../questions/README.es.md)
- [Sénior 8 · ¿Qué flujos OAuth 2.0 usarías para una aplicación de página única, una app móvil y un servicio de backend, y dónde encaja OpenID Connect?](../../questions/README.es.md)

Qué observar: Una estrategia de versionado con plazo de retirada, OAuth client credentials con ámbitos, rate limit por socio con 429 y Retry-After, ids de solicitud con logs estructurados, métricas y trazas, y las compensaciones de cada elección.

### 5. Cierre · 5 min

Consigna: Nombra los dos mayores riesgos de tu diseño y cómo los reducirías en el primer mes.

Qué observar: Riesgos honestos y concretos, con primeros pasos medibles, como una batería de pruebas de contrato o una alerta para fallos de webhook.

## Rúbrica de puntuación

Puntúa cada criterio de 0 a 3: 3 corresponde a la descripción sólida, 2 se acerca a ella, 1 muestra solo una parte y 0 corresponde a la descripción de necesita mejorar. Un total de 9 o más de 12 indica que estás listo para este nivel.

### Precisión técnica

Sólida: Las decisiones de seguridad, fiabilidad y evolución son correctas y están ligadas al escenario.

Necesita mejorar: Respuestas genéricas, o un diseño con un fallo evidente, como webhooks sin firma o tráfico de socios sin límite.

### Investigación

Sólida: Reproduce el problema primero, lee las evidencias y separa causa de síntoma.

Necesita mejorar: Propone correcciones antes de confirmar qué falla.

### Compensaciones y liderazgo

Sólida: Hace explícitas las decisiones, explica los costos y planifica cómo sumar a los socios y al equipo.

Necesita mejorar: Presenta una opción como obviamente correcta, o ignora la migración y la comunicación.

### Comunicación

Sólida: Mantiene la discusión estructurada dentro del tiempo, consulta con quien entrevista y resume las decisiones.

Necesita mejorar: Se queda sin tiempo en detalles, o no reacciona a las pistas.

Después del simulacro: Anota la puntuación de cada criterio, el riesgo que se te pasó en el diseño y cómo lo sacarías antes la próxima vez.

Lecciones: [Riesgos comunes de seguridad en APIs](../../../modules/m05/api-security-risks/README.es.md), [Webhooks y callbacks](../../../modules/m06/webhooks/README.es.md), [Request IDs, logs y observabilidad](../../../modules/m06/observability/README.es.md), [Versionado y evolución](../../../modules/m04/versioning/README.es.md)

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Simulacro de entrevista Mid-level](../mid/README.es.md)
