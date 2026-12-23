# Inventory API Explorer

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explorar y documentar la Inventory Practice API con solicitudes curl y respuestas registradas

## Prerrequisitos

[Query strings y parámetros](../../modules/m01/query-strings/README.es.md) y [Sintaxis y tipos de JSON](../../modules/m03/json-syntax/README.es.md).

Inicia una Practice API nueva (python practice-api/inventory_api.py) antes de la validación: los comandos suponen los datos originales y contadores sin usar, y se ejecutan en el orden mostrado. En Windows, escribe curl.exe; los comandos están escritos para bash, así que usa Git Bash o WSL con Windows PowerShell 5.1.

## Escenario

Una nueva compañera se une al equipo de inventario la semana que viene y nunca ha usado la API. Vas a explorar la Practice API local con curl y escribir notas de la API que pueda seguir sin preguntarte: qué hace cada solicitud, qué devuelve y qué puede fallar.

## Instrucciones

Crea un archivo api-notes.md fuera del repositorio. Para cada solicitud de la lista de validación, registra el comando exacto, el código de estado, el media type y una frase sobre el significado de la respuesta.

Añade una sección corta por recurso (/health y /products) con sus parámetros de query (category, q, sort, limit), un ejemplo de cada uno, y explica cómo se codifica q=box large en la URL.

Termina con una sección sobre errores: muestra el cuerpo de problem details del producto inexistente y explica qué campo debe leer primero un cliente.

## Resultados esperados

Tus notas deben contener siete solicitudes con estos resultados; la lista de productos tiene seis productos y la página ordenada empieza por el más caro:

```text
Paso   Estado   Media type
1      200      application/json
2      200      application/json
3      200      application/json
4      200      application/json
5      200      application/json
6      200      application/json
7      404      application/problem+json
```

El health check devuelve `{"apiVersion":"0.8.0","status":"ok"}`, el producto 3 devuelve `{"category":"storage","id":3,"name":"Storage box small","priceCents":890,"quantity":300,"sku":"STO-001"}` y el producto inexistente devuelve `{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}`.

## Validación

Ejecuta estos comandos y compara cada estado y media type con la tabla de Resultados esperados. Cualquier diferencia indica que tus notas o tu entorno necesitan una segunda revisión; reinicia el servidor y ejecútalos de nuevo desde el principio.

```bash
curl -i http://127.0.0.1:8080/health
curl -i http://127.0.0.1:8080/products
curl -i http://127.0.0.1:8080/products/3
curl 'http://127.0.0.1:8080/products?category=storage'
curl -G --data-urlencode 'q=box large' http://127.0.0.1:8080/products
curl -i 'http://127.0.0.1:8080/products?sort=-priceCents&limit=2'
curl -i http://127.0.0.1:8080/products/99
```

Cuando termines, compara tu trabajo con la [solución de referencia](solution/README.es.md).

## Rúbrica

Puntúa cada criterio como 0 (ausente), 1 (parcial) o 2 (completo); 8 o más de 10 aprueba.

- Cada solicitud está registrada con su comando exacto, estado y media type.
- Cada parámetro de query se explica con un ejemplo que funciona, incluida la codificación de q en la URL.
- El cuerpo de problem details aparece y sus campos se explican.
- Las notas siguen un orden que una compañera puede seguir de principio a fin sin ayuda.
- Las notas contienen solo datos ficticios y URLs locales.

## Seguridad

Trabaja solo con la Practice API local en 127.0.0.1 y sus datos ficticios. No apuntes estos comandos a servicios reales y no pegues credenciales reales en tus notas.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Siguiente: HTTP Message Inspector](../http-message-inspector/README.es.md)
