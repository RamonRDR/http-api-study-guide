# HTTP Message Inspector: solución de referencia

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Cómo usar esta página

Termina primero tu exchanges.md. Esta es una respuesta completa, no la única: compara los hechos y los motivos, no las palabras.

La cabecera Date se omitió en los bloques siguientes porque cambia en cada ejecución.

## Intercambio 1: GET con cuerpo

```bash
curl -i http://127.0.0.1:8080/products/3
```

```http
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.8.0
Content-Type: application/json
Content-Length: 104
Cache-Control: no-store

{"category":"storage","id":3,"name":"Storage box small","priceCents":890,"quantity":300,"sku":"STO-001"}
```

- HTTP/1.1 200 OK: la línea de estado, con la versión del protocolo, el código y su texto corto. La solicitud funcionó.
- Server y Date: qué programa respondió y cuándo. Cambian entre entornos y no forman parte del contrato.
- Content-Type: el cuerpo es JSON.
- Content-Length: el cuerpo tiene 104 bytes, así que el cliente sabe dónde termina.
- Cache-Control: no-store significa que ninguna caché puede guardar esta respuesta.
- La línea vacía cierra las cabeceras. Después viene el cuerpo.

## Intercambio 2: HEAD

```bash
curl -I http://127.0.0.1:8080/products/6
```

```http
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.8.0
Content-Type: application/json
Content-Length: 96
Cache-Control: no-store
```

HEAD pide las mismas cabeceras que GET, sin el cuerpo. Content-Length: 96 es el tamaño que tendría el cuerpo de GET, no el tamaño de lo enviado. Por eso la cabecera está presente y no viene nada después de la línea vacía. Las demás cabeceras significan lo mismo que en el intercambio 1.

## Intercambio 3: OPTIONS

```bash
curl -i -X OPTIONS http://127.0.0.1:8080/products
```

```http
HTTP/1.1 204 No Content
Server: InventoryPracticeAPI/0.8.0
Cache-Control: no-store
Allow: GET, HEAD, POST, OPTIONS
```

- 204 No Content: la solicitud funcionó y no hay cuerpo, así que no hay Content-Type ni Content-Length.
- Allow: los métodos que admite este recurso. El cliente descubre que aquí puede listar y crear, pero no puede enviar DELETE a toda la colección.

## Intercambio 4: redirección

```bash
curl -i http://127.0.0.1:8080/lab/status/301
```

```http
HTTP/1.1 301 Moved Permanently
Server: InventoryPracticeAPI/0.8.0
Content-Length: 0
Cache-Control: no-store
Location: /products
```

- 301 Moved Permanently: el recurso tiene una nueva dirección y el cambio es permanente.
- Location: la nueva dirección. Es relativa, así que el cliente la une al host actual y envía una segunda solicitud a http://127.0.0.1:8080/products. curl solo lo hace con -L.
- Content-Length: 0 dice que no sigue ningún cuerpo.

## Intercambio 5: revalidación

```bash
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

```http
HTTP/1.1 304 Not Modified
Server: InventoryPracticeAPI/0.8.0
Cache-Control: public, max-age=300
ETag: "catalog-v1"
Last-Modified: Tue, 01 Dec 2026 09:00:00 GMT
```

- 304 Not Modified: la copia que el cliente ya tiene sigue siendo válida, así que enviar el cuerpo otra vez sería un desperdicio.
- La cabecera If-None-Match de la solicitud lo hizo posible: llevó el ETag de la copia guardada, y el servidor encontró el mismo valor.
- Cache-Control: cualquier caché puede guardar la copia y usarla durante 300 segundos sin volver a preguntar.
- ETag y Last-Modified: la versión del recurso y la fecha de su último cambio.

## La solicitud que envió curl

Ejecuta curl -v http://127.0.0.1:8080/products/3 y lee las líneas que empiezan con el signo mayor que. La versión de curl en User-Agent será la tuya.

```http
> GET /products/3 HTTP/1.1
> Host: 127.0.0.1:8080
> User-Agent: curl/8.5.0
> Accept: */*
>
```

- GET /products/3 HTTP/1.1: la línea de solicitud, con el método, la ruta y la versión del protocolo.
- Host: el servidor y el puerto de destino. HTTP/1.1 lo exige.
- User-Agent: el programa cliente y su versión.
- Accept: el cliente acepta cualquier media type.
- La última línea está vacía: cierra las cabeceras, y este GET no tiene cuerpo.

## Otras respuestas buenas

Tus propias palabras son mejores que estas. Una buena respuesta explica cada línea, dice en cada intercambio si sigue un cuerpo y por qué, y relaciona HEAD, el 301 y el 304 con la cabecera que los explica.

## Navegación

[Volver al proyecto](../README.es.md)
