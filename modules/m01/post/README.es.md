# POST

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Crear un recurso con POST y leer el Location del resultado

## Prerrequisitos

[GET y HEAD](../get-and-head/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales.

## Conceptos

POST pide al servidor que procese el cuerpo enviado según el recurso de destino. Enviar un documento JSON a una colección como /products normalmente crea un nuevo miembro.

Una creación exitosa responde 201 Created, una cabecera Location con la URL del nuevo recurso y, a menudo, la representación creada. El servidor asigna el id; el cliente no lo elige.

POST no es seguro ni idempotente: enviar la misma solicitud dos veces puede crear dos recursos o, como aquí, fallar la segunda vez porque el sku debe ser único.

## Ejemplos

Crea un producto, léelo de nuevo y repite la creación (macOS y Linux; curl envía POST por el -d):

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl http://127.0.0.1:8080/products/7
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

En Windows, Windows PowerShell 5.1 puede quitar las comillas dobles dentro de un argumento JSON, así que guarda el cuerpo en un archivo llamado product.json con exactamente este contenido:

```text
{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}
```

y envíalo con --data-binary:

```powershell
curl.exe -i -H "Content-Type: application/json" --data-binary "@product.json" http://127.0.0.1:8080/products
```

## Resultados esperados

La primera solicitud crea el producto 7:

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

El GET de /products/7 imprime el mismo JSON. El POST repetido devuelve HTTP/1.1 409 Conflict con el cuerpo `{"detail":"A product with this sku already exists.","status":409,"title":"Conflict","type":"about:blank"}`.

## Errores comunes

Olvidar -H 'Content-Type: application/json': curl envía entonces application/x-www-form-urlencoded y la API responde 415 Unsupported Media Type. Un JSON inválido, como comillas simples dentro del cuerpo, devuelve 400. Un campo ausente o incorrecto devuelve 422 con el primer problema en detail. Enviar un id en el cuerpo: el servidor asigna los ids y rechaza los campos desconocidos.

## Seguridad

POST cambia el estado del servidor. Aquí el cambio vive solo en memoria y desaparece al reiniciar la Practice API; con servicios reales, revisa la URL de destino antes de enviar.

## Actividad guiada

Reinicia el servidor y crea un producto con el sku TOL-004 en la categoría tools. Lee la cabecera Location y pide esa URL. Luego envía el mismo cuerpo con la categoría food y explica la respuesta 422.

## Resumen

POST envía un cuerpo para que el servidor lo procese; crear un recurso devuelve 201 Created con una cabecera Location, y repetirlo no es seguro.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: GET y HEAD](../get-and-head/README.es.md) · [Siguiente: PUT y PATCH](../put-and-patch/README.es.md)
