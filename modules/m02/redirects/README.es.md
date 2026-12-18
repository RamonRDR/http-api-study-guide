# 3xx Redirección

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Seguir redirecciones con seguridad y diferenciar 301, 302, 303, 307, 308 y 304

## Prerrequisitos

[2xx Éxito](../success-codes/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales. El recurso /lab/status existe solo para practicar: responde con el código de estado de su ruta.

## Conceptos

Una respuesta 3xx le dice al cliente que busque en otro lugar; la cabecera Location lleva la nueva URL, que puede ser relativa, como /products aquí. 301 Moved Permanently y 308 Permanent Redirect dicen que el cambio es permanente; 302 Found y 307 Temporary Redirect dicen que es temporal; 303 See Other envía al cliente a otro recurso con GET, normalmente después de un POST.

307 y 308 exigen que el cliente repita el mismo método y el mismo cuerpo; con 301 y 302, muchos clientes convierten POST en GET. 304 Not Modified es distinto: responde a una solicitud condicional e indica al cliente que reutilice su copia en caché, como muestra el módulo de caché.

curl no sigue redirecciones a menos que añadas -L. Seguirlas a ciegas es arriesgado: una redirección puede enviar credenciales o un cuerpo a otro host, y los bucles deben tener límite.

## Ejemplos

Inspecciona una redirección, síguela e inspecciona una temporal (curl.exe en Windows):

```bash
curl -i http://127.0.0.1:8080/lab/status/301
curl -L http://127.0.0.1:8080/lab/status/301
curl -i http://127.0.0.1:8080/lab/status/307
```

## Resultados esperados

La primera solicitud muestra la redirección en sí:

```text
HTTP/1.1 301 Moved Permanently
Server: InventoryPracticeAPI/0.5.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Length: 0
Cache-Control: no-store
Location: /products
```

Con -L, curl pide /products e imprime la lista de productos, que empieza así:

```text
{"count":6,"items":[{"category":"cables","id":1,"name":"USB-C cable 1 m",...]}
```

La respuesta 307 es igual salvo por su línea de estado, HTTP/1.1 307 Temporary Redirect.

## Errores comunes

Esperar que curl siga redirecciones por defecto. Actualizar marcadores o URLs guardadas tras una redirección temporal. Usar 302 cuando el método debe mantenerse: usa 307. Seguir redirecciones a otro host enviando una cabecera Authorization.

## Seguridad

Aquí todo Location apunta de vuelta a 127.0.0.1. Con servicios reales, comprueba adónde lleva una redirección antes de seguirla con credenciales; curl descarta Authorization cuando cambia el host, salvo que le indiques otra cosa.

## Actividad guiada

Pide /lab/status/303 con -i y luego con -L, y explica qué haría un navegador después de enviar un formulario que recibe 303. Luego enumera cuáles de 301, 302, 303, 307 y 308 puede guardar un cliente como permanentes.

## Resumen

Las respuestas 3xx apuntan a otro lugar mediante Location; 301 y 308 son permanentes, 302 y 307 temporales, 303 cambia a GET y curl solo sigue con -L.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: 2xx Éxito](../success-codes/README.es.md) · [Siguiente: 4xx Errores del cliente](../client-errors/README.es.md)
