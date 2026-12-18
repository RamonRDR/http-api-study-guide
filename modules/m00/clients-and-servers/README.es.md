# Clientes, servidores y el ciclo solicitud–respuesta

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Describir los roles de cliente y servidor y seguir un ciclo de solicitud y respuesta

## Prerrequisitos

[Qué son HTTP y las APIs](../what-is-http-and-an-api/README.es.md).

## Conceptos

El cliente inicia todo intercambio: abre una conexión, envía una solicitud y espera. El servidor escucha en una dirección y un puerto, lee la solicitud, decide qué hacer y envía exactamente una respuesta. Los navegadores, curl y las aplicaciones móviles son clientes; la Inventory Practice API es un servidor.

Un ciclo de solicitud y respuesta tiene cuatro pasos: el cliente se conecta, el cliente envía la solicitud, el servidor la procesa y el servidor devuelve la respuesta. Con HTTP/1.1 la conexión puede seguir abierta y llevar el siguiente ciclo, pero cada solicitud sigue recibiendo su propia respuesta.

El servidor nunca envía una respuesta que nadie pidió. Si el cliente no recibe ninguna línea de estado, no llegó ninguna respuesta HTTP: puede que el servidor no esté en marcha (conexión rechazada), que la red haya fallado o que el servidor haya recibido e incluso procesado la solicitud sin responder antes de que el cliente se rindiera. Por eso la falta de respuesta no prueba que la solicitud no se haya procesado, lo que importa antes de repetir una solicitud que modifica datos.

## Ejemplos

Un health check es el ciclo útil más pequeño. El cliente pregunta si el servicio está activo y el servidor responde con un documento JSON corto:

```http
GET /health HTTP/1.1
Host: 127.0.0.1:8080

HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 36
Cache-Control: no-store

{"apiVersion":"0.5.0","status":"ok"}
```

## Resultados esperados

El cliente envió una solicitud (GET /health) y recibió una respuesta con estado 200 y el cuerpo `{"apiVersion":"0.5.0","status":"ok"}`. Si la Practice API estuviera detenida, curl informaría que no pudo conectarse y no habría ninguna línea de estado.

## Errores comunes

Esperar que el servidor envíe datos sin una solicitud. Confundir un error de conexión (el servidor no es accesible) con un estado de error HTTP como 404 (el servidor respondió, pero el recurso no existe). Suponer que cliente y servidor deben estar en computadoras distintas: en esta guía ambos se ejecutan en tu máquina.

## Seguridad

Tu computadora cumple los dos papeles en esta guía. La Practice API escucha solo en 127.0.0.1, así que ninguna otra computadora de tu red puede enviarle solicitudes.

## Actividad guiada

Dibuja los cuatro pasos del ciclo de arriba como cajas y flechas. Marca qué pasos ocurren en el cliente y cuáles en el servidor, y dónde un error de conexión detendría el ciclo.

## Resumen

El cliente envía una solicitud y el servidor devuelve una respuesta; sin línea de estado no llegó ninguna respuesta HTTP, lo que no prueba que la solicitud nunca se haya procesado.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Qué son HTTP y las APIs](../what-is-http-and-an-api/README.es.md) · [Siguiente: Anatomía de una URL](../url-anatomy/README.es.md)
