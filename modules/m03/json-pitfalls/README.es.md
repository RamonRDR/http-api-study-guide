# Números, fechas y null en JSON

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Evitar trampas de precisión, formato de fecha y null frente a ausente en JSON

## Prerrequisitos

[Sintaxis y tipos de JSON](../json-syntax/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales. El recurso /lab/echo existe solo para practicar: informa cómo interpretó el servidor el cuerpo enviado y no cambia nada.

## Conceptos

JSON tiene un solo tipo numérico y no dice nada de enteros ni de precisión. Muchos clientes, JavaScript incluido, leen todo número como un float de 64 bits, que solo es exacto hasta 9007199254740991; los identificadores mayores cambian sin aviso. Envía los identificadores grandes y los importes como strings o como céntimos enteros, como hace esta API con priceCents.

Los números JSON son valores, no grafías: 2.99e3 y 2990.0 significan 2990, y esta API, como JSON Schema, los acepta como el entero 2990 y guarda 2990. Un valor con parte fraccionaria, como 29.9, no es entero, y un número demasiado grande para un float, como 1e400, se rechaza como JSON inválido. JSON no tiene tipo de fecha: envía las fechas como strings en formato RFC 3339 con un desfase explícito, como Z para UTC.

Null y ausente son cosas distintas. En un JSON Merge Patch, un miembro ausente significa déjalo como está y null significa elimínalo; un campo obligatorio como quantity no se puede eliminar, así que el servidor responde 422.

## Ejemplos

Un precio con fracción, un precio entero escrito con exponente, un número grande, una fecha, un null y un patch vacío. En Windows, escribe curl.exe y envía los cuerpos JSON desde un archivo guardado en UTF-8, como en la lección de POST; Windows PowerShell 5.1 puede quitar las comillas internas de los argumentos -d.

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":29.9,"quantity":25}' http://127.0.0.1:8080/products
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2.99e3,"quantity":25}' http://127.0.0.1:8080/products
curl -i -H 'Content-Type: application/json' -d '{"id":12345678901234567890,"ratio":0.1}' http://127.0.0.1:8080/lab/echo
curl -i -H 'Content-Type: application/json' -d '{"shippedAt":"2026-12-18T12:00:00Z"}' http://127.0.0.1:8080/lab/echo
curl -i -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"quantity":null}' http://127.0.0.1:8080/products/1
curl -i -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{}' http://127.0.0.1:8080/products/1
```

## Resultados esperados

El precio 29.9 devuelve HTTP/1.1 422 Unprocessable Content con `{"detail":"Field priceCents must be an integer from 0 to 100000000.","status":422,"title":"Unprocessable Content","type":"about:blank"}`; el precio 2.99e3 devuelve 201 Created, y el nuevo producto 7 se guarda con priceCents 2990. El eco conserva el número grande y la fecha tal como se enviaron, porque este servidor interpreta enteros de cualquier tamaño:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.6.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 91
Cache-Control: no-store

{"json":{"id":12345678901234567890,"ratio":0.1},"length":39,"mediaType":"application/json"}
```

La fecha vuelve como un string normal, `{"json":{"shippedAt":"2026-12-18T12:00:00Z"},"length":36,"mediaType":"application/json"}`. El quantity nulo devuelve 422 con `{"detail":"Field quantity must be an integer from 0 to 100000000.","status":422,"title":"Unprocessable Content","type":"about:blank"}`, y el patch vacío devuelve 200 con el producto 1 sin cambios.

## Errores comunes

Guardar dinero en coma flotante. Enviar identificadores largos como números a clientes que usan float. Enviar fechas sin desfase o en un formato local. Tratar null y un miembro ausente como lo mismo en un patch.

## Seguridad

Los ejemplos de creación y de patch solo cambian datos en memoria, que se restauran al reiniciar la Practice API; los que fallan no cambian nada.

## Actividad guiada

En la consola de un navegador o en cualquier runtime de JavaScript de confianza, interpreta el número grande del eco y compáralo con el texto original. Luego escribe un precio de producto de 19.99 en la forma que acepta esta API.

## Resumen

Mantén los enteros como enteros, los identificadores grandes como strings y las fechas como strings RFC 3339, y recuerda que null y ausente significan cosas distintas.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Sintaxis y tipos de JSON](../json-syntax/README.es.md) · [Siguiente: Codificación de caracteres y UTF-8](../encoding-utf8/README.es.md)
