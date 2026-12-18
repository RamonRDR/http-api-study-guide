# Filtros, ordenación y búsqueda

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Diseñar y usar parámetros de filtro, ordenación y búsqueda

## Prerrequisitos

[Paginación](../pagination/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales. Pon entre comillas las URLs con ? o &, para que el shell las pase sin cambios.

## Conceptos

Los filtros, la ordenación y la búsqueda son parámetros de query sobre la colección. Esta API filtra por categoría exacta, busca en los nombres con q (fragmento sin distinguir mayúsculas), acota los precios con minPriceCents y maxPriceCents y ordena con sort=campo o sort=-campo para orden descendente; los empates se resuelven por id, así que el orden es siempre el mismo.

Nombra los parámetros como los campos que filtran, rechaza los valores inválidos con 400 en lugar de ignorarlos, permite cada parámetro una sola vez y mantén la paginación sobre resultados filtrados y ordenados: el cursor recuerda la query a la que pertenece.

## Ejemplos

Filtra, acota, ordena con paginación, combina y envía una ordenación inválida. En Windows, escribe curl.exe, usa comillas dobles en las URLs y envía los cuerpos JSON desde un archivo, como en la lección de POST.

```bash
curl -i 'http://127.0.0.1:8080/products?category=tools'
curl -i 'http://127.0.0.1:8080/products?minPriceCents=1000&maxPriceCents=3000'
curl -i 'http://127.0.0.1:8080/products?sort=-priceCents&limit=2'
curl -i 'http://127.0.0.1:8080/products?category=cables&sort=name'
curl -i 'http://127.0.0.1:8080/products?sort=price'
```

## Resultados esperados

El filtro tools devuelve los productos 5 y 6, el rango de precios los productos 1, 2 y 4, el orden descendente los productos 6 y 5 con un cursor next, y la solicitud combinada los cables ordenados por nombre: el producto 2 (HDMI) antes que el producto 1 (USB-C). La ordenación inválida devuelve 400 con `{"detail":"Parameter sort must be one of id, sku, name, priceCents, quantity, optionally prefixed with - for descending order.","status":400,"title":"Bad Request","type":"about:blank"}`.

## Errores comunes

Ignorar sin aviso campos de ordenación desconocidos. Ordenar sin criterio de desempate, de modo que las páginas repiten elementos. Reutilizar un cursor con otros filtros. Construir SQL con los valores de los parámetros en lugar de usar una lista fija de campos.

## Seguridad

Asigna los parámetros de ordenación y filtro a una lista fija de campos permitidos en el servidor; pasarlos directamente a una consulta de base de datos invita a la inyección.

## Actividad guiada

Encuentra todos los productos por debajo de 30 euros (maxPriceCents=2999), ordenados por precio descendente, dos por página, y sigue todas las páginas. Luego reutiliza el primer cursor con category=tools y explica el 400.

## Resumen

Los parámetros de query filtran, buscan y ordenan colecciones; valídalos, resuelve los empates y mantén los cursores ligados a su query.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Paginación](../pagination/README.es.md) · [Siguiente: Diseñar errores consistentes](../error-design/README.es.md)
