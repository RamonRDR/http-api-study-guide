# Diagnosticar solicitudes fallidas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Separar fallas de red, del cliente y del servidor usando status, cabeceras y salida detallada

## Prerrequisitos

[Problem Details (RFC 9457)](../problem-details/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales. El recurso /lab/status existe solo para practicar: responde con el código de estado de su ruta.

## Conceptos

Diagnostica una solicitud fallida por capas. Ninguna línea de estado significa que no llegó ninguna respuesta HTTP: DNS, conexión, TLS, proxy o timeout, y la solicitud puede haberse procesado o no. Un 4xx significa que el servidor respondió y culpa a la solicitud. Un 5xx significa que falló el servidor o un gateway.

Luego lee la evidencia: la URL y el método exactos en las líneas de solicitud detalladas, el código de estado, las cabeceras de la respuesta (Allow, Retry-After, WWW-Authenticate, Content-Type) y el problem details. Dos respuestas 404 pueden significar cosas distintas: una ruta desconocida es una errata en la URL, un id desconocido es un recurso ausente.

En los problemas de conexión, curl imprime su propio error en lugar de una respuesta, por ejemplo Failed to connect cuando nada escucha en el puerto. Pruébalo con `curl http://127.0.0.1:8099/health` sin nada en marcha en el puerto 8099.

## Ejemplos

Una errata en la ruta, un producto inexistente y un error de gateway detallado (curl.exe en Windows):

```bash
curl -i http://127.0.0.1:8080/product/1
curl -i http://127.0.0.1:8080/products/99
curl -v http://127.0.0.1:8080/lab/status/502
```

En Windows, escribe curl.exe, por ejemplo:

```powershell
curl.exe -v http://127.0.0.1:8080/lab/status/502
```

## Resultados esperados

La primera solicitud devuelve 404 con `{"detail":"No resource matches this path.","status":404,"title":"Not Found","type":"about:blank"}` porque /product no es un recurso; la segunda devuelve 404 con `{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}` porque la ruta es correcta pero el producto 99 no existe. La solicitud detallada muestra la línea de solicitud GET /lab/status/502 HTTP/1.1 y la respuesta HTTP/1.1 502 Bad Gateway, así que el fallo está del lado del servidor y la solicitud en sí era correcta.

## Errores comunes

Cambiar varias cosas a la vez al depurar. Leer solo el cuerpo y no ver la línea de estado. Suponer que un 404 siempre significa un registro ausente. Tratar los mensajes de error del propio curl como respuestas HTTP, o al revés.

## Seguridad

Las transcripciones detalladas pueden exponer credenciales; quita las cabeceras Authorization y las cookies antes de compartirlas. Nunca desactives la verificación de TLS para que desaparezca un error.

## Actividad guiada

Detén la Practice API y ejecuta curl -v contra /health; anota qué capa falló. Vuelve a iniciarla y produce un fallo de cada tipo (404 de ruta, 404 de id, 405, 415), describiendo cómo los distinguiste.

## Resumen

Diagnostica por capas: sin respuesta, error del cliente o error del servidor; luego usa la línea de solicitud, el estado, las cabeceras y el problem details para encontrar la causa.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Problem Details (RFC 9457)](../problem-details/README.es.md)
