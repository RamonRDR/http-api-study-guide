# Cabeceras de respuesta

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar las entradas de la categoría Cabeceras de respuesta por intención, sintaxis, efecto y diferencias entre clientes

## Cómo leer esta página

Cada entrada indica su intención, su sintaxis, su efecto y las diferencias entre clientes (curl, PowerShell, urllib de Python y navegadores). Los ejemplos se ejecutan en la Inventory Practice API local en 127.0.0.1, con sus datos ficticios; inicia un servidor nuevo antes de probarlos y escribe curl.exe en Windows.

## Entradas

### Content-Type

Intención: Declarar el media type del cuerpo de la respuesta.

Sintaxis: `Content-Type: application/problem+json`

Efecto: Indica al cliente cómo interpretar el cuerpo; revísalo antes de interpretar. Los errores de la Practice API siempre usan application/problem+json.

Diferencias entre clientes: Invoke-RestMethod interpreta JSON y XML automáticamente a partir de ella; curl y urllib te dan bytes crudos; los navegadores muestran o descargan según ella.

Ejemplo en la Practice API, estado 404:

```bash
curl -i http://127.0.0.1:8080/products/99
```

### Content-Length

Intención: Indicar el tamaño del cuerpo de la respuesta en bytes.

Sintaxis: `Content-Length: 96`

Efecto: Ausente cuando el cuerpo va en fragmentos. En una respuesta HEAD indica el tamaño que tendría el cuerpo del GET.

Diferencias entre clientes: Los clientes la usan para leer el cuerpo y mostrar progreso; urllib la expone en response.headers, PowerShell en las cabeceras de la respuesta.

Ejemplo en la Practice API, estado 200:

```bash
curl -I http://127.0.0.1:8080/products/6
```

### Location

Intención: Apuntar a otra URL: el recurso creado tras un 201, o el destino de una redirección.

Sintaxis: `Location: /products`

Efecto: Puede ser relativo a la URL de la solicitud. Con 307 y 308 el cliente debe repetir el mismo método y cuerpo en la nueva URL.

Diferencias entre clientes: curl solo lo sigue con -L; PowerShell y los navegadores siguen las redirecciones automáticamente; urllib lo hace solo en GET y HEAD, convierte un POST en GET de 301 a 303 y lanza HTTPError en las demás escrituras redirigidas. Ningún cliente sigue el Location de un 201.

Ejemplo en la Practice API, estado 307:

```bash
curl -i http://127.0.0.1:8080/lab/status/307
```

### Allow

Intención: Enumerar los métodos que admite el recurso.

Sintaxis: `Allow: GET, HEAD, POST, OPTIONS`

Efecto: Obligatoria con 405 Method Not Allowed y devuelta por OPTIONS, para que los clientes corrijan el método.

Diferencias entre clientes: Solo informativa: ningún cliente cambia el método por ti.

Ejemplo en la Practice API, estado 405:

```bash
curl -i -X DELETE http://127.0.0.1:8080/products
```

### ETag

Intención: Dar un validador opaco de la versión actual de la representación.

Sintaxis: `ETag: "catalog-v1"`

Efecto: Los clientes lo devuelven en If-None-Match para revalidar una caché o en If-Match para proteger una actualización. Un prefijo W/ marca un validador débil.

Diferencias entre clientes: Los navegadores lo guardan y reenvían automáticamente; curl, PowerShell y urllib te lo dejan a ti. Conserva las comillas, forman parte del valor.

Ejemplo en la Practice API, estado 200:

```bash
curl -i http://127.0.0.1:8080/lab/cache/catalog
```

### Last-Modified

Intención: Indicar la fecha del último cambio de la representación.

Sintaxis: `Last-Modified: Tue, 01 Dec 2026 09:00:00 GMT`

Efecto: Un validador más débil que ETag, con precisión de un segundo; los clientes lo devuelven en If-Modified-Since. ETag prevalece cuando se envían ambos.

Diferencias entre clientes: Los navegadores la usan automáticamente; otros clientes necesitan que copies la fecha exacta.

Ejemplo en la Practice API, estado 304:

```bash
curl -i -H 'If-Modified-Since: Tue, 01 Dec 2026 09:00:00 GMT' http://127.0.0.1:8080/lab/cache/catalog
```

### Retry-After

Intención: Indicar cuánto esperar antes de reintentar, en segundos o como fecha.

Sintaxis: `Retry-After: 1`

Efecto: Se envía con 429, 503 y algunas redirecciones. Respétala y ponle un tope; reintentar antes solo añade carga.

Diferencias entre clientes: curl --retry la respeta; PowerShell 7 tiene -MaximumRetryCount y -RetryIntervalSec; urllib deja la espera a tu código.

Ejemplo en la Practice API, estado 503:

```bash
curl -i http://127.0.0.1:8080/lab/flaky
```

### WWW-Authenticate

Intención: Describir cómo autenticarse, enviada con 401 y a veces con 403.

Sintaxis: `WWW-Authenticate: Bearer realm="practice-api", error="invalid_token"`

Efecto: Enumera los esquemas aceptados y, en Bearer, un error como invalid_token o insufficient_scope con el scope necesario.

Diferencias entre clientes: Los navegadores piden credenciales ante desafíos Basic; curl puede responderlos con --anyauth; PowerShell y urllib solo informan el error salvo que haya un handler de autenticación.

Ejemplo en la Practice API, estado 401:

```bash
curl -i -H 'Authorization: Bearer practice-token-unknown' http://127.0.0.1:8080/lab/whoami
```

### Vary

Intención: Enumerar las cabeceras de la solicitud que cambiaron la respuesta.

Sintaxis: `Vary: Accept-Encoding`

Efecto: Las cachés deben guardar una copia por valor de esas cabeceras, para que un cuerpo gzip nunca se sirva a un cliente que no puede leerlo.

Diferencias entre clientes: Importa a navegadores, proxies y CDN; los clientes de línea de comandos sin caché la ignoran.

Ejemplo en la Practice API, estado 200:

```bash
curl -i --compressed http://127.0.0.1:8080/lab/report
```

### Link

Intención: Apuntar a recursos relacionados, como la página siguiente.

Sintaxis: `Link: </products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19>; rel="next"`

Efecto: El parámetro rel nombra la relación. Sigue la URL tal como viene; nunca construyas el siguiente cursor por tu cuenta.

Diferencias entre clientes: PowerShell 7 puede seguir rel next con -FollowRelLink; curl y urllib te dejan la lectura a ti.

Ejemplo en la Practice API, estado 200:

```bash
curl -i 'http://127.0.0.1:8080/products?limit=2'
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Cabeceras de solicitud](../request-headers/README.es.md) · [Siguiente: Media types](../media-types/README.es.md)
