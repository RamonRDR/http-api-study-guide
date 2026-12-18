# Métodos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar las entradas de la categoría Métodos por intención, sintaxis, efecto y diferencias entre clientes

## Cómo leer esta página

Cada entrada indica su intención, su sintaxis, su efecto y las diferencias entre clientes (curl, PowerShell, urllib de Python y navegadores). Los ejemplos se ejecutan en la Inventory Practice API local en 127.0.0.1, con sus datos ficticios; inicia un servidor nuevo antes de probarlos y escribe curl.exe en Windows.

## Entradas

### GET

Intención: Leer una representación de un recurso.

Sintaxis: `GET /products/1 HTTP/1.1`

Efecto: Seguro, idempotente y cacheable; el servidor no debe cambiar estado. Un cuerpo en una solicitud GET no tiene significado definido.

Diferencias entre clientes: curl envía GET por defecto; Invoke-RestMethod y urllib.request.urlopen también; los navegadores lo usan en enlaces y en la barra de direcciones.

Ejemplo en la Practice API, estado 200:

```bash
curl -i http://127.0.0.1:8080/products/1
```

### HEAD

Intención: Obtener solo el estado y las cabeceras que devolvería un GET.

Sintaxis: `HEAD /products/6 HTTP/1.1`

Efecto: Seguro e idempotente; la respuesta no tiene cuerpo, pero puede llevar el Content-Length que tendría el cuerpo.

Diferencias entre clientes: curl -I envía HEAD (curl -X HEAD espera un cuerpo que nunca llega); PowerShell usa -Method Head; urllib necesita Request con method HEAD.

Ejemplo en la Practice API, estado 200:

```bash
curl -I http://127.0.0.1:8080/products/6
```

### POST

Intención: Enviar datos para que el recurso los procese, normalmente para crear un elemento de una colección.

Sintaxis: `POST /products HTTP/1.1`

Efecto: No es seguro ni idempotente: repetirlo puede crear duplicados salvo que se use una Idempotency-Key. Una creación responde 201 con Location.

Diferencias entre clientes: curl cambia a POST con -d o --json; PowerShell necesita -Method Post y -ContentType; urllib envía POST cuando se le da data.

Ejemplo en la Practice API, estado 201:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### PUT

Intención: Reemplazar todo el estado de un recurso por la representación enviada.

Sintaxis: `PUT /products/1 HTTP/1.1`

Efecto: Idempotente pero no seguro: enviar el mismo documento dos veces deja el mismo resultado. Los campos ausentes son un error en la Practice API, respondido con 422.

Diferencias entre clientes: curl necesita -X PUT con -d; PowerShell usa -Method Put; urllib usa Request con method PUT; los formularios HTML no envían PUT.

Ejemplo en la Practice API, estado 422:

```bash
curl -i -X PUT -H 'Content-Type: application/json' -d '{"quantity":1}' http://127.0.0.1:8080/products/1
```

### PATCH

Intención: Cambiar parte de un recurso con un documento de patch.

Sintaxis: `PATCH /products/1 HTTP/1.1`

Efecto: No es seguro ni idempotente en general; un JSON merge patch (application/merge-patch+json) reemplaza solo los campos que contiene.

Diferencias entre clientes: curl necesita -X PATCH; PowerShell usa -Method Patch; urllib usa Request con method PATCH; indica el media type del patch explícitamente en cada cliente.

Ejemplo en la Practice API, estado 422:

```bash
curl -i -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"priceCents":-5}' http://127.0.0.1:8080/products/1
```

### DELETE

Intención: Eliminar la asociación entre la URL y el recurso.

Sintaxis: `DELETE /products/6 HTTP/1.1`

Efecto: Idempotente: el estado tras uno o varios deletes es el mismo, aunque las llamadas siguientes puedan responder 404. El éxito suele ser 204 sin cuerpo.

Diferencias entre clientes: curl necesita -X DELETE; PowerShell usa -Method Delete; urllib usa Request con method DELETE; los navegadores solo lo envían desde scripts.

Ejemplo en la Practice API, estado 405:

```bash
curl -i -X DELETE http://127.0.0.1:8080/products
```

### OPTIONS

Intención: Preguntar qué métodos y opciones admite un recurso.

Sintaxis: `OPTIONS /products HTTP/1.1`

Efecto: Seguro e idempotente; la cabecera Allow enumera los métodos. Los navegadores también usan OPTIONS en las solicitudes preflight de CORS.

Diferencias entre clientes: curl necesita -X OPTIONS; PowerShell usa -Method Options; urllib usa Request con method OPTIONS; los navegadores envían preflights automáticamente.

Ejemplo en la Practice API, estado 204:

```bash
curl -i -X OPTIONS http://127.0.0.1:8080/products
```

### TRACE

Intención: Pedir al servidor que devuelva la solicitud recibida, para diagnóstico.

Sintaxis: `TRACE /products HTTP/1.1`

Efecto: Seguro e idempotente, pero suele estar desactivado porque las cabeceras devueltas pueden filtrar credenciales. La Practice API no lo implementa.

Diferencias entre clientes: curl puede enviarlo con -X TRACE; PowerShell con -Method Trace; los navegadores se niegan a enviar TRACE desde scripts.

### CONNECT

Intención: Pedir a un proxy que abra un túnel hacia otro host, normalmente para HTTPS.

Sintaxis: `CONNECT api.example.com:443 HTTP/1.1`

Efecto: Se usa entre un cliente y un proxy, no contra una API; tras una respuesta 2xx la conexión transporta bytes crudos. La Practice API no lo implementa.

Diferencias entre clientes: curl envía CONNECT por sí mismo cuando hay un proxy HTTPS configurado (-x o HTTPS_PROXY); PowerShell y urllib hacen lo mismo con su configuración de proxy.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Siguiente: Status codes](../status-codes/README.es.md)
