# Mapear operaciones a métodos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Mapear operaciones de crear, leer, actualizar y eliminar a métodos y status codes

## Prerrequisitos

[Recursos y diseño de URIs](../resources-and-uris/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales. Pon entre comillas las URLs con ? o &, para que el shell las pase sin cambios.

## Conceptos

Crear, leer, actualizar y eliminar se corresponden con métodos sobre dos URIs: la colección y el elemento. El código de estado dice al cliente qué ocurrió, y la cabecera Location tras una creación le dice dónde está el nuevo elemento.

```text
Operation        Method and URI           Success
create           POST /products           201 Created + Location
read one         GET /products/{id}       200 OK
read many        GET /products            200 OK
replace          PUT /products/{id}       200 OK
update part      PATCH /products/{id}     200 OK
delete           DELETE /products/{id}    204 No Content
missing item     any method on it         404 Not Found
```

PUT sustituye el documento entero, así que debe estar completo; PATCH cambia solo los miembros que envía. Las acciones que no encajan, como cancelar un pedido, suelen modelarse como un cambio de estado (PATCH con un status) o como un nuevo recurso (POST /orders/7/cancellations).

## Ejemplos

El ciclo de vida completo de un producto. En Windows, escribe curl.exe, usa comillas dobles en las URLs y envía los cuerpos JSON desde un archivo, como en la lección de POST.

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl -i http://127.0.0.1:8080/products/7
curl -i -X PUT -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2790,"quantity":20}' http://127.0.0.1:8080/products/7
curl -i -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"quantity":5}' http://127.0.0.1:8080/products/7
curl -i -X DELETE http://127.0.0.1:8080/products/7
curl -i http://127.0.0.1:8080/products/7
```

## Resultados esperados

POST devuelve 201 con Location: /products/7, GET lo devuelve, PUT devuelve `{"category":"tools","id":7,"name":"Cable crimper","priceCents":2790,"quantity":20,"sku":"TOL-003"}`, PATCH devuelve `{"category":"tools","id":7,"name":"Cable crimper","priceCents":2790,"quantity":5,"sku":"TOL-003"}`, DELETE devuelve 204 y el GET final devuelve 404 con `{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}`.

## Errores comunes

Usar POST para todas las operaciones. Devolver 200 con un cuerpo vacío tras una eliminación en lugar de 204. Usar PUT con un documento parcial. Responder 200 cuando el elemento no existe.

## Seguridad

Todos los cambios de aquí quedan en memoria y desaparecen al reiniciar la Practice API.

## Actividad guiada

Asigna las operaciones de un servicio de pedidos ficticio (hacer, ver, cambiar cantidad, cancelar, listar por cliente) a métodos, URIs y códigos de éxito, y justifica las que no encajan directamente.

## Resumen

CRUD se corresponde con POST, GET, PUT o PATCH y DELETE sobre las URIs de colección y de elemento, cada uno con su código de éxito.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Recursos y diseño de URIs](../resources-and-uris/README.es.md) · [Siguiente: Representaciones y nombres de campos](../representations/README.es.md)
