# Qué son HTTP y las APIs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar qué son HTTP y una API y cómo una API web usa HTTP para intercambiar datos

## Prerrequisitos

Ninguno. Esta es la primera lección de la guía; solo necesitas un editor de texto o un navegador para leerla.

## Conceptos

HTTP (Hypertext Transfer Protocol) es un protocolo textual de solicitud y respuesta. Un cliente envía un mensaje de solicitud que indica un método y un destino; el servidor contesta con un mensaje de respuesta que trae un código de estado de tres dígitos, campos de cabecera y, a menudo, un cuerpo.

Una API (interfaz de programación de aplicaciones) es un contrato que permite a un programa usar otro. Una API web publica ese contrato sobre HTTP: cada recurso tiene una URL, cada operación usa un método como GET y los datos viajan en un formato como JSON.

HTTP no guarda estado: cada solicitud lleva todo lo que el servidor necesita para responderla. Los mismos mensajes funcionan desde un navegador, curl, un script u otro servidor, y por eso HTTP es el idioma común de las APIs web.

## Ejemplos

El intercambio de abajo es lo que un cliente y la Inventory Practice API de esta guía se envían cuando el cliente pide el producto 1. Lo reproducirás en la lección Tus primeras solicitudes con curl.

```http
GET /products/1 HTTP/1.1
Host: 127.0.0.1:8080
Accept: */*

HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 102
Cache-Control: no-store

{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"}
```

## Resultados esperados

Lee el intercambio de arriba abajo: la línea de solicitud GET /products/1 HTTP/1.1, la cabecera Host y una línea vacía terminan la solicitud. La respuesta empieza con la línea de estado HTTP/1.1 200 OK, luego vienen las cabeceras, una línea vacía y un cuerpo JSON que describe el USB-C cable 1 m con 120 unidades en stock.

## Errores comunes

Creer que HTTP y el navegador son lo mismo: el navegador es solo uno de los clientes HTTP. Creer que toda API es una API web: las bibliotecas y los sistemas operativos también tienen APIs que nunca usan HTTP. Tratar HTTP como un lenguaje de programación: es un formato de mensaje y un conjunto de reglas, no código.

## Seguridad

Esta lección solo lee texto. En toda la guía, cada solicitud va a la Practice API local en la dirección de loopback 127.0.0.1, con datos ficticios; nunca necesitas una cuenta real, un token ni un servicio de terceros.

## Actividad guiada

Escribe, con tus palabras, las cinco partes de la respuesta de arriba: línea de estado, cabeceras, línea vacía, cuerpo y los campos del JSON. Después nombra dos programas que usas a diario y que probablemente hablan con una API web.

## Resumen

HTTP es un protocolo de solicitud y respuesta sin estado; una API web es un contrato publicado sobre HTTP con URLs, métodos, códigos de estado y formatos de datos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Clientes, servidores y el ciclo solicitud–respuesta](../clients-and-servers/README.es.md)
