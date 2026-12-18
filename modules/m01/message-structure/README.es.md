# Estructura de un mensaje HTTP

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Distinguir línea inicial, sección de cabeceras y cuerpo en solicitudes y respuestas

## Prerrequisitos

[Leer un intercambio HTTP crudo](../../m00/reading-an-exchange/README.es.md), con la Practice API en marcha en el puerto 8080. Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales.

## Conceptos

Todo mensaje HTTP/1.1 tiene las mismas tres partes. Primero va la línea inicial: una línea de solicitud (método, destino y versión, como GET /products/3 HTTP/1.1) en una solicitud, o una línea de estado (versión, código de estado y frase, como HTTP/1.1 200 OK) en una respuesta.

Después viene la sección de cabeceras: un campo por línea, con el formato Nombre: valor, que termina con una línea vacía. La línea vacía es obligatoria, porque le indica al receptor dónde terminan las cabeceras.

Al final va un cuerpo opcional. Las solicitudes que envían datos, como POST, llevan uno; las solicitudes GET normalmente no. En la red las líneas terminan con retorno de carro y salto de línea, algo que curl te oculta.

## Ejemplos

Pide un producto con una transcripción detallada (curl.exe en Windows):

```bash
curl -v http://127.0.0.1:8080/products/3
```

Una solicitud con cuerpo, tal como viaja por la red cuando creas un producto en la lección sobre POST:

```http
POST /products HTTP/1.1
Host: 127.0.0.1:8080
Content-Type: application/json
Content-Length: 91

{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}
```

## Resultados esperados

La transcripción muestra la línea de solicitud GET /products/3 HTTP/1.1, tres cabeceras de solicitud y una línea vacía, luego la línea de estado, cinco cabeceras de respuesta, una línea vacía y el cuerpo:

```text
*   Trying 127.0.0.1:8080...
* Connected to 127.0.0.1 (127.0.0.1) port 8080
> GET /products/3 HTTP/1.1
> Host: 127.0.0.1:8080
> User-Agent: curl/8.5.0
> Accept: */*
>
< HTTP/1.1 200 OK
< Server: InventoryPracticeAPI/0.8.0
< Date: Fri, 18 Dec 2026 12:00:00 GMT
< Content-Type: application/json
< Content-Length: 104
< Cache-Control: no-store
<
{"category":"storage","id":3,"name":"Storage box small","priceCents":890,"quantity":300,"sku":"STO-001"}
```

En el mensaje POST, a la línea de solicitud, dos cabeceras y la línea vacía les sigue un cuerpo de exactamente 91 bytes, el valor de Content-Length.

## Errores comunes

Olvidar la línea vacía entre cabeceras y cuerpo al escribir un mensaje crudo a mano. Poner un espacio antes de los dos puntos en el nombre de una cabecera. Esperar que una solicitud GET lleve cuerpo. Leer las marcas de curl (asterisco, signos mayor que y menor que) como parte del mensaje.

## Seguridad

Leer mensajes es inofensivo. Las solicitudes crudas que escribes a mano van solo a 127.0.0.1, nunca a un servicio real.

## Actividad guiada

Ejecuta curl -v para /products/5 y clasifica cada línea de la transcripción como línea inicial, cabecera, línea vacía o cuerpo. Luego escribe a mano la línea de solicitud y las cabeceras que enviaría un GET para /products?category=tools.

## Resumen

Un mensaje HTTP es una línea inicial, campos de cabecera, una línea vacía y un cuerpo opcional, en ese orden.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Campos de cabecera](../headers/README.es.md)
