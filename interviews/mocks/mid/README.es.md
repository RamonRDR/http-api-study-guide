# Simulacro de entrevista Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Completar un simulacro de entrevista Mid-level de 45 minutos y autoevaluarse con su rúbrica

## Cómo hacer este simulacro

Haz el simulacro con una persona compañera que hace de entrevistadora y lee este guion, o a solas, grabándote y respondiendo en voz alta. Mide el tiempo de cada parte y sigue cuando termine. Quien es entrevistado no debe leer antes las notas Qué observar ni la rúbrica. Inicia una Practice API nueva (python practice-api/inventory_api.py) antes de la parte práctica; en Windows, escribe curl.exe. El comando que se muestra en el guion lo comprueba la guía.

Quien es entrevistado tampoco debe leer antes las respuestas modelo. Una respuesta modelo es una buena respuesta, no un texto para memorizar: cuando la parte pregunta por tu experiencia, cuenta tu propia historia.

## Guion de la entrevista

Escenario: Estás en una entrevista para un puesto semisénior en un equipo cuya API de inventario usa una app móvil. La app va lenta en redes malas y a veces muestra stock desactualizado. Quien entrevista quiere ver cómo razonas sobre caché, errores y reintentos.

Duración: 45 minutos.

### 1. Calentamiento · 5 min

Consigna: Describe una API que construiste o usaste hace poco y un problema que tuviste con ella.

Qué observar: Un ejemplo concreto, con la causa del problema y lo que se hizo al respecto.

Respuesta modelo:

- Construí una API de pedidos que una tienda pequeña usa para enviar pedidos a su almacén. Mi parte fue el endpoint que recibe los pedidos.
- El problema eran los pedidos duplicados. Los logs mostraban dos solicitudes iguales, con pocos segundos entre ellas: la primera había funcionado, pero su respuesta se perdió, y el cliente la envió otra vez.
- Hicimos que el cliente enviara una Idempotency-Key, y el servidor ahora devuelve el resultado guardado para una clave repetida. También añadimos una prueba que envía la misma solicitud dos veces. Los duplicados desaparecieron, y aceptamos el costo de guardar las claves durante un día.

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

Respuesta modelo:

- Primero pido el catálogo normalmente: curl -i http://127.0.0.1:8080/lab/cache/catalog. Recibo 200 con el cuerpo, un ETag con el valor catalog-v1 entre comillas dobles y Cache-Control: public, max-age=300.
- Durante 300 segundos la aplicación puede usar su copia sin ninguna solicitud. Después la copia está caducada, no equivocada: la aplicación pregunta si todavía es válida.
- La pregunta es el comando de abajo, con el ETag guardado en If-None-Match. La respuesta es 304 Not Modified sin cuerpo, así que la aplicación conserva su copia y empieza un nuevo periodo de 300 segundos. Si el catálogo hubiera cambiado, la respuesta sería 200 con el cuerpo nuevo y un ETag nuevo.
- Un 304 ahorra la descarga, no el viaje de ida y vuelta. En una red mala mostraría enseguida la copia guardada y la revalidaría en segundo plano.
- Para datos personalizados usaría private, para que las cachés compartidas no los guarden, o no-store si son sensibles. Para el stock, que cambia rápido, usaría no-cache: la copia puede guardarse, pero debe revalidarse antes de cada uso.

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

Respuesta modelo:

- Supuestos: la aplicación debe funcionar sin red durante algunos minutos, y un ajuste perdido es tan malo como uno duplicado. Los nombres de abajo son mi propuesta, no endpoints de la Practice API.
- Solicitud: POST /products/3/adjustments con el cambio, como menos 2, y el motivo. La aplicación crea una Idempotency-Key por ajuste y guarda ambos en el dispositivo antes de enviar. Cada intento, incluso después de reiniciar, usa la misma clave.
- Servidor: guarda la clave, el ajuste y la nueva cantidad en una transacción. Una clave repetida con el mismo cuerpo devuelve el primer resultado. La misma clave con otro cuerpo es un error.
- Errores: siempre application/problem+json con un type estable. 400 para JSON roto o clave ausente, 404 para un producto desconocido, 409 cuando el stock quedaría negativo y 422 para un valor que incumple una regla, nombrando el campo.
- Reintentos: solo para tiempo agotado, fallos de conexión, 429, 502, 503 y 504. Esperar 1, 2, 4 segundos y así sucesivamente, con jitter y un máximo, y obedecer a Retry-After cuando venga. Tras algunos intentos, mantener el ajuste en la cola y avisar de que está pendiente. En los demás 4xx, parar y mostrar lo que hay que corregir.
- Compensación: envío el cambio y no la cantidad final. Un PUT con la cantidad final es idempotente, pero dos dispositivos podrían sobrescribirse, así que necesitaría If-Match. El costo de mi elección es guardar las claves durante más tiempo del que la aplicación puede seguir intentando.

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
