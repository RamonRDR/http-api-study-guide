# PUT y PATCH

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Elegir entre reemplazo completo con PUT y actualización parcial con PATCH

## Prerrequisitos

[POST](../post/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales.

## Conceptos

PUT reemplaza la representación completa de un recurso por el cuerpo que envías. Todos los campos deben estar presentes; un campo omitido no se conserva, por eso esta API rechaza los cuerpos de PUT incompletos con 422. Enviar el mismo PUT dos veces deja el mismo estado, así que PUT es idempotente.

PATCH cambia solo los campos que envías. Con JSON Merge Patch (media type application/merge-patch+json), el cuerpo enumera los campos que cambian y sus nuevos valores. Esta API también acepta application/json en PATCH, rechaza los valores null y nunca crea un recurso con PUT ni con PATCH.

Elige PUT cuando el cliente tiene la representación completa, y PATCH para un cambio pequeño que no debe sobrescribir campos que otra persona pudo haber modificado.

## Ejemplos

Reemplaza el producto 4, cambia solo su precio y luego intenta un PUT con un campo (macOS y Linux; en Windows pon cada cuerpo en un archivo, como en la lección de POST):

```bash
curl -i -X PUT -H 'Content-Type: application/json' -d '{"sku":"STO-002","name":"Storage box large","category":"storage","priceCents":1590,"quantity":40}' http://127.0.0.1:8080/products/4
curl -i -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"priceCents":1490}' http://127.0.0.1:8080/products/4
curl -i -X PUT -H 'Content-Type: application/json' -d '{"quantity":40}' http://127.0.0.1:8080/products/4
```

## Resultados esperados

El PUT devuelve 200 con el producto reemplazado, ahora con 40 unidades: `{"category":"storage","id":4,"name":"Storage box large","priceCents":1590,"quantity":40,"sku":"STO-002"}`. El PATCH devuelve 200 y conserva todos los campos excepto el precio: `{"category":"storage","id":4,"name":"Storage box large","priceCents":1490,"quantity":40,"sku":"STO-002"}`. El PUT incompleto devuelve HTTP/1.1 422 Unprocessable Content con `{"detail":"Missing field: sku.","status":422,"title":"Unprocessable Content","type":"about:blank"}`.

## Errores comunes

Enviar un cuerpo parcial con PUT y esperar que los demás campos se conserven. Usar PATCH con Content-Type text/plain, que devuelve 415. Enviar null en un merge patch para borrar un campo: esta API lo rechaza con 422. Suponer que todo PATCH es idempotente: un patch que dice suma 5 no lo sería, mientras que un merge patch que fija un valor sí lo es.

## Seguridad

PUT y PATCH sobrescriben datos. En la Practice API el cambio dura hasta el siguiente reinicio; en sistemas reales, lee primero el recurso y envía solo lo que quieres cambiar.

## Actividad guiada

Reinicia el servidor. Usa PATCH para fijar la cantidad del producto 1 en 100 y confírmalo con GET. Luego usa PUT para restaurar todos los campos del producto 1 a sus valores originales de las lecciones del M00.

## Resumen

PUT reemplaza el recurso completo y es idempotente; PATCH cambia solo los campos enviados.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: POST](../post/README.es.md) · [Siguiente: DELETE y OPTIONS](../delete-and-options/README.es.md)
