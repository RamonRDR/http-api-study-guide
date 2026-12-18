# Query strings y parámetros

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Construir query strings con percent-encoding correcto de los valores de los parámetros

## Prerrequisitos

[Métodos seguros, idempotentes y cacheables](../safe-idempotent-cacheable/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales.

## Conceptos

Una query string va después de la ruta, tras un signo de interrogación, y contiene pares nombre=valor separados por el signo et. Los servidores la usan para filtrar, buscar o paginar colecciones. En la Practice API, category filtra por el id de la categoría y q busca en los nombres de los productos sin distinguir mayúsculas.

Los valores deben codificarse con porcentaje: un espacio se convierte en %20, un signo et en %26 y un signo más en %2B. Con curl, -G junto con --data-urlencode construye y codifica la query por ti.

Pon entre comillas las URLs con query en el shell: un signo et sin comillas inicia un proceso en segundo plano en Bash y es un error de sintaxis en PowerShell.

## Ejemplos

Filtra, busca con un valor codificado, deja que curl lo codifique y repite un parámetro (macOS y Linux):

```bash
curl 'http://127.0.0.1:8080/products?category=storage'
curl 'http://127.0.0.1:8080/products?q=box%20large'
curl -G --data-urlencode 'q=box large' http://127.0.0.1:8080/products
curl -i 'http://127.0.0.1:8080/products?category=tools&category=cables'
```

En Windows, escribe curl.exe y usa comillas dobles, por ejemplo:

```powershell
curl.exe "http://127.0.0.1:8080/products?category=storage"
curl.exe -G --data-urlencode "q=box large" http://127.0.0.1:8080/products
```

## Resultados esperados

El filtro por categoría devuelve los dos productos de storage: `{"count":2,"items":[{"category":"storage","id":3,"name":"Storage box small","priceCents":890,"quantity":300,"sku":"STO-001"},{"category":"storage","id":4,"name":"Storage box large","priceCents":1590,"quantity":0,"sku":"STO-002"}]}`. La búsqueda codificada y la construida por curl envían q=box%20large y devuelven `{"count":1,"items":[{"category":"storage","id":4,"name":"Storage box large","priceCents":1590,"quantity":0,"sku":"STO-002"}]}`. El parámetro repetido devuelve HTTP/1.1 400 Bad Request con `{"detail":"Parameter category must appear at most once.","status":400,"title":"Bad Request","type":"about:blank"}`.

## Errores comunes

Dejar la URL sin comillas y que el shell la corte en el signo et. Escribir un espacio sin codificar en una URL. Codificar dos veces, como %2520 para un espacio. Suponer que toda API trata igual los parámetros repetidos: algunas toman el primero, otras el último, otras una lista, y esta los rechaza.

## Seguridad

Nunca pongas secretos en las query strings: las URLs terminan en registros, en el historial del navegador y en proxies. Usa cabeceras para las credenciales, como muestra el módulo de seguridad.

## Actividad guiada

Busca productos cuyo nombre contiene cable y filtra el resultado a la categoría tools en una sola solicitud. Luego busca USB-C con --data-urlencode y comprueba la URL codificada con curl -v.

## Resumen

Las query strings pasan parámetros nombre=valor después de la ruta; codifica los valores, pon la URL entre comillas en el shell y deja que curl -G --data-urlencode haga la codificación.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Métodos seguros, idempotentes y cacheables](../safe-idempotent-cacheable/README.es.md)
