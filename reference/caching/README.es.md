# Directivas de caché

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar las entradas de la categoría Directivas de caché por intención, sintaxis, efecto y diferencias entre clientes

## Cómo leer esta página

Cada entrada indica su intención, su sintaxis, su efecto y las diferencias entre clientes (curl, PowerShell, urllib de Python y navegadores). Los ejemplos se ejecutan en la Inventory Practice API local en 127.0.0.1, con sus datos ficticios; inicia un servidor nuevo antes de probarlos y escribe curl.exe en Windows.

## Entradas

### max-age

Intención: Indicar cuántos segundos una respuesta guardada sigue fresca.

Sintaxis: `Cache-Control: public, max-age=300`

Efecto: Mientras está fresca, una caché puede responder sin preguntar al servidor. Después la copia caduca y debe revalidarse.

Diferencias entre clientes: Los navegadores y las CDN la aplican; curl, PowerShell y urllib no tienen caché, así que siempre van al servidor.

Ejemplo en la Practice API, estado 200:

```bash
curl -i http://127.0.0.1:8080/lab/cache/catalog
```

### public and private

Intención: Elegir quién puede guardar una respuesta: cualquier caché, o solo el navegador del propio usuario.

Sintaxis: `Cache-Control: private, no-cache`

Efecto: private mantiene los datos personales fuera de cachés compartidas como proxies y CDN. public permite la caché compartida incluso cuando la solicitud fue autenticada.

Diferencias entre clientes: Solo las cachés actúan sobre ella; los clientes de línea de comandos la muestran pero no guardan nada.

Ejemplo en la Practice API, estado 200:

```bash
curl -i http://127.0.0.1:8080/lab/cache/profile
```

### no-cache

Intención: Permitir guardar, pero exigir revalidación antes de cada reutilización.

Sintaxis: `Cache-Control: no-cache`

Efecto: Pese al nombre, no prohíbe la caché. Junto con un ETag, reutilizar cuesta un viaje con 304 en lugar de un cuerpo completo.

Diferencias entre clientes: Los navegadores revalidan en cada uso; curl -H 'Cache-Control: no-cache' solo pide a los intermediarios que hagan lo mismo.

Ejemplo en la Practice API, estado 200:

```bash
curl -i http://127.0.0.1:8080/lab/settings
```

### no-store

Intención: Prohibir que cualquier caché guarde la respuesta.

Sintaxis: `Cache-Control: no-store`

Efecto: La opción correcta para datos sensibles o que cambian siempre. Toda respuesta de producto de la Practice API lo envía.

Diferencias entre clientes: Los navegadores no guardan copia, en la mayoría de los casos ni para el botón atrás; los clientes de línea de comandos no se ven afectados.

Ejemplo en la Practice API, estado 200:

```bash
curl -i http://127.0.0.1:8080/products/1
```

### Revalidation with ETag

Intención: Comprobar si una copia guardada sigue vigente por su ETag.

Sintaxis: `If-None-Match: "catalog-v1"`

Efecto: Una respuesta 304 no tiene cuerpo y actualiza las cabeceras guardadas; un 200 envía la nueva versión y un nuevo ETag.

Diferencias entre clientes: Los navegadores lo hacen automáticamente; los scripts guardan el ETag, lo envían y reutilizan su copia con 304.

Ejemplo en la Practice API, estado 304:

```bash
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

### Revalidation with dates

Intención: Comprobar si una copia guardada cambió desde su fecha Last-Modified.

Sintaxis: `If-Modified-Since: Tue, 01 Dec 2026 09:00:00 GMT`

Efecto: Funciona con precisión de un segundo y solo para GET y HEAD. Cuando también se envía un ETag, el servidor usa el ETag.

Diferencias entre clientes: Envía la fecha exacta que dio el servidor, en formato IMF-fixdate; curl -z puede construirla a partir de la fecha de un archivo local.

Ejemplo en la Practice API, estado 304:

```bash
curl -i -H 'If-Modified-Since: Tue, 01 Dec 2026 09:00:00 GMT' http://127.0.0.1:8080/lab/cache/catalog
```

### s-maxage

Intención: Dar a las cachés compartidas un tiempo de frescura distinto al de los navegadores.

Sintaxis: `Cache-Control: public, max-age=60, s-maxage=600`

Efecto: Los proxies y las CDN usan s-maxage e ignoran max-age; los navegadores ignoran s-maxage. La Practice API no la envía.

Diferencias entre clientes: Solo importa detrás de una caché compartida; ningún cliente de línea de comandos la aplica.

### Invalidation

Intención: Saber cuándo una caché descarta una copia guardada.

Sintaxis: `PUT, PATCH, POST or DELETE on a cached URL`

Efecto: Una solicitud insegura exitosa que pasa por una caché invalida la respuesta guardada de esa URL, pero no la de otras URL que muestran los mismos datos.

Diferencias entre clientes: Los navegadores lo hacen en su propia caché; las cachés compartidas pueden necesitar una purga explícita.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Esquemas de autenticación](../authentication/README.es.md) · [Siguiente: Cabeceras CORS](../cors/README.es.md)
