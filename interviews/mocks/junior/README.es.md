# Simulacro de entrevista Junior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Completar un simulacro de entrevista Junior de 30 minutos y autoevaluarse con su rúbrica

## Cómo hacer este simulacro

Haz el simulacro con una persona compañera que hace de entrevistadora y lee este guion, o a solas, grabándote y respondiendo en voz alta. Mide el tiempo de cada parte y sigue cuando termine. Quien es entrevistado no debe leer antes las notas Qué observar ni la rúbrica. Inicia una Practice API nueva (python practice-api/inventory_api.py) antes de la parte práctica; en Windows, escribe curl.exe. El comando que se muestra en el guion lo comprueba la guía.

## Guion de la entrevista

Escenario: Estás en una entrevista para un puesto junior de back-end en un equipo pequeño que mantiene una API de inventario. Quien entrevista quiere ver que entiendes solicitudes y respuestas y usas curl con calma.

Duración: 30 minutos.

### 1. Calentamiento · 5 min

Consigna: Preséntate en un minuto y luego explica a una persona no técnica qué es una API.

Qué observar: Una explicación corta y sencilla: un programa pide datos o una acción a otro mediante solicitudes y respuestas acordadas, con un ejemplo cotidiano.

### 2. Conceptos del banco de preguntas · 10 min

Consigna: Quien entrevista hace las tres preguntas de abajo, unos tres minutos cada una, y puede usar las preguntas de seguimiento.

Preguntas del banco:

- [Junior 2 · ¿Cuál es la diferencia entre GET y POST?](../../questions/README.es.md)
- [Junior 4 · ¿Cuál es la diferencia entre 401 Unauthorized y 403 Forbidden?](../../questions/README.es.md)
- [Junior 7 · ¿Cuál es la diferencia entre las cabeceras Content-Type y Accept?](../../questions/README.es.md)

Qué observar: Respuestas que cubren los puntos clave indicados para cada pregunta en el banco de preguntas, con los términos correctos.

### 3. Práctica con curl · 12 min

Consigna: Con una Practice API nueva en marcha, crea con curl un producto nuevo para una crimpadora y luego léelo. Explica cada código de estado y cabecera en que te apoyas.

Qué observar: La solicitud de creación envía JSON y recibe 201 Created con una cabecera Location que apunta a /products/7; luego la persona pide esa URL, recibe 200 y explica por qué POST era el método correcto.

Comprobación en la Practice API, estado 201:

```bash
curl -s --json '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### 4. Cierre · 3 min

Consigna: Resume lo que hiciste en dos frases y haz a quien entrevista una pregunta sobre el equipo o la API.

Qué observar: Un resumen claro y una pregunta genuina, por ejemplo cómo se prueba la API o cómo se informan los errores.

## Rúbrica de puntuación

Puntúa cada criterio de 0 a 3: 3 corresponde a la descripción sólida, 2 se acerca a ella, 1 muestra solo una parte y 0 corresponde a la descripción de necesita mejorar. Un total de 9 o más de 12 indica que estás listo para este nivel.

### Precisión técnica

Sólida: Métodos, códigos de estado y cabeceras se nombran y usan correctamente.

Necesita mejorar: Confunde métodos o clases de estado, o adivina sin comprobar.

### Comunicación

Sólida: Explica con palabras sencillas, piensa en voz alta y comprueba que se le entiende.

Necesita mejorar: Silencios largos o jerga sin explicación.

### Uso de curl

Sólida: Escribe el comando curl sin ayuda, lee la línea de estado y las cabeceras con -i y corrige errores a partir del cuerpo del error.

Necesita mejorar: No consigue armar la solicitud, o ignora la respuesta cuando falla.

### Actitud de aprendizaje

Sólida: Dice lo que no sabe y cómo lo averiguaría, por ejemplo en la documentación o con una solicitud rápida.

Necesita mejorar: Fanfarronea, o se rinde sin proponer un siguiente paso.

Después del simulacro: Anota la puntuación de cada criterio, la pregunta que te costó más y una lección para repasar antes del próximo intento.

Lecciones: [Tus primeras solicitudes con curl](../../../modules/m00/first-requests/README.es.md), [POST](../../../modules/m01/post/README.es.md), [2xx Éxito](../../../modules/m02/success-codes/README.es.md), [Autenticación frente a autorización](../../../modules/m05/authn-vs-authz/README.es.md)

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Preguntas de entrevista técnica](../../questions/README.es.md) · [Siguiente: Simulacro de entrevista Mid-level](../mid/README.es.md)
