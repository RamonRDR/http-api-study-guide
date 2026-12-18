# Clases de status code

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Interpretar las cinco clases de status code y lo que cada una indica al cliente

## Prerrequisitos

[Estructura de un mensaje HTTP](../../m01/message-structure/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales. El recurso /lab/status existe solo para practicar: responde con el código de estado de su ruta.

## Conceptos

Toda respuesta lleva un código de estado de tres dígitos. El primer dígito es la clase, y un cliente que no conoce un código concreto debe tratarlo como el código x00 de su clase: un 299 desconocido se trata como 200, un 499 como 400.

Los códigos 1xx son informativos y preceden a la respuesta final; curl rara vez los muestra. 2xx significa que la solicitud tuvo éxito, 3xx que el cliente debe buscar en otro lugar, 4xx que la solicitud tiene un problema que el cliente debe corregir y 5xx que el servidor no pudo atender una solicitud válida.

La frase después del código, como OK o Not Found, es solo una pista para personas. Los programas deben decidir por el número.

## Ejemplos

Pide al lab un código de tres clases:

```bash
curl -i http://127.0.0.1:8080/lab/status/200
curl -i http://127.0.0.1:8080/lab/status/404
curl -i http://127.0.0.1:8080/lab/status/503
```

En Windows, escribe curl.exe, por ejemplo:

```powershell
curl.exe -i http://127.0.0.1:8080/lab/status/503
```

Las cinco clases de un vistazo:

```text
Class  Meaning        What the client should do
1xx    Informational  Wait for the final response
2xx    Success        Use the response
3xx    Redirection    Look at Location or reuse a cached copy
4xx    Client error   Fix the request (429: wait, then repeat)
5xx    Server error   Retry later only if the request is safe to repeat
```

## Resultados esperados

La primera solicitud devuelve HTTP/1.1 200 OK con `{"code":200,"reason":"OK"}`. La segunda devuelve HTTP/1.1 404 Not Found con un cuerpo de problem details. La tercera devuelve:

```text
HTTP/1.1 503 Service Unavailable
Server: InventoryPracticeAPI/0.5.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 112
Cache-Control: no-store
Retry-After: 30

{"detail":"The lab simulated this status code.","status":503,"title":"Service Unavailable","type":"about:blank"}
```

## Errores comunes

Comprobar la frase en lugar del número. Tratar todo código distinto de 200 como un fallo: 201 y 204 son éxitos. Tratar igual 4xx y 5xx: solo algunas respuestas 5xx merecen un reintento, mientras que la mayoría de las respuestas 4xx exige cambiar la solicitud; 429 pide esperar y enviar la misma solicitud otra vez. Esperar que curl falle con 404 o 503: sin opciones adicionales considera éxito cualquier respuesta HTTP.

## Seguridad

El lab solo devuelve respuestas preparadas; nada se rompe en el servidor cuando le pides 500 o 503.

## Actividad guiada

Pide /lab/status/201, /lab/status/308 y /lab/status/422 y escribe la clase y la acción esperada del cliente para cada uno. Luego pide /lab/status/418 y explica por qué el lab responde 404.

## Resumen

El primer dígito de un código de estado es su clase; los clientes deciden por el número y tratan los códigos desconocidos como el x00 de su clase.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: 2xx Éxito](../success-codes/README.es.md)
