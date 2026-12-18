# Clientes, servidores y el ciclo solicitud–respuesta

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Describir los roles de cliente y servidor y seguir un ciclo de solicitud y respuesta

## Prerrequisitos

[Qué son HTTP y las APIs](../what-is-http-and-an-api/README.es.md).

## Conceptos

El cliente inicia todo intercambio: abre una conexión, envía una solicitud y espera. El servidor escucha en una dirección y un puerto, lee la solicitud, decide qué hacer y envía exactamente una respuesta. Los navegadores, curl y las aplicaciones móviles son clientes; la Inventory Practice API es un servidor.

Un ciclo de solicitud y respuesta tiene cuatro pasos: el cliente se conecta, el cliente envía la solicitud, el servidor la procesa y el servidor devuelve la respuesta. Con HTTP/1.1 la conexión puede seguir abierta y llevar el siguiente ciclo, pero cada solicitud sigue recibiendo su propia respuesta.

El servidor nunca envía una respuesta que nadie pidió. Si el servidor no está en marcha, el cliente recibe un error de conexión en lugar de un código de estado HTTP: sin código de estado, la solicitud nunca llegó a un servidor HTTP.

## Ejemplos

Un health check es el ciclo útil más pequeño. El cliente pregunta si el servicio está activo y el servidor responde con un documento JSON corto:

```http
GET /health HTTP/1.1
Host: 127.0.0.1:8080

HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 36
Cache-Control: no-store

{"apiVersion":"0.1.0","status":"ok"}
```

## Resultados esperados

El cliente envió una solicitud (GET /health) y recibió una respuesta con estado 200 y el cuerpo `{"apiVersion":"0.1.0","status":"ok"}`. Si la Practice API estuviera detenida, curl informaría que no pudo conectarse y no habría ninguna línea de estado.

## Errores comunes

Esperar que el servidor envíe datos sin una solicitud. Confundir un error de conexión (el servidor no es accesible) con un estado de error HTTP como 404 (el servidor respondió, pero el recurso no existe). Suponer que cliente y servidor deben estar en computadoras distintas: en esta guía ambos se ejecutan en tu máquina.

## Seguridad

Tu computadora cumple los dos papeles en esta guía. La Practice API escucha solo en 127.0.0.1, así que ninguna otra computadora de tu red puede enviarle solicitudes.

## Actividad guiada

Dibuja los cuatro pasos del ciclo de arriba como cajas y flechas. Marca qué pasos ocurren en el cliente y cuáles en el servidor, y dónde un error de conexión detendría el ciclo.

## Resumen

El cliente envía una solicitud y el servidor devuelve una respuesta; la ausencia de código de estado significa que ningún servidor HTTP respondió.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Qué son HTTP y las APIs](../what-is-http-and-an-api/README.es.md) · [Siguiente: Anatomía de una URL](../url-anatomy/README.es.md)
