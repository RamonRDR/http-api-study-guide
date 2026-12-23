# API Review & Versioning Plan

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Revisar el diseño de una API y escribir un plan de versionado y deprecación

## Prerrequisitos

[Versionado y evolución](../../modules/m04/versioning/README.es.md) y [Pruebas de contrato y mocks](../../modules/m07/contract-testing/README.es.md).

Inicia una Practice API nueva (python practice-api/inventory_api.py) antes de la validación: los comandos suponen los datos originales y contadores sin usar, y se ejecutan en el orden mostrado. En Windows, escribe curl.exe; los comandos están escritos para bash, así que usa Git Bash o WSL con Windows PowerShell 5.1.

## Escenario

La gestión de producto quiere renombrar priceCents a price con moneda y añadir un campo warehouse a los productos. Antes de que nadie cambie código, vas a revisar la API actual como revisor sénior y escribir el plan de versionado y deprecación que permite que los clientes actuales sigan funcionando.

## Instrucciones

Descarga el contrato y léelo junto con las respuestas reales de los otros comandos de validación. Enumera lo que la API hace bien y al menos cinco hallazgos concretos de revisión, cada uno con severidad y un cambio sugerido: nombres, errores, paginación, caché y documentación son válidos.

Clasifica cada cambio pedido como compatible (añadir un campo opcional) o incompatible (renombrar o cambiar el tipo de un campo). Para el cambio incompatible, escribe un plan: la nueva versión y cómo la eligen los clientes, el período en que se sirven ambas formas, cómo se avisa a los clientes (cabeceras Deprecation y Sunset, changelog, contrato) y cómo las pruebas de contrato protegen la versión antigua hasta su retirada.

Escribe el plan como review.md con una tabla de cronograma y una lista de comprobación para la entrega.

## Resultados esperados

Cuatro respuestas que puedes citar en la revisión:

```text
Paso   Estado   Media type
1      200      application/json
2      200      application/json
3      200      application/json
4      404      application/problem+json
```

El health check informa `{"apiVersion":"0.8.0","status":"ok"}`, la versión que los clientes pueden registrar. El producto 1 es `{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"}`, la forma que rompería renombrar priceCents. Los errores usan problem details, como en `{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}`.

## Validación

Ejecuta estos comandos y compara cada estado y media type con la tabla de Resultados esperados. Cualquier diferencia indica que tus notas o tu entorno necesitan una segunda revisión; reinicia el servidor y ejecútalos de nuevo desde el principio.

```bash
curl -s -o openapi.json http://127.0.0.1:8080/openapi.json
curl -i http://127.0.0.1:8080/health
curl -i http://127.0.0.1:8080/products/1
curl -i http://127.0.0.1:8080/products/999
```

Cuando termines, compara tu trabajo con la [solución de referencia](solution/README.es.md).

## Rúbrica

Puntúa cada criterio como 0 (ausente), 1 (parcial) o 2 (completo); 8 o más de 10 aprueba.

- Al menos cinco hallazgos, cada uno con evidencia del contrato o de una respuesta, severidad y cambio sugerido.
- Los cambios compatibles e incompatibles se distinguen correctamente.
- El plan de versionado indica cómo eligen los clientes una versión y cuánto tiempo conviven ambas.
- La deprecación se comunica con cabeceras, changelog y contrato, con fechas.
- Las pruebas de contrato forman parte del plan para ambas versiones hasta la retirada.

## Seguridad

Trabaja solo con la Practice API local en 127.0.0.1 y sus datos ficticios. No apuntes estos comandos a servicios reales y no pegues credenciales reales en tus notas.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Resilient Integration](../resilient-integration/README.es.md)
