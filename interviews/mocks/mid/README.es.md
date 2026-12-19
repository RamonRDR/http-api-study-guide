# Simulacro de entrevista Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Completar un simulacro de entrevista Mid-level de 45 minutos y autoevaluarse con su rúbrica

## Cómo hacer este simulacro

Haz el simulacro con una persona compañera que hace de entrevistadora y lee este guion, o a solas, grabándote y respondiendo en voz alta. Mide el tiempo de cada parte y sigue cuando termine. Quien es entrevistado no debe leer antes las notas Qué observar ni la rúbrica. Inicia una Practice API nueva (python practice-api/inventory_api.py) antes de la parte práctica; en Windows, escribe curl.exe. El comando que se muestra en el guion lo comprueba la guía.

## Guion de la entrevista

Escenario: Estás en una entrevista para un puesto semisénior en un equipo cuya API de inventario usa una app móvil. La app va lenta en redes malas y a veces muestra stock desactualizado. Quien entrevista quiere ver cómo razonas sobre caché, errores y reintentos.

Duración: 45 minutos.

### 1. Calentamiento · 5 min

Consigna: Describe una API que construiste o usaste hace poco y un problema que tuviste con ella.

Qué observar: Un ejemplo concreto, con la causa del problema y lo que se hizo al respecto.

### 2. Conceptos del banco de preguntas · 12 min

Consigna: Quien entrevista hace las tres preguntas de abajo, unos cuatro minutos cada una, y usa al menos una pregunta de seguimiento.

Preguntas del banco:

- [Semisénior 1 · ¿Cómo paginarías una colección grande, y cuándo elegirías cursores en lugar de offsets?](../../questions/README.es.md)
- [Semisénior 2 · ¿Para qué sirven los ETag, y cómo los usan las solicitudes condicionales?](../../questions/README.es.md)
- [Semisénior 5 · ¿Qué hay dentro de un JWT, y qué debe comprobar un servidor antes de confiar en uno?](../../questions/README.es.md)

Qué observar: Respuestas que cubren los puntos clave del banco de preguntas y los relacionan con el escenario de la app móvil.

### 3. Práctica con curl · 18 min

Consigna: La app descarga el catálogo en cada arranque. Con una Practice API nueva, muestra con curl cómo podría la app saber si el catálogo cambió sin descargarlo otra vez, y explica las cabeceras de respuesta que lo hacen posible.

Qué observar: Una primera solicitud muestra el ETag y el Cache-Control max-age; una segunda envía If-None-Match con ese ETag y recibe 304 Not Modified sin cuerpo. La persona explica max-age, revalidación y qué cambia con datos personalizados.

Comprobación en la Practice API, estado 304:

```bash
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

### 4. Discusión de diseño · 10 min

Consigna: Diseña cómo debe enviar la app un ajuste de stock en una red inestable: la solicitud, las respuestas de error y las reglas de reintento.

Preguntas del banco:

- [Semisénior 4 · ¿Cómo debe un cliente reintentar solicitudes fallidas sin empeorar la situación?](../../questions/README.es.md)
- [Semisénior 8 · ¿Cómo diseñarías respuestas de error coherentes, y cuándo usar 400 o 422?](../../questions/README.es.md)

Qué observar: Una solicitud idempotente o una Idempotency-Key, errores en problem details que separan 400 de 422, y reintentos solo para fallos temporales, con backoff, jitter y Retry-After.

## Rúbrica de puntuación

Puntúa cada criterio de 0 a 3: 3 corresponde a la descripción sólida, 2 se acerca a ella, 1 muestra solo una parte y 0 corresponde a la descripción de necesita mejorar. Un total de 9 o más de 12 indica que estás listo para este nivel.

### Precisión técnica

Sólida: Caché, solicitudes condicionales, errores y reintentos se describen correctamente, con los códigos de estado adecuados.

Necesita mejorar: Confunde no-cache con no-store, o reintenta a ciegas solicitudes no idempotentes.

### Comunicación

Sólida: Estructura las respuestas, declara los supuestos y se adapta cuando quien entrevista objeta.

Necesita mejorar: Salta entre ideas o no nota cuando una respuesta se aleja del escenario.

### Uso de curl

Sólida: Usa curl para demostrar cada afirmación, leyendo cabeceras como ETag, Cache-Control y Retry-After.

Necesita mejorar: Describe comportamientos sin comprobarlos, o lee mal las cabeceras.

### Criterio de diseño

Sólida: Sopesa las compensaciones para el cliente móvil, como ancho de banda, batería y coherencia, y elige una opción clara.

Necesita mejorar: Da una única respuesta sin compensaciones, o no logra decidir.

Después del simulacro: Anota la puntuación de cada criterio y una decisión de diseño que explicarías de otra forma la próxima vez, con el motivo.

Lecciones: [Paginación](../../../modules/m04/pagination/README.es.md), [ETags y solicitudes condicionales](../../../modules/m06/conditional-requests/README.es.md), [Reintentos y backoff exponencial](../../../modules/m06/retries-backoff/README.es.md), [Diseñar errores consistentes](../../../modules/m04/error-design/README.es.md)

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Simulacro de entrevista Junior](../junior/README.es.md) · [Siguiente: Simulacro de entrevista Senior](../senior/README.es.md)
