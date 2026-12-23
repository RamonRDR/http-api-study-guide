# Paginated Sync Client

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Sincronizar una colección paginada con solicitudes condicionales

## Prerrequisitos

[Paginación](../../modules/m04/pagination/README.es.md) y [ETags y solicitudes condicionales](../../modules/m06/conditional-requests/README.es.md).

Inicia una Practice API nueva (python practice-api/inventory_api.py) antes de la validación: los comandos suponen los datos originales y contadores sin usar, y se ejecutan en el orden mostrado. En Windows, escribe curl.exe; los comandos están escritos para bash, así que usa Git Bash o WSL con Windows PowerShell 5.1.

## Escenario

Una tablet del almacén guarda una copia offline de la lista de productos y del catálogo de categorías. Cada mañana debe descargar todos los productos página por página y actualizar el catálogo solo cuando cambió. Vas a diseñar esa sincronización y escribir un pequeño cliente Python con urllib que la realice.

## Instrucciones

Recorre las páginas por cursor a mano con los tres primeros comandos de validación: empieza con limit=2 y pide siempre la URL de next (o de la cabecera Link) hasta que next sea null. Nunca construyas un cursor por tu cuenta.

Obtén el catálogo, guarda su ETag y pídelo de nuevo con If-None-Match, como hacen los dos últimos comandos. Explica por qué la segunda respuesta no tiene cuerpo y qué conserva el cliente.

Escribe sync.py con urllib de la biblioteca estándar: recorre /products?limit=2, reúne todos los ids y luego revalida el catálogo con el ETag guardado. Debe imprimir exactamente las tres líneas de Resultados esperados, detenerse ante cualquier estado distinto de 200 o 304 y usar timeout en cada solicitud.

## Resultados esperados

Tres páginas de dos productos cada una, luego el catálogo completo y un 304:

```text
Paso   Estado   Media type
1      200      application/json
2      200      application/json
3      200      application/json
4      200      application/json
5      304      -
```

La primera página termina con next igual a /products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19, la tercera con next null. El catálogo devuelve `{"catalog":"winter-2026","categories":["cables","storage","tools"]}` con ETag: "catalog-v1". Tu script debe imprimir:

```text
pages: 3
products: 1, 2, 3, 4, 5, 6
catalog: not modified (304)
```

## Validación

Ejecuta estos comandos y compara cada estado y media type con la tabla de Resultados esperados. Cualquier diferencia indica que tus notas o tu entorno necesitan una segunda revisión; reinicia el servidor y ejecútalos de nuevo desde el principio.

```bash
curl -i 'http://127.0.0.1:8080/products?limit=2'
curl -i 'http://127.0.0.1:8080/products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19'
curl -i 'http://127.0.0.1:8080/products?limit=2&cursor=eyJmIjoiIiwiayI6WzQsNF19'
curl -i http://127.0.0.1:8080/lab/cache/catalog
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

Cuando termines, compara tu trabajo con la [solución de referencia](solution/README.es.md).

## Rúbrica

Puntúa cada criterio como 0 (ausente), 1 (parcial) o 2 (completo); 8 o más de 10 aprueba.

- Las páginas se siguen por next o Link hasta que next es null, nunca calculando offsets o cursores.
- Cada id de producto aparece exactamente una vez y el número de páginas es correcto.
- El catálogo se revalida con If-None-Match y un 304 conserva la copia guardada.
- Los estados inesperados detienen la ejecución con un mensaje claro, y cada solicitud tiene timeout.
- El script usa solo la biblioteca estándar y el servidor local.

## Seguridad

Trabaja solo con la Practice API local en 127.0.0.1 y sus datos ficticios. No apuntes estos comandos a servicios reales y no pegues credenciales reales en tus notas.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Inventory API Contract (OpenAPI)](../inventory-api-contract/README.es.md) · [Siguiente: Secure Access Workflow](../secure-access-workflow/README.es.md)
