# HTTP Message Inspector

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Anotar intercambios HTTP crudos y explicar cada línea

## Prerrequisitos

[Campos de cabecera](../../modules/m01/headers/README.es.md) y [Clases de status code](../../modules/m02/status-code-classes/README.es.md).

Inicia una Practice API nueva (python practice-api/inventory_api.py) antes de la validación: los comandos suponen los datos originales y contadores sin usar, y se ejecutan en el orden mostrado. En Windows, escribe curl.exe; los comandos están escritos para bash, así que usa Git Bash o WSL con Windows PowerShell 5.1.

## Escenario

Los tickets de soporte suelen incluir salidas de curl -i pegadas, y el equipo quiere una referencia que explique cada línea de un intercambio HTTP crudo. Vas a capturar cinco intercambios de formas distintas, con cuerpo, sin cuerpo, una redirección y una revalidación, y anotarlos línea por línea.

## Instrucciones

Ejecuta cada comando de validación y guarda su salida completa en exchanges.md, un bloque por intercambio. Debajo de cada bloque, explica cada línea: la línea de estado, cada cabecera y si sigue un cuerpo.

En la solicitud HEAD, explica por qué aparece Content-Length aunque no se envía cuerpo. En OPTIONS, explica qué le dice Allow al cliente. En el 301, explica qué hace el cliente con Location. En el 304, explica por qué no hay cuerpo y qué cabecera lo hizo posible.

Anota también las líneas de solicitud: ejecuta un intercambio con curl -v y explica las líneas que empiezan con el signo mayor que como la solicitud que envió curl.

## Resultados esperados

Cinco intercambios con estos códigos de estado; solo el primero lleva cuerpo, `{"category":"storage","id":3,"name":"Storage box small","priceCents":890,"quantity":300,"sku":"STO-001"}`:

```text
Paso   Estado   Media type
1      200      application/json
2      200      application/json
3      204      -
4      301      -
5      304      -
```

La respuesta del HEAD muestra Content-Length: 96, el tamaño que tendría el cuerpo del GET. OPTIONS responde con Allow: GET, HEAD, POST, OPTIONS, la redirección con Location: /products, y el 304 repite ETag: "catalog-v1" sin cuerpo.

## Validación

Ejecuta estos comandos y compara cada estado y media type con la tabla de Resultados esperados. Cualquier diferencia indica que tus notas o tu entorno necesitan una segunda revisión; reinicia el servidor y ejecútalos de nuevo desde el principio.

```bash
curl -i http://127.0.0.1:8080/products/3
curl -I http://127.0.0.1:8080/products/6
curl -i -X OPTIONS http://127.0.0.1:8080/products
curl -i http://127.0.0.1:8080/lab/status/301
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

Cuando termines, compara tu trabajo con la [solución de referencia](solution/README.es.md).

## Rúbrica

Puntúa cada criterio como 0 (ausente), 1 (parcial) o 2 (completo); 8 o más de 10 aprueba.

- Cada uno de los cinco intercambios está capturado completo.
- Cada línea de estado y cada cabecera se explican con tus palabras.
- La diferencia entre GET y HEAD se explica usando Content-Length.
- La redirección y el 304 se explican con las cabeceras que los producen.
- Una solicitud se anota a partir de la salida de curl -v.

## Seguridad

Trabaja solo con la Practice API local en 127.0.0.1 y sus datos ficticios. No apuntes estos comandos a servicios reales y no pegues credenciales reales en tus notas.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Inventory API Explorer](../inventory-api-explorer/README.es.md) · [Siguiente: Status & Error Triage](../status-error-triage/README.es.md)
