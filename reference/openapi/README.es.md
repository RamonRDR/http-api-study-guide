# Elementos de OpenAPI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar las entradas de la categoría Elementos de OpenAPI por intención, sintaxis, efecto y diferencias entre clientes

## Cómo leer esta página

Cada entrada indica su intención, su sintaxis, su efecto y las diferencias entre clientes (curl, PowerShell, urllib de Python y navegadores). Los ejemplos se ejecutan en la Inventory Practice API local en 127.0.0.1, con sus datos ficticios; inicia un servidor nuevo antes de probarlos y escribe curl.exe en Windows.

## Entradas

### openapi and info

Intención: Indicar la versión de OpenAPI y describir la API.

Sintaxis: `"openapi": "3.1.0", "info": {"title": "Inventory Practice API", "version": "0.8.0"}`

Efecto: openapi es la versión de la especificación y decide qué reglas aplican; info.version es la versión de este documento de la API.

Diferencias entre clientes: Herramientas como el contract check de la Practice API lo leen como JSON; los documentos YAML necesitan un parser YAML.

Ejemplo en la Practice API, estado 200:

```bash
curl -s -o openapi.json http://127.0.0.1:8080/openapi.json
```

### servers

Intención: Enumerar las URL base respecto de las cuales son relativas las rutas.

Sintaxis: `"servers": [{"url": "http://127.0.0.1:8080"}]`

Efecto: Una ruta como /products se une a una URL de servidor para formar la URL de la solicitud.

Diferencias entre clientes: Los generadores de código y visores de documentación lo usan como destino por defecto; revísalo antes de enviar solicitudes reales.

Ejemplo en la Practice API, estado 200:

```bash
curl -i http://127.0.0.1:8080/health
```

### paths

Intención: Asignar cada plantilla de ruta de URL a sus operaciones.

Sintaxis: `"paths": {"/products/{id}": {...}}`

Efecto: {id} es un parámetro de ruta que completa el cliente. Una ruta concreta como /products/search gana a una plantilla que también podría coincidir.

Diferencias entre clientes: Sustituye la parte de la plantilla tú mismo en curl, PowerShell y urllib, codificando el valor.

Ejemplo en la Practice API, estado 200:

```bash
curl -i http://127.0.0.1:8080/products/3
```

### Operations

Intención: Describir un método en una ruta.

Sintaxis: `"get": {"operationId": "getProduct", "responses": {...}}`

Efecto: operationId es un nombre único que los generadores convierten en nombre de función. Un método ausente en la ruta no forma parte del contrato.

Diferencias entre clientes: El método que envías debe corresponder a una operación; la Practice API responde 405 con Allow para los demás.

Ejemplo en la Practice API, estado 405:

```bash
curl -i -X DELETE http://127.0.0.1:8080/products
```

### parameters

Intención: Describir entradas de ruta, query, cabecera y cookie.

Sintaxis: `{"name": "limit", "in": "query", "schema": {"type": "integer", "maximum": 100}}`

Efecto: in indica dónde va el valor y schema indica qué es válido. Los parámetros de ruta son siempre obligatorios.

Diferencias entre clientes: Los clientes no validan los parámetros por ti, salvo que se hayan generado a partir del documento.

Ejemplo en la Practice API, estado 400:

```bash
curl -i 'http://127.0.0.1:8080/products?limit=101'
```

### requestBody

Intención: Describir el cuerpo que acepta una operación, por media type.

Sintaxis: `"requestBody": {"required": true, "content": {"application/json": {...}}}`

Efecto: Un media type no listado no se acepta, lo que suele significar 415. El schema indica qué campos son obligatorios.

Diferencias entre clientes: Envía el Content-Type que lista el documento, con -H, --json, -ContentType o la cabecera de urllib.

Ejemplo en la Practice API, estado 422:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990}' http://127.0.0.1:8080/products
```

### responses

Intención: Enumerar los códigos de estado que puede responder una operación, con sus cuerpos y cabeceras.

Sintaxis: `"responses": {"200": {...}, "404": {"$ref": "#/components/responses/Problem404"}}`

Efecto: Un estado no listado es una ruptura de contrato salvo que exista una respuesta default. Cada respuesta asocia media types con schemas.

Diferencias entre clientes: Trata cada estado listado en el código cliente, incluidos los de error.

Ejemplo en la Practice API, estado 404:

```bash
curl -i http://127.0.0.1:8080/products/99
```

### components and $ref

Intención: Reutilizar schemas y respuestas por referencia.

Sintaxis: `{"$ref": "#/components/schemas/Product"}`

Efecto: $ref apunta a un JSON Pointer dentro del documento. Resuélvelo antes de leer el schema y vigila las referencias que apuntan a sí mismas.

Diferencias entre clientes: Los validadores y generadores resuelven referencias; al leer a mano, sigue la ruta después de #.

Ejemplo en la Practice API, estado 200:

```bash
curl -s -o openapi.json http://127.0.0.1:8080/openapi.json
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Formatos de error y problem details](../problem-details/README.es.md)
