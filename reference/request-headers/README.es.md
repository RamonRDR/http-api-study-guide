# Cabeceras de solicitud

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar las entradas de la categoría Cabeceras de solicitud por intención, sintaxis, efecto y diferencias entre clientes

## Cómo leer esta página

Cada entrada indica su intención, su sintaxis, su efecto y las diferencias entre clientes (curl, PowerShell, urllib de Python y navegadores). Los ejemplos se ejecutan en la Inventory Practice API local en 127.0.0.1, con sus datos ficticios; inicia un servidor nuevo antes de probarlos y escribe curl.exe en Windows.

## Entradas

### Host

Intención: Indicar el host y el puerto al que va la solicitud.

Sintaxis: `Host: 127.0.0.1:8080`

Efecto: Obligatorio en HTTP/1.1; una dirección de servidor puede atender varios sitios, y Host elige el sitio. Un Host equivocado puede llegar a la aplicación equivocada.

Diferencias entre clientes: Todo cliente lo define a partir de la URL; curl -v lo muestra, y curl -H 'Host: nombre' lo reemplaza para pruebas.

Ejemplo en la Practice API, estado 200:

```bash
curl -v http://127.0.0.1:8080/products/3
```

### Accept

Intención: Decir al servidor qué media types puede manejar el cliente.

Sintaxis: `Accept: application/json`

Efecto: Guía la negociación de contenido; los valores q ordenan alternativas y q=0 excluye una. La Practice API responde 406 cuando se excluye JSON.

Diferencias entre clientes: curl envía por defecto un Accept que permite cualquier tipo; urllib no envía Accept salvo que lo añadas; los navegadores envían una lista larga que favorece HTML.

Ejemplo en la Practice API, estado 200:

```bash
curl -i -H 'Accept: application/json' http://127.0.0.1:8080/products/5
```

### Accept-Encoding

Intención: Enumerar las codificaciones de contenido, como gzip, que el cliente puede descomprimir.

Sintaxis: `Accept-Encoding: gzip, br;q=0.8`

Efecto: El servidor puede comprimir el cuerpo e indicarlo en Content-Encoding, añadiendo Vary: Accept-Encoding para las cachés. q=0 rechaza una codificación.

Diferencias entre clientes: curl solo lo envía con --compressed, que también descomprime; los navegadores y PowerShell 7 descomprimen automáticamente; urllib nunca descomprime por ti.

Ejemplo en la Practice API, estado 200:

```bash
curl -i -H 'Accept-Encoding: gzip;q=0' http://127.0.0.1:8080/lab/report
```

### Content-Type

Intención: Declarar el media type del cuerpo enviado.

Sintaxis: `Content-Type: application/json`

Efecto: El servidor interpreta el cuerpo según él; un tipo que no acepta da 415. Añade charset solo cuando el tipo lo permita.

Diferencias entre clientes: curl -d envía application/x-www-form-urlencoded salvo que lo indiques, mientras --json pone JSON; PowerShell usa -ContentType; urllib envía codificación de formulario por defecto.

Ejemplo en la Practice API, estado 415:

```bash
curl -i -H 'Content-Type: text/plain' -d 'hello' http://127.0.0.1:8080/products
```

### Content-Length

Intención: Indicar el tamaño del cuerpo de la solicitud en bytes.

Sintaxis: `Content-Length: 89`

Efecto: Permite al servidor saber dónde termina el cuerpo. La Practice API responde 411 cuando llega un cuerpo sin él y 413 cuando es demasiado grande.

Diferencias entre clientes: Los cuatro clientes lo calculan a partir del cuerpo; nunca lo pongas a mano, porque un valor erróneo corrompe el intercambio.

### Authorization

Intención: Enviar las credenciales que autentican al cliente.

Sintaxis: `Authorization: Bearer practice-token-reader`

Efecto: Primero va el esquema (Basic, Bearer) y luego la credencial. En HTTP plano cualquiera en el camino puede leerla; usa HTTPS fuera del loopback.

Diferencias entre clientes: curl -u construye Basic, -H pone cualquier esquema; PowerShell 7 tiene -Authentication y -Token; urllib necesita la cabecera o un handler de autenticación. curl la descarta cuando una redirección sale del host.

Ejemplo en la Practice API, estado 200:

```bash
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/whoami
```

### If-None-Match

Intención: Pedir el cuerpo solo si el ETag actual difiere del que tiene el cliente.

Sintaxis: `If-None-Match: "catalog-v1"`

Efecto: Una coincidencia responde 304 sin cuerpo, y el cliente reutiliza su copia. Se usa comparación débil, así que las etiquetas W/ también coinciden.

Diferencias entre clientes: Los navegadores la añaden desde su caché; con curl, PowerShell y urllib guardas el ETag y lo envías tú.

Ejemplo en la Practice API, estado 304:

```bash
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

### If-Match

Intención: Aplicar un cambio solo si el recurso aún tiene el ETag que leyó el cliente.

Sintaxis: `If-Match: "settings-v1"`

Efecto: Evita actualizaciones perdidas: una diferencia responde 412 sin cambiar nada. Un servidor puede exigirla y responder 428 cuando falta.

Diferencias entre clientes: Ningún cliente la añade por ti; lee el ETag del GET y envíalo con el PUT o PATCH.

Ejemplo en la Practice API, estado 200:

```bash
curl -i -X PUT -H 'Content-Type: application/json' -H 'If-Match: "settings-v1"' -d '{"lowStockThreshold":8}' http://127.0.0.1:8080/lab/settings
```

### Idempotency-Key

Intención: Hacer que sea seguro reintentar una solicitud no idempotente, como POST.

Sintaxis: `Idempotency-Key: order-2026-0001`

Efecto: El servidor guarda la primera respuesta de la clave y la repite en los reintentos; la misma clave con otro cuerpo se rechaza. La Practice API marca las repeticiones con Idempotent-Replayed.

Diferencias entre clientes: Una cabecera normal en todo cliente; genera una clave por operación y reutilízala solo al reintentar esa operación.

Ejemplo en la Practice API, estado 201:

```bash
curl -i -H 'Idempotency-Key: order-2026-0001' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### User-Agent

Intención: Identificar el software cliente.

Sintaxis: `User-Agent: inventory-lesson/1.0`

Efecto: Útil en logs y soporte; nunca lo uses para decisiones de seguridad, porque cualquier cliente puede enviar cualquier valor.

Diferencias entre clientes: curl envía curl/versión, PowerShell envía un texto compatible con Mozilla que menciona PowerShell, urllib envía Python-urllib/versión; cada uno permite reemplazarlo.

Ejemplo en la Practice API, estado 200:

```bash
curl -i -H 'User-Agent: inventory-lesson/1.0' http://127.0.0.1:8080/health
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Status codes](../status-codes/README.es.md) · [Siguiente: Cabeceras de respuesta](../response-headers/README.es.md)
