# Leer un intercambio HTTP crudo

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Leer línea a línea la transcripción detallada de una solicitud y una respuesta

## Prerrequisitos

[Tus primeras solicitudes con curl](../first-requests/README.es.md), con la Practice API en marcha en el puerto 8080.

## Conceptos

La opción -v (verbose) hace que curl muestre el intercambio completo. Las líneas que empiezan con un asterisco son notas de curl sobre la conexión; las que empiezan con el signo mayor que son la solicitud que curl envió; las que empiezan con el signo menor que son las cabeceras de la respuesta recibida. El cuerpo viene después, sin prefijo.

La opción -I envía una solicitud HEAD: el servidor devuelve la misma línea de estado y las mismas cabeceras que para GET, pero sin cuerpo. Es una forma barata de comprobar que un recurso existe y de leer sus cabeceras.

Todo mensaje tiene la misma forma: una línea inicial, campos de cabecera como Nombre: valor, una línea vacía y un cuerpo opcional. Content-Length le dice al receptor cuántos bytes de cuerpo debe leer.

## Ejemplos

Un GET detallado y una solicitud HEAD (curl.exe en Windows):

```bash
curl -v http://127.0.0.1:8080/products/2
curl -I http://127.0.0.1:8080/health
```

## Resultados esperados

El comando detallado imprime una transcripción como la de abajo. Tu línea Date y la versión del User-Agent serán distintas; curl escribe las notas de progreso en la salida de error y el cuerpo en la salida estándar.

```text
*   Trying 127.0.0.1:8080...
* Connected to 127.0.0.1 (127.0.0.1) port 8080
> GET /products/2 HTTP/1.1
> Host: 127.0.0.1:8080
> User-Agent: curl/8.5.0
> Accept: */*
>
< HTTP/1.1 200 OK
< Server: InventoryPracticeAPI/0.4.0
< Date: Fri, 18 Dec 2026 12:00:00 GMT
< Content-Type: application/json
< Content-Length: 100
< Cache-Control: no-store
<
{"category":"cables","id":2,"name":"HDMI cable 2 m","priceCents":2450,"quantity":45,"sku":"CBL-002"}
```

La solicitud HEAD imprime solo la línea de estado y las cabeceras, con Content-Length: 36 que anuncia el tamaño del cuerpo que devolvería un GET:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.4.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 36
Cache-Control: no-store
```

## Errores comunes

Copiar los prefijos mayor que y menor que en una solicitud: son solo marcas de la transcripción. Usar -I y esperar un cuerpo. Usar -X HEAD en lugar de -I: curl se queda esperando un cuerpo que nunca llega. Leer las notas de curl que empiezan con asterisco como parte del mensaje HTTP.

## Seguridad

Las transcripciones detalladas pueden contener cabeceras sensibles como Authorization o cookies. Aquí solo tienen datos ficticios; con servicios reales, quita las credenciales antes de compartir una transcripción.

## Actividad guiada

Ejecuta curl -v contra /products/999 e identifica la línea de solicitud, la línea de estado, el valor de Content-Type y el cuerpo de problem details. Luego ejecuta curl -I contra /products y compara su Content-Length con el tamaño del cuerpo de un GET normal.

## Resumen

curl -v muestra la solicitud, las cabeceras de la respuesta y el cuerpo; curl -I envía HEAD y muestra solo la línea de estado y las cabeceras.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Tus primeras solicitudes con curl](../first-requests/README.es.md)
