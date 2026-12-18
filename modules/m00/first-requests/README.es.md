# Tus primeras solicitudes con curl

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Enviar solicitudes GET con curl y leer status, cabeceras y cuerpo de cada respuesta

## Prerrequisitos

[Ejecutar la Inventory Practice API](../practice-api-setup/README.es.md), con el servidor en marcha en el puerto 8080.

## Conceptos

Sin opciones, curl envía una solicitud GET e imprime solo el cuerpo de la respuesta. La opción -i (include) imprime también la línea de estado y las cabeceras de la respuesta antes del cuerpo.

La Practice API tiene tres recursos: /health, la colección /products y un producto por id bajo /products/. La respuesta de una colección envuelve los elementos en un objeto con un conteo. Un producto que no existe devuelve el estado 404 con un cuerpo de problem details, una forma JSON estándar para errores.

## Ejemplos

Cuatro solicitudes en macOS o Linux:

```bash
curl http://127.0.0.1:8080/health
curl http://127.0.0.1:8080/products
curl -i http://127.0.0.1:8080/products/1
curl -i http://127.0.0.1:8080/products/999
```

En Windows, escribe curl.exe en lugar de curl, por ejemplo:

```powershell
curl.exe http://127.0.0.1:8080/health
curl.exe -i http://127.0.0.1:8080/products/1
```

## Resultados esperados

El primer comando imprime `{"apiVersion":"0.5.0","status":"ok"}`. El segundo imprime una línea de JSON que empieza así, con seis productos y un conteo de 6:

```text
{"count":6,"items":[{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"},...]}
```

El tercero imprime la línea de estado HTTP/1.1 200 OK, cabeceras como Content-Type: application/json y Content-Length: 102, una línea vacía y el cuerpo `{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"}`. El cuarto imprime HTTP/1.1 404 Not Found, Content-Type: application/problem+json y el cuerpo `{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}`.

## Errores comunes

Connection refused o Failed to connect: el servidor no está en marcha o usa otro puerto. Esperar que un 404 haga fallar a curl: curl considera éxito cualquier respuesta HTTP, así que lee la línea de estado con -i. Escribir una barra final o una ruta mal escrita como /product/1: la API responde 404 para rutas que no conoce.

## Seguridad

Las solicitudes GET solo leen datos, así que puedes repetirlas tantas veces como quieras. Las cuatro solicitudes se quedan en 127.0.0.1.

## Actividad guiada

Pide los productos 3 y 4 con -i. ¿Qué producto tiene cero unidades en stock? Luego pide /products/0 y /products/abc y compara sus códigos de estado y mensajes de detail con el 404 de arriba.

## Resumen

curl envía GET por defecto e imprime el cuerpo; -i añade la línea de estado y las cabeceras, que indican si la solicitud tuvo éxito.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Ejecutar la Inventory Practice API](../practice-api-setup/README.es.md) · [Siguiente: Leer un intercambio HTTP crudo](../reading-an-exchange/README.es.md)
