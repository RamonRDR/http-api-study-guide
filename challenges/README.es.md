# Desafíos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Resolver 12 desafíos prácticos comprobados contra respuestas fijas de la Practice API

## Cómo usar estos desafíos

Cada desafío pide una solicitud a la Inventory Practice API local. Inicia un servidor nuevo (python practice-api/inventory_api.py), intenta la tarea solo con la pista y luego compárala con la solución: el comando y el estado que se muestran ahí los comprueba la guía. En Windows, escribe curl.exe.

## Desafíos

### Junior 1 · Leer un producto

Tarea: Obtén el producto 3 con la línea de estado y las cabeceras, y luego indica su categoría, su media type y cómo pueden tratarlo las cachés.

Pista: curl -i muestra las cabeceras antes del cuerpo; busca Content-Type y Cache-Control.

Lecciones: [GET y HEAD](../modules/m01/get-and-head/README.es.md), [Leer un intercambio HTTP crudo](../modules/m00/reading-an-exchange/README.es.md)

### Junior 2 · Crear un producto

Tarea: Crea el producto TOL-003, Cable crimper, en la categoría tools a 2990 céntimos con 25 unidades, y encuentra en la respuesta la URL del nuevo producto.

Pista: Envía JSON con una cabecera Content-Type y lee la cabecera Location.

Lecciones: [POST](../modules/m01/post/README.es.md)

### Junior 3 · Leer un problem detail

Tarea: Pide el producto 999 y explica el error usando solo los campos del cuerpo de la respuesta.

Pista: Revisa primero el Content-Type: application/problem+json tiene type, title, status y detail.

Lecciones: [Problem Details (RFC 9457)](../modules/m02/problem-details/README.es.md), [Diagnosticar solicitudes fallidas](../modules/m02/diagnosing-failures/README.es.md)

### Junior 4 · Buscar con un espacio

Tarea: Busca los productos cuyo nombre contiene box large, dejando que curl codifique el espacio por ti.

Pista: Combina -G con --data-urlencode para que el valor vaya a la query string.

Lecciones: [Query strings y parámetros](../modules/m01/query-strings/README.es.md)

### Semisénior 1 · Revalidar el catálogo

Tarea: Tienes el catálogo con ETag "catalog-v1". Pregunta si cambió sin descargarlo otra vez.

Pista: Envía el ETag, con las comillas, en If-None-Match.

Lecciones: [ETags y solicitudes condicionales](../modules/m06/conditional-requests/README.es.md), [Fundamentos de caché HTTP](../modules/m06/http-caching/README.es.md)

### Semisénior 2 · Actualizar sin perder cambios

Tarea: Pon lowStockThreshold en 8 en /lab/settings de modo que el cambio se rechace si alguien cambió la configuración desde tu lectura de la versión settings-v1.

Pista: Usa PUT con If-Match llevando el ETag que leíste.

Lecciones: [ETags y solicitudes condicionales](../modules/m06/conditional-requests/README.es.md)

### Semisénior 3 · Seguir la página siguiente

Tarea: Lista los productos de dos en dos y obtén la segunda página usando el enlace que te da la primera.

Pista: La primera página envía una cabecera Link con rel="next"; copia su URL tal cual.

Lecciones: [Paginación](../modules/m04/pagination/README.es.md)

### Semisénior 4 · Llamar con un token bearer

Tarea: Pregunta a /lab/whoami quién eres, autenticándote con el token de práctica publicado practice-token-reader.

Pista: El token va en la cabecera Authorization después de la palabra Bearer.

Lecciones: [Bearer tokens](../modules/m05/bearer-tokens/README.es.md), [Autenticación frente a autorización](../modules/m05/authn-vs-authz/README.es.md)

### Sénior 1 · Exigir una precondición

Tarea: Muestra que el recurso de configuración rechaza una actualización a ciegas y explica por qué un servidor debe exigirla para configuración compartida.

Pista: Envía el PUT sin If-Match.

Lecciones: [ETags y solicitudes condicionales](../modules/m06/conditional-requests/README.es.md), [Diseñar errores consistentes](../modules/m04/error-design/README.es.md)

### Sénior 2 · Comprobar el mínimo privilegio

Tarea: Demuestra que el token de lectura no alcanza el recurso de admin y di qué significaría un 200 aquí para la API.

Pista: Llama a /lab/admin con Bearer practice-token-reader.

Lecciones: [Riesgos comunes de seguridad en APIs](../modules/m05/api-security-risks/README.es.md), [Autenticación frente a autorización](../modules/m05/authn-vs-authz/README.es.md)

### Sénior 3 · Planificar un reintento

Tarea: Llama una vez al recurso inestable y escribe la regla de reintento que debe seguir tu cliente, basándote solo en la respuesta.

Pista: Lee el estado y Retry-After; el método es GET.

Lecciones: [Reintentos y backoff exponencial](../modules/m06/retries-backoff/README.es.md)

### Sénior 4 · Rastrear una solicitud

Tarea: Envía una solicitud con tu propio id de correlación y confirma que el servidor lo usó, para que soporte encuentre tu llamada en sus logs.

Pista: Usa la cabecera X-Request-ID en /lab/trace.

Lecciones: [Request IDs, logs y observabilidad](../modules/m06/observability/README.es.md)

## Soluciones

### Solución: Junior 1 · Leer un producto

Estado esperado 200:

```bash
curl -i http://127.0.0.1:8080/products/3
```

La respuesta es 200 con application/json y Cache-Control: no-store, así que ninguna caché puede guardarla; la categoría está en el cuerpo.

### Solución: Junior 2 · Crear un producto

Estado esperado 201:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

La API responde 201 Created y Location: /products/7 en un servidor nuevo.

### Solución: Junior 3 · Leer un problem detail

Estado esperado 404:

```bash
curl -i http://127.0.0.1:8080/products/999
```

La respuesta es 404 con un problem detail; detail indica que ningún producto tiene ese id, y el estado del cuerpo coincide con la línea de estado.

### Solución: Junior 4 · Buscar con un espacio

Estado esperado 200:

```bash
curl -G --data-urlencode 'q=box large' http://127.0.0.1:8080/products
```

curl envía q=box%20large y la API responde 200 con los productos que coinciden.

### Solución: Semisénior 1 · Revalidar el catálogo

Estado esperado 304:

```bash
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

304 Not Modified no tiene cuerpo: sigue usando tu copia.

### Solución: Semisénior 2 · Actualizar sin perder cambios

Estado esperado 200:

```bash
curl -i -X PUT -H 'Content-Type: application/json' -H 'If-Match: "settings-v1"' -d '{"lowStockThreshold":8}' http://127.0.0.1:8080/lab/settings
```

La primera actualización responde 200 con un ETag nuevo; repetirla con settings-v1 ahora daría 412.

### Solución: Semisénior 3 · Seguir la página siguiente

Estado esperado 200:

```bash
curl -i 'http://127.0.0.1:8080/products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19'
```

La segunda página responde 200 con los productos 3 y 4 y otro enlace next; nunca construyas el cursor por tu cuenta.

### Solución: Semisénior 4 · Llamar con un token bearer

Estado esperado 200:

```bash
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/whoami
```

La respuesta es 200 con el subject y el scope de lectura; sin la cabecera la misma llamada recibe 401.

### Solución: Sénior 1 · Exigir una precondición

Estado esperado 428:

```bash
curl -i -X PUT -H 'Content-Type: application/json' -d '{"lowStockThreshold":8}' http://127.0.0.1:8080/lab/settings
```

428 Precondition Required evita actualizaciones perdidas: todo escritor debe demostrar qué versión leyó.

### Solución: Sénior 2 · Comprobar el mínimo privilegio

Estado esperado 403:

```bash
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/admin
```

403 con insufficient_scope es correcto; un 200 sería broken function level authorization.

### Solución: Sénior 3 · Planificar un reintento

Estado esperado 503:

```bash
curl -i http://127.0.0.1:8080/lab/flaky
```

503 con Retry-After: 1 en un GET idempotente: espera al menos un segundo, añade jitter y limita los intentos.

### Solución: Sénior 4 · Rastrear una solicitud

Estado esperado 200:

```bash
curl -i -H 'X-Request-ID: checkout-42' http://127.0.0.1:8080/lab/trace
```

La respuesta es 200 y devuelve checkout-42 en la cabecera X-Request-ID y como requestId en el cuerpo.

## Navegación

[Guía](../docs/localized/README.es.md) · [Anterior: Quiz Senior](../quizzes/senior/README.es.md) · [Siguiente: Preguntas de entrevista técnica](../interviews/questions/README.es.md)
