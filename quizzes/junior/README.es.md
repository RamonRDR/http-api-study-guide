# Quiz Junior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comprobar conocimientos de HTTP y APIs de nivel Junior con 12 preguntas deterministas

## Cómo usar este cuestionario

Responde las doce preguntas antes de abrir las respuestas. Cada respuesta indica la lección que la enseña; cuando un estado forma parte de la respuesta, se muestra el comando que lo devuelve en la Inventory Practice API local, comprobado por la guía. Busca al menos 10 aciertos y repasa las lecciones de las que falles.

## Preguntas

### 1. En http://127.0.0.1:8080/products?category=storage, ¿qué parte es la query string?

- A: /products
- B: category=storage
- C: 127.0.0.1
- D: 8080

### 2. ¿Qué devuelve una solicitud HEAD en comparación con un GET en la misma URL?

- A: El mismo estado y cabeceras, sin cuerpo
- B: Solo el cuerpo, sin cabeceras
- C: Una lista de los métodos permitidos
- D: Nada, porque HEAD está obsoleto

### 3. ¿Qué estado devuelve la Practice API cuando un POST a /products crea un producto?

- A: 200 OK
- B: 204 No Content
- C: 201 Created
- D: 202 Accepted

### 4. ¿Qué método es seguro, es decir, no debe cambiar el estado en el servidor?

- A: POST
- B: PATCH
- C: DELETE
- D: GET

### 5. Un PUT a /products/4 envía solo el campo quantity. ¿Qué responde la Practice API?

- A: 422, porque PUT reemplaza el producto entero y faltan campos obligatorios
- B: 200, y solo cambia la quantity
- C: 201, y se crea un producto nuevo
- D: 405, porque PUT no está permitido

### 6. ¿Qué le dice al cliente un código de estado de la clase 5xx?

- A: La solicitud estaba mal formada y debe corregirse
- B: El recurso se movió a otra URL
- C: La solicitud tuvo éxito sin cuerpo
- D: El servidor falló al atender una solicitud que puede ser válida

### 7. Una solicitud a /lab/whoami sin ninguna credencial recibe ¿qué estado?

- A: 403 Forbidden
- B: 401 Unauthorized
- C: 404 Not Found
- D: 400 Bad Request

### 8. Ejecutas curl -i en una URL que responde 301. ¿Qué pasa sin -L?

- A: curl sigue la cabecera Location automáticamente
- B: curl sale con un código de error
- C: curl imprime la respuesta 301 y se detiene
- D: curl reintenta la misma URL

### 9. ¿Cuál de estos cuerpos de solicitud es JSON válido?

- A: {sku: "TOL-003"}
- B: {"sku": "TOL-003",}
- C: {"sku": "TOL-003"}
- D: {'sku': 'TOL-003'}

### 10. Un cliente envía Accept: text/csv para /products/1, pero la API solo produce JSON. ¿Cuál es la respuesta?

- A: 200 con cuerpo CSV
- B: 406 Not Acceptable
- C: 415 Unsupported Media Type
- D: 400 Bad Request

### 11. curl -d sku=TOL-003 envía un cuerpo con ¿qué Content-Type cuando no indicas ninguno?

- A: application/json
- B: text/plain
- C: multipart/form-data
- D: application/x-www-form-urlencoded

### 12. ¿Qué opción de curl hace que una respuesta 4xx o 5xx termine el comando con un código de salida distinto de cero?

- A: --fail
- B: -i
- C: -L
- D: -v

## Respuestas

### 1

Respuesta: B. category=storage

Todo lo que va después de ? es la query string; /products es la ruta, 127.0.0.1 el host y 8080 el puerto.

Lección: [Anatomía de una URL](../../modules/m00/url-anatomy/README.es.md)

### 2

Respuesta: A. El mismo estado y cabeceras, sin cuerpo

HEAD responde como GET sin el cuerpo: curl -I en el producto 6 muestra el estado 200 y solo las cabeceras. La lista de métodos permitidos viene de OPTIONS.

Lección: [GET y HEAD](../../modules/m01/get-and-head/README.es.md)

Comprobación en la Practice API, estado 200:

```bash
curl -I http://127.0.0.1:8080/products/6
```

### 3

Respuesta: C. 201 Created

Una creación responde 201 Created con una cabecera Location que apunta al nuevo producto.

Lección: [POST](../../modules/m01/post/README.es.md)

Comprobación en la Practice API, estado 201:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### 4

Respuesta: D. GET

GET es seguro, idempotente y cacheable. DELETE es idempotente pero no seguro; POST y PATCH en general no son ninguna de las dos cosas.

Lección: [Métodos seguros, idempotentes y cacheables](../../modules/m01/safe-idempotent-cacheable/README.es.md)

### 5

Respuesta: A. 422, porque PUT reemplaza el producto entero y faltan campos obligatorios

PUT envía la representación completa, así que los campos ausentes fallan la validación con 422. Para cambiar un campo, usa PATCH con un merge patch.

Lección: [PUT y PATCH](../../modules/m01/put-and-patch/README.es.md)

Comprobación en la Practice API, estado 422:

```bash
curl -i -X PUT -H 'Content-Type: application/json' -d '{"quantity":40}' http://127.0.0.1:8080/products/4
```

### 6

Respuesta: D. El servidor falló al atender una solicitud que puede ser válida

5xx significa un fallo del servidor; el 503 en /lab/status/503 es un ejemplo. Las solicitudes mal formadas son 4xx, los cambios de dirección son 3xx y el éxito es 2xx.

Lección: [Clases de status code](../../modules/m02/status-code-classes/README.es.md)

Comprobación en la Practice API, estado 503:

```bash
curl -i http://127.0.0.1:8080/lab/status/503
```

### 7

Respuesta: B. 401 Unauthorized

401 significa que el cliente no está autenticado y llega con WWW-Authenticate. 403 es para un cliente conocido sin permiso.

Lección: [Autenticación frente a autorización](../../modules/m05/authn-vs-authz/README.es.md)

Comprobación en la Practice API, estado 401:

```bash
curl -i http://127.0.0.1:8080/lab/whoami
```

### 8

Respuesta: C. curl imprime la respuesta 301 y se detiene

curl muestra el 301 con su Location y se detiene; añade -L para seguirlo. PowerShell, urllib y los navegadores siguen las redirecciones por defecto.

Lección: [3xx Redirección](../../modules/m02/redirects/README.es.md)

Comprobación en la Practice API, estado 301:

```bash
curl -i http://127.0.0.1:8080/lab/status/301
```

### 9

Respuesta: C. {"sku": "TOL-003"}

JSON exige claves y cadenas entre comillas dobles y no admite coma final; el recurso de eco responde 400 a la coma final.

Lección: [Sintaxis y tipos de JSON](../../modules/m03/json-syntax/README.es.md)

Comprobación en la Practice API, estado 400:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003",}' http://127.0.0.1:8080/lab/echo
```

### 10

Respuesta: B. 406 Not Acceptable

406 significa que el servidor no puede producir ningún tipo que el cliente acepte. 415 se refiere al tipo del cuerpo que envió el cliente.

Lección: [Content types y negociación](../../modules/m03/content-negotiation/README.es.md)

Comprobación en la Practice API, estado 406:

```bash
curl -i -H 'Accept: text/csv' http://127.0.0.1:8080/products/1
```

### 11

Respuesta: D. application/x-www-form-urlencoded

curl -d usa codificación de formulario por defecto, así que /products, que solo acepta JSON, responde 415; usa --json o indica el Content-Type.

Lección: [Formularios y cargas multipart](../../modules/m03/forms-and-multipart/README.es.md)

Comprobación en la Practice API, estado 415:

```bash
curl -i -d sku=TOL-003 http://127.0.0.1:8080/products
```

### 12

Respuesta: A. --fail

Con --fail, curl sale con código 22 ante un error HTTP como el 404 del producto 99. -i muestra cabeceras, -L sigue redirecciones y -v muestra el intercambio.

Lección: [curl a fondo](../../modules/m07/curl-in-depth/README.es.md)

Comprobación en la Practice API, estado 404:

```bash
curl -sS --fail http://127.0.0.1:8080/products/99
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Siguiente: Quiz Mid-level](../mid/README.es.md)
