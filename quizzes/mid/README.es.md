# Quiz Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comprobar conocimientos de HTTP y APIs de nivel Mid-level con 12 preguntas deterministas

## Cómo usar este cuestionario

Responde las doce preguntas antes de abrir las respuestas. Cada respuesta indica la lección que la enseña; cuando un estado forma parte de la respuesta, se muestra el comando que lo devuelve en la Inventory Practice API local, comprobado por la guía. Busca al menos 10 aciertos y repasa las lecciones de las que falles.

## Preguntas

### 1. Un POST a /products omite el campo obligatorio quantity. ¿Qué estado y por qué?

- A: 400, porque el JSON no se puede interpretar
- B: 201, porque los campos ausentes reciben valores por defecto
- C: 422, porque el JSON es válido pero incumple el schema
- D: 415, porque el media type es incorrecto

### 2. ¿Por qué la Practice API prefiere un cursor a un offset para paginar productos?

- A: Los cursores permiten páginas más grandes que los offsets
- B: Los offsets no son válidos en una query string
- C: Los cursores hacen que el servidor omita la autenticación
- D: Un cursor continúa después del último elemento visto, así que las inserciones y eliminaciones no desplazan las páginas

### 3. ¿Qué media type usa la Practice API en todo cuerpo de error?

- A: application/problem+json
- B: text/html
- C: application/json con una cadena de error
- D: text/plain

### 4. ¿Qué valor de Idempotency-Key rechaza la Practice API antes de hacer nada?

- A: order-2026-0001
- B: order 1, porque contiene un espacio
- C: Una clave usada antes con el mismo cuerpo
- D: Cualquier clave de más de 8 caracteres

### 5. Antes de confiar en un JWT, ¿qué debe comprobar el servidor?

- A: Solo que el payload se decodifique como base64url
- B: Solo la claim exp
- C: Nada, porque un JWT está cifrado
- D: La firma con el algoritmo esperado, y después exp, iss y aud

### 6. ¿Qué flujo de OAuth 2.0 sirve para una app de navegador o móvil que inicia sesión de un usuario?

- A: Resource owner password credentials
- B: Authorization code con PKCE
- C: Implicit flow
- D: Client credentials

### 7. Un script llama a la API con curl y un Origin que la API no permite. ¿Qué pasa?

- A: curl recibe la respuesta normal; CORS solo lo aplican los navegadores
- B: El servidor responde 403
- C: curl se niega a enviar la solicitud
- D: El servidor responde 401

### 8. Un cliente recibe 429 con Retry-After: 60. ¿Qué debe hacer?

- A: Reintentar enseguida con otra conexión
- B: Cambiar a otra clave de API
- C: Esperar al menos 60 segundos antes de reintentar
- D: Tratarlo como un fallo permanente

### 9. ¿Qué significa Cache-Control: no-cache?

- A: No guardar nunca la respuesta
- B: Guardarla, pero revalidar con el servidor antes de cada reutilización
- C: Guardarla solo en el navegador
- D: Guardarla durante una hora

### 10. Un PUT a /lab/settings no tiene cabecera If-Match. ¿Qué responde la Practice API?

- A: 200, y la configuración cambia
- B: 412 Precondition Failed
- C: 428 Precondition Required
- D: 409 Conflict

### 11. ¿Qué cabecera de respuesta indica a las cachés que existen una versión comprimida y otra sin comprimir?

- A: Content-Length
- B: ETag
- C: Accept-Encoding
- D: Vary: Accept-Encoding

### 12. ¿Qué solicitud es segura para reintentar automáticamente tras un 503?

- A: Un GET, con backoff y la espera de Retry-After
- B: Un POST sin Idempotency-Key
- C: Cualquier solicitud, enseguida y sin límite
- D: Ninguna; 503 nunca es temporal

## Respuestas

### 1

Respuesta: C. 422, porque el JSON es válido pero incumple el schema

Los errores de sintaxis son 400; un documento bien formado que incumple el schema, como un campo obligatorio ausente, es 422.

Lección: [Describir datos con JSON Schema](../../modules/m03/json-schema/README.es.md)

Comprobación en la Practice API, estado 422:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990}' http://127.0.0.1:8080/products
```

### 2

Respuesta: D. Un cursor continúa después del último elemento visto, así que las inserciones y eliminaciones no desplazan las páginas

Un offset cuenta filas, así que los cambios entre solicitudes saltan o repiten elementos; un cursor nombra una posición. El tamaño de página sigue teniendo límite: limit=101 responde 400.

Lección: [Paginación](../../modules/m04/pagination/README.es.md)

Comprobación en la Practice API, estado 400:

```bash
curl -i 'http://127.0.0.1:8080/products?limit=101'
```

### 3

Respuesta: A. application/problem+json

Los errores siguen los problem details de la RFC 9457, con type, title, status y detail, por ejemplo el 422 para un precio negativo.

Lección: [Diseñar errores consistentes](../../modules/m04/error-design/README.es.md)

Comprobación en la Practice API, estado 422:

```bash
curl -i -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"priceCents":-5}' http://127.0.0.1:8080/products/1
```

### 4

Respuesta: B. order 1, porque contiene un espacio

Las claves deben tener de 1 a 255 caracteres ASCII visibles, así que un espacio da 400. Reutilizar una clave con el mismo cuerpo repite la primera respuesta.

Lección: [Claves de idempotencia y reintentos seguros](../../modules/m04/idempotency-keys/README.es.md)

Comprobación en la Practice API, estado 400:

```bash
curl -i -H 'Idempotency-Key: order 1' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### 5

Respuesta: D. La firma con el algoritmo esperado, y después exp, iss y aud

Un JWT firmado lo puede leer cualquiera; la confianza viene de verificarlo. Un token con alg none se rechaza con 401.

Lección: [JSON Web Tokens: estructura y trampas](../../modules/m05/jwt/README.es.md)

Comprobación en la Practice API, estado 401:

```bash
curl -i -H 'Authorization: Bearer eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJhdWQiOiJpbnZlbnRvcnkiLCJleHAiOjQxMDI0NDQ4MDAsImlzcyI6InByYWN0aWNlLWFwaSIsInNjb3BlIjoicmVhZCIsInN1YiI6ImxlYXJuZXIifQ.' http://127.0.0.1:8080/lab/jwt
```

### 6

Respuesta: B. Authorization code con PKCE

Authorization code con PKCE mantiene los tokens fuera de la URL y protege el code. Client credentials es para llamadas entre máquinas; los flujos password e implicit se desaconsejan.

Lección: [Conceptos de OAuth 2.0 y OpenID Connect](../../modules/m05/oauth-oidc-overview/README.es.md)

### 7

Respuesta: A. curl recibe la respuesta normal; CORS solo lo aplican los navegadores

La API responde 200 sin cabeceras CORS, y solo un navegador ocultaría esa respuesta a la página. CORS no es control de acceso.

Lección: [Cross-Origin Resource Sharing (CORS)](../../modules/m05/cors/README.es.md)

Comprobación en la Practice API, estado 200:

```bash
curl -i -H 'Origin: http://localhost:4000' http://127.0.0.1:8080/lab/cors
```

### 8

Respuesta: C. Esperar al menos 60 segundos antes de reintentar

Retry-After indica cuánto esperar; reintentar antes solo añade carga, y cambiar de clave para esquivar el límite incumple los términos de la API.

Lección: [Rate limiting y protección contra abusos](../../modules/m05/rate-limiting/README.es.md)

### 9

Respuesta: B. Guardarla, pero revalidar con el servidor antes de cada reutilización

no-cache permite guardar pero exige revalidación; no-store prohíbe guardar; private limita el almacenamiento al navegador del usuario. El recurso de perfil envía private, no-cache con 200.

Lección: [Directivas Cache-Control](../../modules/m06/cache-control/README.es.md)

Comprobación en la Practice API, estado 200:

```bash
curl -i http://127.0.0.1:8080/lab/cache/profile
```

### 10

Respuesta: C. 428 Precondition Required

El recurso exige una precondición, así que un If-Match ausente da 428. Un ETag desactualizado en If-Match da 412.

Lección: [ETags y solicitudes condicionales](../../modules/m06/conditional-requests/README.es.md)

Comprobación en la Practice API, estado 428:

```bash
curl -i -X PUT -H 'Content-Type: application/json' -d '{"lowStockThreshold":8}' http://127.0.0.1:8080/lab/settings
```

### 11

Respuesta: D. Vary: Accept-Encoding

Vary: Accept-Encoding hace que las cachés guarden una copia por valor de Accept-Encoding. Accept-Encoding en sí es una cabecera de solicitud. El informe responde 200 en ambos casos.

Lección: [Compresión y tamaño del payload](../../modules/m06/compression/README.es.md)

Comprobación en la Practice API, estado 200:

```bash
curl -i --compressed http://127.0.0.1:8080/lab/report
```

### 12

Respuesta: A. Un GET, con backoff y la espera de Retry-After

Las solicitudes idempotentes se pueden reintentar con backoff limitado; un POST necesita antes una Idempotency-Key. /lab/flaky responde 503 con Retry-After: 1 en la primera llamada.

Lección: [Reintentos y backoff exponencial](../../modules/m06/retries-backoff/README.es.md)

Comprobación en la Practice API, estado 503:

```bash
curl -i http://127.0.0.1:8080/lab/flaky
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Quiz Junior](../junior/README.es.md) · [Siguiente: Quiz Senior](../senior/README.es.md)
