# Problem Details (RFC 9457)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Leer y producir cuerpos de error en formato problem details

## Prerrequisitos

[5xx Errores del servidor](../server-errors/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales. El recurso /lab/status existe solo para practicar: responde con el código de estado de su ruta.

## Conceptos

La RFC 9457 define una forma JSON estándar para los cuerpos de error, servida como application/problem+json. Sus miembros son type (una URI que identifica el tipo de problema; about:blank significa que el código de estado lo dice todo), title (un resumen corto de ese tipo), status (el código HTTP, repetido por comodidad), detail (una explicación de esta ocurrencia) e instance (una URI de esta ocurrencia, opcional).

Las APIs pueden añadir miembros de extensión, como una lista de campos inválidos. Los clientes deben decidir por status y type, mostrar detail a las personas e ignorar los miembros que no conocen.

## Ejemplos

Un producto inexistente y un sku inválido (curl.exe y un archivo JSON en Windows):

```bash
curl -i http://127.0.0.1:8080/products/999
curl -i -H 'Content-Type: application/json' -d '{"sku":"tool-3","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

## Resultados esperados

La primera solicitud devuelve:

```text
HTTP/1.1 404 Not Found
Server: InventoryPracticeAPI/0.4.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 90
Cache-Control: no-store

{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}
```

La segunda devuelve HTTP/1.1 422 Unprocessable Content con `{"detail":"Field sku must be three capital letters, a hyphen and three digits.","status":422,"title":"Unprocessable Content","type":"about:blank"}`. El title es el mismo para todo 422; el detail explica esta solicitud.

## Errores comunes

Analizar el texto de detail para decidir qué hacer: es para personas y puede cambiar. Enviar problem details con Content-Type application/json, lo que oculta el formato. Poner secretos o stack traces en detail. Suponer que toda API usa problem details: comprueba antes el media type.

## Seguridad

Los cuerpos de error suelen terminar en registros y ante los usuarios, así que mantenlos sin datos internos; la Practice API solo informa de lo que el cliente envió mal.

## Actividad guiada

Provoca tres problem details distintos en la Practice API (400, 405 y 409) y compara sus miembros. Luego escribe el cuerpo de problem details que devolverías para un producto sin stock al hacer un pedido.

## Resumen

Los problem details dan a los errores una forma estándar: type, title, status, detail e instance, servidos como application/problem+json.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: 5xx Errores del servidor](../server-errors/README.es.md) · [Siguiente: Diagnosticar solicitudes fallidas](../diagnosing-failures/README.es.md)
