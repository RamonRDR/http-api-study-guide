# Status & Error Triage

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Clasificar un conjunto de solicitudes fallidas y proponer la corrección de cada una

## Prerrequisitos

[Diagnosticar solicitudes fallidas](../../modules/m02/diagnosing-failures/README.es.md).

Inicia una Practice API nueva (python practice-api/inventory_api.py) antes de la validación: los comandos suponen los datos originales y contadores sin usar, y se ejecutan en el orden mostrado. En Windows, escribe curl.exe; los comandos están escritos para bash, así que usa Git Bash o WSL con Windows PowerShell 5.1.

## Escenario

Un socio de integración envió una lista de siete solicitudes que fallaron contra la API de inventario, sin ningún otro contexto. Vas a reproducir cada fallo, clasificarlo, encontrar la causa y proponer la solicitud corregida, y luego demostrar que tres de las correcciones funcionan.

## Instrucciones

Ejecuta los siete primeros comandos de validación. Para cada uno, escribe una fila en triage.md con: el código de estado, su clase (error del cliente o del servidor), la causa en una frase tomada del problem details y las cabeceras, y quién debe actuar (el cliente, quien opera el servidor o nadie, solo reintentar más tarde).

Propón una solicitud corregida para cada error del cliente. Tres correcciones ya están en la lista de validación como los tres últimos comandos: ejecútalas y confirma que funcionan.

Explica qué cabecera usaste en el 401, el 405 y el 503, y qué debe hacer el cliente con ella.

## Resultados esperados

Siete fallos seguidos de tres correcciones exitosas:

```text
Paso   Estado   Media type
1      404      application/problem+json
2      400      application/problem+json
3      415      application/problem+json
4      422      application/problem+json
5      405      application/problem+json
6      401      application/problem+json
7      503      application/problem+json
8      200      application/json
9      200      application/json
10     200      application/json
```

La ruta equivocada devuelve `{"detail":"No resource matches this path.","status":404,"title":"Not Found","type":"about:blank"}`; el parámetro duplicado devuelve `{"detail":"Parameter category must appear at most once.","status":400,"title":"Bad Request","type":"about:blank"}`. El 405 lleva Allow: GET, HEAD, POST, OPTIONS, el 401 lleva WWW-Authenticate y el 503 simulado lleva Retry-After: 30. La solicitud corregida de whoami devuelve `{"scheme":"Bearer","scopes":["read"],"subject":"reader"}`.

## Validación

Ejecuta estos comandos y compara cada estado y media type con la tabla de Resultados esperados. Cualquier diferencia indica que tus notas o tu entorno necesitan una segunda revisión; reinicia el servidor y ejecútalos de nuevo desde el principio.

```bash
curl -i http://127.0.0.1:8080/product/1
curl -i 'http://127.0.0.1:8080/products?category=tools&category=cables'
curl -i -H 'Content-Type: text/plain' -d 'hello' http://127.0.0.1:8080/products
curl -i -X PUT -H 'Content-Type: application/json' -d '{"quantity":1}' http://127.0.0.1:8080/products/1
curl -i -X DELETE http://127.0.0.1:8080/products
curl -i http://127.0.0.1:8080/lab/whoami
curl -i http://127.0.0.1:8080/lab/status/503
curl -i http://127.0.0.1:8080/products/1
curl -i 'http://127.0.0.1:8080/products?category=tools'
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/whoami
```

Cuando termines, compara tu trabajo con la [solución de referencia](solution/README.es.md).

## Rúbrica

Puntúa cada criterio como 0 (ausente), 1 (parcial) o 2 (completo); 8 o más de 10 aprueba.

- Los siete fallos están reproducidos y clasificados correctamente.
- Cada causa se apoya en el problem details o en una cabecera, no en una suposición.
- Cada error del cliente tiene una solicitud corregida concreta.
- Las tres correcciones dadas se ejecutan y se confirman.
- El 503 se trata como reintentable, con la espera tomada de Retry-After.

## Seguridad

Trabaja solo con la Practice API local en 127.0.0.1 y sus datos ficticios. No apuntes estos comandos a servicios reales y no pegues credenciales reales en tus notas.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: HTTP Message Inspector](../http-message-inspector/README.es.md) · [Siguiente: Inventory API Contract (OpenAPI)](../inventory-api-contract/README.es.md)
