# Formatos de error y problem details

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar las entradas de la categoría Formatos de error y problem details por intención, sintaxis, efecto y diferencias entre clientes

## Cómo leer esta página

Cada entrada indica su intención, su sintaxis, su efecto y las diferencias entre clientes (curl, PowerShell, urllib de Python y navegadores). Los ejemplos se ejecutan en la Inventory Practice API local en 127.0.0.1, con sus datos ficticios; inicia un servidor nuevo antes de probarlos y escribe curl.exe en Windows.

## Entradas

### type

Intención: Identificar el tipo de problema con una URI.

Sintaxis: `"type": "about:blank"`

Efecto: Los clientes deciden por type, no por el texto de title o detail. about:blank significa que el problema lo describe solo el código de estado, como en todo error de la Practice API.

Diferencias entre clientes: Compáralo como texto; no tiene que apuntar a una página web.

Ejemplo en la Practice API, estado 404:

```bash
curl -i http://127.0.0.1:8080/products/99
```

### title

Intención: Dar un resumen humano corto del tipo de problema.

Sintaxis: `"title": "Unprocessable Content"`

Efecto: Es el mismo en cada aparición de un type; con about:blank es la frase de motivo del estado. No lo interpretes.

Diferencias entre clientes: Muéstralo a las personas; deja que el código use type y status.

Ejemplo en la Practice API, estado 422:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"tool-3","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### status

Intención: Repetir el código de estado HTTP dentro del cuerpo.

Sintaxis: `"status": 422`

Efecto: Útil cuando el cuerpo se registra o se reenvía sin sus cabeceras. Debe coincidir con el estado real; si difieren, confía en la línea de estado.

Diferencias entre clientes: Todo cliente también expone el estado real: curl -w, StatusCode en PowerShell, response.status o HTTPError.code en urllib.

Ejemplo en la Practice API, estado 422:

```bash
curl -i -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"priceCents":-5}' http://127.0.0.1:8080/products/1
```

### detail

Intención: Explicar esta aparición del problema a una persona.

Sintaxis: `"detail": "Field priceCents must be an integer from 0 to 100000000."`

Efecto: Dice qué salió mal y cómo arreglarlo. Nunca debe contener secretos, trazas de pila ni datos de otros usuarios.

Diferencias entre clientes: Imprímelo o regístralo como texto; no dependas de su redacción, que puede cambiar.

Ejemplo en la Practice API, estado 422:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":29.9,"quantity":25}' http://127.0.0.1:8080/products
```

### instance and extensions

Intención: Apuntar a esta aparición y añadir miembros específicos del problema.

Sintaxis: `"instance": "/orders/123/errors/7", "balance": 30`

Efecto: instance es una URI de esta aparición; los miembros de extensión llevan datos como una lista de campos inválidos. La Practice API no envía ninguno de los dos.

Diferencias entre clientes: Los clientes deben ignorar los miembros de extensión que no conocen.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: URLs y parámetros de query](../urls-and-queries/README.es.md) · [Siguiente: Elementos de OpenAPI](../openapi/README.es.md)
