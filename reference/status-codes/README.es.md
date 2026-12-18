# Status codes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar las entradas de la categoría Status codes por intención, sintaxis, efecto y diferencias entre clientes

## Cómo leer esta página

Cada entrada indica su intención, su sintaxis, su efecto y las diferencias entre clientes (curl, PowerShell, urllib de Python y navegadores). Los ejemplos se ejecutan en la Inventory Practice API local en 127.0.0.1, con sus datos ficticios; inicia un servidor nuevo antes de probarlos y escribe curl.exe en Windows.

## Entradas

### 200 OK

Intención: La solicitud tuvo éxito y el cuerpo lleva el resultado.

Sintaxis: `HTTP/1.1 200 OK`

Efecto: En GET el cuerpo es la representación; en otros métodos describe el resultado. Cacheable por defecto en GET y HEAD.

Diferencias entre clientes: Todos los clientes lo tratan como éxito; Invoke-RestMethod devuelve el cuerpo ya interpretado, urllib devuelve un objeto de respuesta.

Ejemplo en la Practice API, estado 200:

```bash
curl -i http://127.0.0.1:8080/lab/status/200
```

### 201 Created

Intención: Se creó un nuevo recurso.

Sintaxis: `HTTP/1.1 201 Created`

Efecto: La cabecera Location apunta al nuevo recurso y el cuerpo suele contenerlo. Repetir la solicitud puede crear otro.

Diferencias entre clientes: Los clientes no siguen Location automáticamente tras un 201; léelo tú. Invoke-RestMethod oculta las cabeceras salvo que uses -ResponseHeadersVariable.

Ejemplo en la Practice API, estado 201:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### 204 No Content

Intención: La solicitud tuvo éxito y a propósito no hay cuerpo.

Sintaxis: `HTTP/1.1 204 No Content`

Efecto: Común tras DELETE, OPTIONS o una actualización que no devuelve nada. Los clientes no deben esperar un cuerpo.

Diferencias entre clientes: curl no imprime nada tras las cabeceras; Invoke-RestMethod devuelve un resultado vacío; read de urllib devuelve bytes vacíos.

Ejemplo en la Practice API, estado 204:

```bash
curl -i -X OPTIONS http://127.0.0.1:8080/products
```

### 301 Moved Permanently

Intención: El recurso tiene una nueva URL permanente, indicada en Location.

Sintaxis: `HTTP/1.1 301 Moved Permanently`

Efecto: Clientes y cachés deben usar la nueva URL a partir de ahora. Algunos clientes cambian POST por GET al seguirlo; 308 lo prohíbe.

Diferencias entre clientes: curl solo sigue redirecciones con -L; PowerShell las sigue por defecto; urllib las sigue por defecto solo en GET y HEAD, convierte un POST en GET de 301 a 303 y lanza HTTPError en las demás escrituras; los navegadores las siguen y actualizan la barra de direcciones.

Ejemplo en la Practice API, estado 301:

```bash
curl -i http://127.0.0.1:8080/lab/status/301
```

### 304 Not Modified

Intención: La copia en caché que tiene el cliente sigue siendo válida.

Sintaxis: `HTTP/1.1 304 Not Modified`

Efecto: Respuesta a un GET condicional con If-None-Match o If-Modified-Since. No hay cuerpo; el cliente reutiliza la representación guardada.

Diferencias entre clientes: Los navegadores envían los validadores y gestionan el 304 solos; con curl, PowerShell y urllib envías la cabecera y guardas la copia tú. urllib lanza HTTPError para 304.

Ejemplo en la Practice API, estado 304:

```bash
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

### 400 Bad Request

Intención: La solicitud está mal formada: sintaxis, parámetros o cabeceras que el servidor no acepta.

Sintaxis: `HTTP/1.1 400 Bad Request`

Efecto: Corrige la solicitud antes de reintentar; reenviarla igual da la misma respuesta. El detail del problema indica qué está mal.

Diferencias entre clientes: curl termina con 0 salvo que se use --fail; Invoke-RestMethod lanza un error que debes capturar; urllib lanza HTTPError con el cuerpo legible.

Ejemplo en la Practice API, estado 400:

```bash
curl -i 'http://127.0.0.1:8080/products?category=tools&category=cables'
```

### 401 Unauthorized

Intención: La autenticación falta o no es válida.

Sintaxis: `HTTP/1.1 401 Unauthorized`

Efecto: La cabecera WWW-Authenticate indica qué esquemas se aceptan. Envía credenciales o reemplázalas; repetir la misma solicitud no sirve.

Diferencias entre clientes: Los navegadores muestran un diálogo de inicio de sesión para desafíos Basic; curl, PowerShell y urllib solo devuelven el error salvo que haya credenciales configuradas.

Ejemplo en la Practice API, estado 401:

```bash
curl -i http://127.0.0.1:8080/lab/whoami
```

### 403 Forbidden

Intención: El cliente es conocido, pero no tiene permiso para esto.

Sintaxis: `HTTP/1.1 403 Forbidden`

Efecto: Una decisión de autorización: se necesitan otras credenciales o más scopes. Reintentar con la misma credencial no puede funcionar.

Diferencias entre clientes: Todos los clientes lo muestran como error; ninguno reintenta ni pide credenciales automáticamente.

Ejemplo en la Practice API, estado 403:

```bash
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/admin
```

### 404 Not Found

Intención: No existe ningún recurso en esta URL, o el servidor no quiere decir que existe.

Sintaxis: `HTTP/1.1 404 Not Found`

Efecto: Revisa la ruta y el id. Un servidor puede responder 404 en lugar de 403 para ocultar que un recurso existe.

Diferencias entre clientes: Mismo tratamiento que otros errores del cliente en cada cliente; los navegadores muestran la página de error que envía el servidor.

Ejemplo en la Practice API, estado 404:

```bash
curl -i http://127.0.0.1:8080/products/99
```

### 422 Unprocessable Content

Intención: La solicitud está bien formada, pero su contenido incumple las reglas.

Sintaxis: `HTTP/1.1 422 Unprocessable Content`

Efecto: La validación falló: falta un campo obligatorio o un valor está fuera de rango. Corrige los datos, no la sintaxis.

Diferencias entre clientes: Se trata como otros errores del cliente; lee el detail del problema para mostrar al usuario qué cambiar.

Ejemplo en la Practice API, estado 422:

```bash
curl -i -X PUT -H 'Content-Type: application/json' -d '{"quantity":1}' http://127.0.0.1:8080/products/1
```

### 429 Too Many Requests

Intención: El cliente envió demasiadas solicitudes en una ventana de tiempo.

Sintaxis: `HTTP/1.1 429 Too Many Requests`

Efecto: Espera antes de reintentar; Retry-After, cuando existe, indica cuánto tiempo. Reintentar enseguida lo empeora.

Diferencias entre clientes: Ningún cliente espera por ti: curl tiene --retry, PowerShell 7 tiene -MaximumRetryCount y -RetryIntervalSec, urllib no trae nada integrado.

Ejemplo en la Practice API, estado 429:

```bash
curl -i http://127.0.0.1:8080/lab/status/429
```

### 503 Service Unavailable

Intención: El servidor no puede atender la solicitud ahora.

Sintaxis: `HTTP/1.1 503 Service Unavailable`

Efecto: Una condición temporal, como sobrecarga o mantenimiento. Reintenta más tarde con backoff, respetando Retry-After.

Diferencias entre clientes: curl --retry trata 503 como un error transitorio y lo reintenta; PowerShell 7 reintenta con -MaximumRetryCount; con urllib escribes el bucle tú.

Ejemplo en la Practice API, estado 503:

```bash
curl -i http://127.0.0.1:8080/lab/status/503
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Métodos](../methods/README.es.md) · [Siguiente: Cabeceras de solicitud](../request-headers/README.es.md)
