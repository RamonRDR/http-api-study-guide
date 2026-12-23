# Inventory API Contract (OpenAPI)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escribir y comprobar un contrato OpenAPI para los recursos del inventario

## Prerrequisitos

[Escribir un contrato OpenAPI](../../modules/m07/openapi-writing/README.es.md).

Inicia una Practice API nueva (python practice-api/inventory_api.py) antes de la validación: los comandos suponen los datos originales y contadores sin usar, y se ejecutan en el orden mostrado. En Windows, escribe curl.exe; los comandos están escritos para bash, así que usa Git Bash o WSL con Windows PowerShell 5.1.

## Escenario

El equipo de inventario quiere un único contrato OpenAPI que cubra los recursos de producto y la configuración de inventario bajo, para que los clientes y el comprobador de contratos compartan una sola fuente de verdad. Vas a ampliar el documento publicado con el recurso de configuración y demostrar que toda respuesta documentada coincide con el servidor en ejecución.

## Instrucciones

Descarga el documento publicado con el primer comando de validación y guarda una copia como inventory-contract.json. Mantén info, servers, paths y components como están.

Añade la ruta /lab/settings con GET (200 con cabecera ETag y cuerpo Settings, 304 sin cuerpo) y PUT (If-Match obligatorio, 200, 412, 422 y 428). Añade un esquema Settings con un entero obligatorio, lowStockThreshold, de 0 a 1000, y reutiliza el esquema Problem existente en las respuestas de error.

Usa el segundo y el tercer comandos de validación para confirmar las formas que documentaste y luego ejecuta el comprobador de contratos con tu archivo. Corrige el contrato, nunca el servidor, hasta que pase toda solicitud.

## Resultados esperados

El recurso de configuración responde `{"lowStockThreshold":5}` con ETag: "settings-v1", y un PUT sin If-Match responde `{"detail":"Send If-Match with the ETag from your last GET.","status":428,"title":"Precondition Required","type":"about:blank"}`:

```text
Paso   Estado   Media type
1      200      application/json
2      200      application/json
3      428      application/problem+json
```

Con un contrato completo, el comprobador informa nueve solicitudes aprobadas y nada omitido:

```text
PASS GET /health -> 200 application/json
PASS GET /products -> 200 application/json
PASS GET /products?limit=2 -> 200 application/json
PASS GET /products/1 -> 200 application/json
PASS GET /products/99 -> 404 application/problem+json
PASS GET /products?sort=price -> 400 application/problem+json
PASS POST /products -> 422 application/problem+json
PASS GET /lab/settings -> 200 application/json
PASS PUT /lab/settings -> 428 application/problem+json
Checked 9 requests: 9 passed, 0 failed, 0 skipped.
```

## Validación

Ejecuta estos comandos y compara cada estado y media type con la tabla de Resultados esperados. Cualquier diferencia indica que tus notas o tu entorno necesitan una segunda revisión; reinicia el servidor y ejecútalos de nuevo desde el principio.

```bash
curl -s -o openapi.json http://127.0.0.1:8080/openapi.json
curl -i http://127.0.0.1:8080/lab/settings
curl -i -X PUT -H 'Content-Type: application/json' -d '{"lowStockThreshold":8}' http://127.0.0.1:8080/lab/settings
```

Después comprueba tu contrato desde la raíz del repositorio (en Windows, escribe py si no se encuentra python):

```bash
python practice-api/contract_check.py --contract inventory-contract.json
```

Una línea SKIP indica una ruta que falta en tu archivo; una línea FAIL señala el estado, el media type o el campo que no coincide.

Cuando termines, compara tu trabajo con la [solución de referencia](solution/README.es.md).

## Rúbrica

Puntúa cada criterio como 0 (ausente), 1 (parcial) o 2 (completo); 8 o más de 10 aprueba.

- El archivo es JSON válido y mantiene sin cambios las rutas de producto publicadas.
- /lab/settings documenta todo estado que el recurso puede devolver en GET y PUT.
- El esquema Settings tiene el tipo, los límites y el campo obligatorio correctos, y los errores reutilizan Problem.
- El comprobador informa nueve aprobadas, cero fallos y cero omitidas.
- Cada cambio se explica en una nota breve, incluido por qué no se cambió el servidor.

## Seguridad

Trabaja solo con la Practice API local en 127.0.0.1 y sus datos ficticios. No apuntes estos comandos a servicios reales y no pegues credenciales reales en tus notas.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Status & Error Triage](../status-error-triage/README.es.md) · [Siguiente: Paginated Sync Client](../paginated-sync-client/README.es.md)
