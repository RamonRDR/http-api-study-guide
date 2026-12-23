# Inventory API Explorer: solución de referencia

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Cómo usar esta página

Termina primero tu api-notes.md. Esta es una respuesta completa, no la única: compara los hechos y los motivos, no las palabras.

## Solicitudes

Inicia el servidor primero: python practice-api/inventory_api.py. Todos los datos son ficticios y vuelven al estado original en cada arranque.

```bash
curl -i http://127.0.0.1:8080/health
curl -i http://127.0.0.1:8080/products
curl -i http://127.0.0.1:8080/products/3
curl 'http://127.0.0.1:8080/products?category=storage'
curl -G --data-urlencode 'q=box large' http://127.0.0.1:8080/products
curl -i 'http://127.0.0.1:8080/products?sort=-priceCents&limit=2'
curl -i http://127.0.0.1:8080/products/99
```

| Paso | Estado | Media type | Significado |
| --- | --- | --- | --- |
| 1 | 200 | application/json | El servidor está en marcha y su versión es 0.8.0. |
| 2 | 200 | application/json | La lista completa: seis productos, en orden de id. |
| 3 | 200 | application/json | Un producto, leído por su id. |
| 4 | 200 | application/json | Solo la categoría storage: productos 3 y 4. |
| 5 | 200 | application/json | Nombres que contienen el texto box large: producto 4. |
| 6 | 200 | application/json | Los dos productos más caros, 6 y 5, y un enlace a la página siguiente. |
| 7 | 404 | application/problem+json | Ningún producto tiene el id 99. |

Los pasos 4 y 5 se ejecutan sin -i, así que curl muestra solo el cuerpo. Añade -i para ver el estado y el media type.

## Recurso: health

/health no recibe parámetros de query. Responde `{"apiVersion":"0.8.0","status":"ok"}`. Úsalo para comprobar que el servidor está en marcha antes de buscar otra causa.

## Recurso: products

| Parámetro | Efecto | Ejemplo |
| --- | --- | --- |
| category | Conserva una categoría: cables, storage o tools. | /products?category=storage |
| q | Busca texto en el nombre, sin distinguir mayúsculas de minúsculas. | /products?q=box%20large |
| sort | Ordena por un campo; el signo menos delante indica orden descendente. | /products?sort=-priceCents |
| limit | Define el tamaño de la página, de 1 a 100, y activa la paginación. | /products?limit=2 |

Un espacio no puede aparecer en una URL. Con -G y --data-urlencode, curl pone q en la query string y codifica el espacio como + o como %20, según la versión. El servidor lee ambos como un espacio. Mira la línea que empieza con GET en curl -v para saber cuál envió tu curl.

## Errores

El producto que no existe responde con problem details: `{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}`.

- status: el código HTTP otra vez. El cliente lee este campo primero y decide qué hacer.
- type: el tipo de problema. Aquí, about:blank significa que el estado ya lo dice todo.
- title: un nombre corto para el tipo de problema.
- detail: una explicación para personas. Muéstrala, pero nunca hagas que un programa dependa de su texto.

## Otras respuestas buenas

Otro orden de secciones sirve si una persona nueva en el equipo puede seguirlo de principio a fin. Las notas siguen necesitando los comandos exactos, los cuatro parámetros con un ejemplo que funciona, la codificación de q y los campos de problem details.

## Navegación

[Volver al proyecto](../README.es.md)
