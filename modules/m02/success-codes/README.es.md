# 2xx Éxito

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Elegir entre 200, 201, 202 y 204 para respuestas exitosas

## Prerrequisitos

[Clases de status code](../status-code-classes/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales. El recurso /lab/status existe solo para practicar: responde con el código de estado de su ruta.

## Conceptos

200 OK devuelve la representación pedida o el resultado de una acción. 201 Created informa de un nuevo recurso; la cabecera Location apunta a él. 202 Accepted significa que la solicitud se puso en cola y se procesará después, así que el cliente debe volver a consultar. 204 No Content significa éxito sin nada que devolver.

Elige el código más específico: una creación que responde 200 oculta la nueva URL, y un 200 con cuerpo vacío es menos claro que un 204.

## Ejemplos

Leer, crear, aceptar y eliminar (en Windows usa curl.exe y envía el JSON desde un archivo, como en la lección de POST):

```bash
curl -i http://127.0.0.1:8080/products/1
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl -i http://127.0.0.1:8080/lab/status/202
curl -i -X DELETE http://127.0.0.1:8080/products/7
```

```powershell
curl.exe -i -H "Content-Type: application/json" --data-binary "@product.json" http://127.0.0.1:8080/products
```

## Resultados esperados

El GET devuelve 200 con el producto 1. El POST devuelve:

```text
HTTP/1.1 201 Created
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 98
Cache-Control: no-store
Location: /products/7

{"category":"tools","id":7,"name":"Cable crimper","priceCents":2990,"quantity":25,"sku":"TOL-003"}
```

El lab devuelve HTTP/1.1 202 Accepted con `{"code":202,"reason":"Accepted"}`, y el DELETE devuelve HTTP/1.1 204 No Content sin cuerpo y sin Content-Length.

## Errores comunes

Ignorar Location después de un 201 y adivinar la nueva URL. Tratar 202 como terminado: el trabajo todavía puede fallar después. Esperar un cuerpo en un 204. Devolver 200 con un mensaje de error dentro del cuerpo, lo que oculta los fallos a todo cliente que mira el estado.

## Seguridad

El POST y el DELETE solo cambian datos en memoria, que se restauran al reiniciar la Practice API.

## Actividad guiada

Reinicia el servidor, crea un producto con un sku nuevo y sigue su Location con GET. Luego elimínalo, repite el GET y explica el 404.

## Resumen

200 devuelve contenido, 201 crea y apunta con Location, 202 acepta para después, 204 tiene éxito sin cuerpo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Clases de status code](../status-code-classes/README.es.md) · [Siguiente: 3xx Redirección](../redirects/README.es.md)
