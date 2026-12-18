# Pruebas de contrato y mocks

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comprobar respuestas contra un contrato y explicar contratos guiados por el consumidor y mocks

## Prerrequisitos

[Escribir un contrato OpenAPI](../openapi-writing/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales y contadores sin usar. Pon entre comillas las URLs con ? o &, para que el shell las pase sin cambios.

## Conceptos

Una prueba de contrato envía solicitudes reales y comprueba que cada respuesta está documentada: su estado, su media type y su cuerpo frente al esquema. Encuentra la deriva, la divergencia lenta entre lo que promete un documento y lo que hace el código, antes que los clientes.

```text
Approach                    Who writes the expectations   Catches
provider contract test      the API team (OpenAPI)        the API breaking its published contract
consumer-driven contract    each client team              changes that break a specific client
mock / stub from contract   generated from the contract   lets clients work before the API exists
end-to-end test             anyone                        integration problems, slowly and late
```

Los contratos guiados por el consumidor le dan la vuelta: cada cliente registra las solicitudes que hace y los campos que necesita, y el proveedor ejecuta esas expectativas en su propia pipeline, así sabe qué cambio rompería a qué cliente. Los mocks generados a partir de un contrato permiten que un front-end o un socio empiece a trabajar con respuestas falsas pero con la forma del contrato, siempre que pruebas como esta mantengan honesto el contrato.

## Ejemplos

El repositorio incluye un pequeño comprobador de contratos escrito con la biblioteca estándar de Python. Envía nueve solicitudes fijas que nunca cambian datos, así que se puede ejecutar en cualquier momento, y compara cada respuesta con practice-api/openapi.json. Ejecuta los comandos de Python desde la raíz del repositorio; en Windows, escribe py si no se encuentra python.

```bash
python practice-api/contract_check.py
```

Ahora simula una deriva: copia practice-api/openapi.json a drifted.json, cambia el tipo de priceCents en el esquema Product de integer a string y comprueba de nuevo. El comando curl muestra lo que el servidor envía de verdad.

```bash
python practice-api/contract_check.py --contract drifted.json
curl -s http://127.0.0.1:8080/products/1
```

## Resultados esperados

Con el contrato real, todo lo documentado pasa y el recurso de configuración, que el documento no describe, se omite:

```text
PASS GET /health -> 200 application/json
PASS GET /products -> 200 application/json
PASS GET /products?limit=2 -> 200 application/json
PASS GET /products/1 -> 200 application/json
PASS GET /products/99 -> 404 application/problem+json
PASS GET /products?sort=price -> 400 application/problem+json
PASS POST /products -> 422 application/problem+json
SKIP GET /lab/settings: not in the contract
SKIP PUT /lab/settings: not in the contract
Checked 9 requests: 7 passed, 0 failed, 2 skipped.
```

Con la copia con deriva, toda respuesta que contiene un producto falla, con la ubicación del problema, y el comprobador termina con el código 1:

```text
PASS GET /health -> 200 application/json
FAIL GET /products -> 200: $: matches none of 2 oneOf schemas; closest: $.items[0].priceCents: expected string
FAIL GET /products?limit=2 -> 200: $: matches none of 2 oneOf schemas; closest: $.items[0].priceCents: expected string
FAIL GET /products/1 -> 200: $.priceCents: expected string
PASS GET /products/99 -> 404 application/problem+json
PASS GET /products?sort=price -> 400 application/problem+json
PASS POST /products -> 422 application/problem+json
SKIP GET /lab/settings: not in the contract
SKIP PUT /lab/settings: not in the contract
Checked 9 requests: 4 passed, 3 failed, 2 skipped.
```

curl confirma que el servidor envía priceCents como número: `{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"}`. Aquí derivó el contrato; en proyectos reales suele ser el código, y la corrección es una decisión consciente sobre cuál de los dos tiene razón.

## Errores comunes

Probar solo los estados y nunca los cuerpos. Ejecutar las pruebas de contrato a mano en lugar de en la CI. Dejar que los mocks se alejen del contrato, de modo que los clientes se construyen sobre un comportamiento que la API nunca tuvo. Enviar desde una prueba de contrato solicitudes que cambian datos compartidos.

## Seguridad

Ejecuta las pruebas de contrato en entornos locales o de prueba dedicados con datos ficticios, nunca en producción con cuentas reales. Este comprobador rechaza cualquier servidor que no sea 127.0.0.1 o localhost.

## Actividad guiada

Haz dos copias más con deriva: una que quite el 404 de getProduct y otra que marque un nuevo campo color como obligatorio en Product. Predice la salida del comprobador para cada una, ejecútalo y compara. Luego describe qué expectativa guiada por el consumidor habría detectado antes el cambio de color.

## Resumen

Las pruebas de contrato comparan respuestas reales con el estado, el media type y el esquema documentados; ejecútalas automáticamente, trata los fallos como derivas que resolver y usa expectativas de los consumidores y mocks para mantener alineados clientes y proveedores.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Escribir un contrato OpenAPI](../openapi-writing/README.es.md) · [Siguiente: GraphQL, gRPC y WebSockets comparados](../other-api-styles/README.es.md)
