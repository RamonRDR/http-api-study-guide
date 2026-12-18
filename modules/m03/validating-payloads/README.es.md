# Validar payloads de solicitud

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Predecir e interpretar errores de validación para cuerpos de solicitud inválidos

## Prerrequisitos

[Describir datos con JSON Schema](../json-schema/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales. El recurso /lab/echo existe solo para practicar: informa cómo interpretó el servidor el cuerpo enviado y no cambia nada.

## Conceptos

Los servidores comprueban el cuerpo de una solicitud por capas y se detienen en el primer fallo, así que el estado indica qué capa corregir. Esta API comprueba, en orden:

```text
1  Content-Type is application/json       otherwise 415
2  the body is valid UTF-8 JSON           otherwise 400
3  the document passes every field rule   otherwise 422, first problem only
4  the sku is not already used            otherwise 409
5  the product is stored                  201 with Location
```

Un 400 significa que el cuerpo ni siquiera se pudo leer como JSON; un 422, que se leyó pero incumple una regla; un 409, que es válido pero choca con los datos guardados. Esta API informa solo del primer problema, así que corrige y vuelve a enviar hasta que la solicitud pase.

## Ejemplos

Recorre todas las capas con el recurso de productos, terminando con una solicitud válida. En Windows, escribe curl.exe y envía los cuerpos JSON desde un archivo guardado en UTF-8, como en la lección de POST; Windows PowerShell 5.1 puede quitar las comillas internas de los argumentos -d.

```bash
curl -i -d 'sku=TOL-003' http://127.0.0.1:8080/products
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003",}' http://127.0.0.1:8080/products
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":"2990","quantity":25}' http://127.0.0.1:8080/products
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"food","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl -i -H 'Content-Type: application/json' -d '{"sku":"CBL-001","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

## Resultados esperados

El formulario devuelve 415, la coma final 400, el precio escrito como string 422 con `{"detail":"Field priceCents must be an integer from 0 to 100000000.","status":422,"title":"Unprocessable Content","type":"about:blank"}`, la categoría desconocida 422 con `{"detail":"Field category must be one of cables, storage, tools.","status":422,"title":"Unprocessable Content","type":"about:blank"}`, y el sku existente CBL-001 409 con `{"detail":"A product with this sku already exists.","status":409,"title":"Conflict","type":"about:blank"}`. La última solicitud pasa todas las capas:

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

## Errores comunes

Corregir el problema informado y suponer que el cuerpo ya es válido. Enviar números como strings porque los generó un formulario o una hoja de cálculo. Repetir un 409 sin cambios. Leer el texto de detail en el código en lugar del estado.

## Seguridad

La solicitud válida añade un producto solo a los datos en memoria; reinicia la Practice API para recuperar los seis productos originales.

## Actividad guiada

Construye un documento con tres problemas a la vez y predice, antes de cada solicitud, qué error informará la API. Corrígelos uno a uno hasta obtener 201.

## Resumen

Los cuerpos se comprueban por capas: media type, sintaxis JSON, reglas de campo y conflictos; lee el estado para saber qué capa falló.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Describir datos con JSON Schema](../json-schema/README.es.md)
