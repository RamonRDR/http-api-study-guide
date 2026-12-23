# Simulacro de entrevista Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Completar un simulacro de entrevista Senior de 60 minutos y autoevaluarse con su rúbrica

## Cómo hacer este simulacro

Haz el simulacro con una persona compañera que hace de entrevistadora y lee este guion, o a solas, grabándote y respondiendo en voz alta. Mide el tiempo de cada parte y sigue cuando termine. Quien es entrevistado no debe leer antes las notas Qué observar ni la rúbrica. Inicia una Practice API nueva (python practice-api/inventory_api.py) antes de la parte práctica; en Windows, escribe curl.exe. El comando que se muestra en el guion lo comprueba la guía.

Quien es entrevistado tampoco debe leer antes las respuestas modelo. Una respuesta modelo es una buena respuesta, no un texto para memorizar: cuando la parte pregunta por tu experiencia, cuenta tu propia historia.

## Guion de la entrevista

Escenario: Estás en una entrevista para un puesto sénior. La API de inventario se está convirtiendo en una plataforma pública: los socios reciben webhooks de stock y se planea una segunda versión de la API. Quien entrevista quiere ver cómo manejas un incidente, la seguridad y el diseño a largo plazo.

Duración: 60 minutos.

### 1. Calentamiento · 5 min

Consigna: Describe un incidente en producción que ayudaste a resolver: qué viste primero, qué comprobaste y qué cambió después.

Qué observar: Una historia estructurada, con evidencias, una causa raíz y una corrección duradera, no solo un parche rápido.

Respuesta modelo:

- Lo que vi primero: una alerta de que el 20 por ciento de las solicitudes de checkout se respondían con 504. Los clientes no pudieron pagar durante unos 25 minutos.
- Lo que comprobé: los errores empezaron diez minutos después de un despliegue. Las trazas mostraban el tiempo dentro del servicio de envíos, y todos nuestros workers lo esperaban, porque la llamada nueva no tenía timeout.
- Lo que hicimos: primero volvimos a la versión anterior, y el checkout se recuperó. Después separamos el detonante, un servicio de envíos lento, de la causa, una llamada sin límite.
- Lo que cambió: toda llamada saliente tiene un timeout por defecto, el checkout muestra un envío fijo cuando el servicio falla, y una prueba en CI hace lenta la dependencia a propósito. Mi error fue aprobar la revisión sin preguntar por el timeout, así que esa pregunta ahora está en nuestra lista de comprobación.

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

Respuesta modelo:

- Reproduzco antes de proponer. El comando de abajo envía la misma entrega, con id y timestamp y sin firma. La respuesta es 400 con application/problem+json, y el detail pide una Webhook-Signature de sha256= y 64 dígitos hexadecimales.
- Así que el receptor funciona: rechaza una entrega que no puede autenticar. La causa está en quien envía, en el lado del socio. Una firma presente pero incorrecta recibiría 403, lo que ayuda a separar los dos casos.
- Lo que cambia el socio: calcular un HMAC-SHA256 con el secreto compartido sobre el id, un punto, el timestamp, un punto y los bytes exactos del cuerpo. Firmar los bytes que se envían, no un JSON escrito de nuevo después. Tras un fallo, reenviar con el mismo id y con timestamp y firma nuevos.
- Lo que cambia nuestro lado: publicar un ejemplo con un secreto, un cuerpo y la firma esperada, para que el socio pruebe por su cuenta. Comparar en tiempo constante, rechazar timestamps de más de cinco minutos, guardar los ids procesados y responder 2xx antes del trabajo lento. El receptor de práctica no comprueba la antigüedad, así que en producción añadiría esa comprobación.
- Despliegue: nunca aceptar entregas sin firma mientras tanto. El socio prueba contra el receptor de prueba, enviamos el secreto por un canal seguro, y después reenvía los eventos perdidos. Los ids hacen que eso sea seguro. Vigilo la tasa de 400 y 403 de este socio hasta que se quede en cero.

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

Respuesta modelo:

- Primero las preguntas: cuántos socios y solicitudes por segundo, cuáles solo leen, por qué no basta la versión 1 y cuánto tiempo necesitan los socios para cambiar. Supongo 50 socios, un cambio incompatible en el formato del precio y socios que publican una vez por trimestre.
- Versiones: /v2 en la ruta, porque es fácil de ver, enrutar y medir. El costo es que las direcciones cambian. Las dos versiones comparten las mismas reglas de negocio y solo difieren en la capa externa. Los campos opcionales nuevos no crean una versión 3, y un diff de OpenAPI en CI impide roturas accidentales.
- Retirada: anunciar la versión 2 con una guía de migración, mantener la versión 1 durante 12 meses y enviar las cabeceras Deprecation y Sunset. Cada mes miro quién sigue llamando a la versión 1 y lo contacto. La apago después de la fecha y solo cuando el uso es conocido, con interrupciones cortas y planificadas antes del final.
- Autenticación: client credentials de OAuth 2.0, porque no hay usuario, solo el servidor del socio. Cada socio tiene su propio client, tokens cortos y scopes como inventory:read e inventory:write. La API comprueba firma, emisor, audiencia, expiración y scope, y también que los datos pertenezcan a ese socio. Comparado con una clave de API, exige un servidor de autorización, pero el acceso es corto y fácil de revocar.
- Límites: un límite por socio, no por dirección IP, por ejemplo 10 solicitudes por segundo con ráfagas cortas, y uno menor para escrituras. Por encima, 429 con Retry-After. Los contadores están en un almacenamiento compartido, porque hay varios servidores. Si falla, dejo pasar las lecturas y genero una alerta.
- Observabilidad: un X-Request-ID en cada respuesta, línea de log y error, y trazas entre servicios. Métricas por versión y por socio: tasa, errores, latencia p95 y p99, y antigüedad del webhook más viejo sin entregar. Las alertas siguen un objetivo que los socios conocen, como el 99,9 por ciento de lecturas con éxito. Los tokens y los datos personales quedan fuera de los logs.

### 5. Cierre · 5 min

Consigna: Nombra los dos mayores riesgos de tu diseño y cómo los reducirías en el primer mes.

Qué observar: Riesgos honestos y concretos, con primeros pasos medibles, como una batería de pruebas de contrato o una alerta para fallos de webhook.

Respuesta modelo:

- Riesgo 1: los socios no dejan la versión 1, y mantenemos dos versiones durante años. En el primer mes publico la guía de migración, mido el uso por socio y migro a dos socios voluntarios. La señal de éxito son dos socios en producción en la versión 2.
- Riesgo 2: los webhooks fallan en silencio, y los socios venden stock que no existe. En el primer mes creo una alerta para eventos no entregados después de 15 minutos, una forma de reenviarlos y un endpoint donde los socios comparan su stock con el nuestro.
- También diría de qué no estoy seguro: el límite de 10 solicitudes por segundo es una suposición hasta ver un mes de tráfico real.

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
