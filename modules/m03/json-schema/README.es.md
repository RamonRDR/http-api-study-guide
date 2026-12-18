# Describir datos con JSON Schema

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Leer y escribir un JSON Schema pequeño para un recurso

## Prerrequisitos

[Formularios y cargas multipart](../forms-and-multipart/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales. El recurso /lab/echo existe solo para practicar: informa cómo interpretó el servidor el cuerpo enviado y no cambia nada.

## Conceptos

JSON Schema describe en JSON la forma de un documento JSON. type restringe el tipo de valor, properties describe cada miembro, required enumera los miembros obligatorios, additionalProperties en false prohíbe cualquier otro miembro, y palabras clave como pattern, minLength, maximum y enum restringen los valores.

Un schema es un contrato que pueden compartir clientes, servidores, documentación y pruebas. Esta API publica en /schemas/product el schema de los documentos de producto que acepta, escrito en el draft 2020-12; el id lo asigna el servidor y por eso no forma parte de él.

## Ejemplos

Obtén el schema y luego envía un documento al que le falta un miembro obligatorio y otro con un miembro de más. En Windows, escribe curl.exe y envía los cuerpos JSON desde un archivo guardado en UTF-8, como en la lección de POST; Windows PowerShell 5.1 puede quitar las comillas internas de los argumentos -d.

```bash
curl -s http://127.0.0.1:8080/schemas/product
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990}' http://127.0.0.1:8080/products
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25,"id":7}' http://127.0.0.1:8080/products
```

## Resultados esperados

El schema, formateado aquí para leerlo (el servidor lo envía en una sola línea):

```text
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "category": {
      "enum": [
        "cables",
        "storage",
        "tools"
      ]
    },
    "name": {
      "maxLength": 80,
      "minLength": 1,
      "pattern": "\\S",
      "type": "string"
    },
    "priceCents": {
      "maximum": 100000000,
      "minimum": 0,
      "type": "integer"
    },
    "quantity": {
      "maximum": 100000000,
      "minimum": 0,
      "type": "integer"
    },
    "sku": {
      "pattern": "^[A-Z]{3}-[0-9]{3}$",
      "type": "string"
    }
  },
  "required": [
    "sku",
    "name",
    "category",
    "priceCents",
    "quantity"
  ],
  "title": "Product",
  "type": "object"
}
```

El primer documento devuelve HTTP/1.1 422 Unprocessable Content con `{"detail":"Missing field: quantity.","status":422,"title":"Unprocessable Content","type":"about:blank"}`, y el segundo devuelve 422 con `{"detail":"Unknown field: id.","status":422,"title":"Unprocessable Content","type":"about:blank"}`. Cada uno corresponde a una regla del schema: required y additionalProperties.

## Errores comunes

Olvidar additionalProperties, de modo que las erratas pasan sin aviso. Escribir un pattern sin anclas. Tratar el schema solo como documentación, hasta que se aleja del código. Poner campos asignados por el servidor, como id, en el schema de entrada.

## Seguridad

La comprobación con schema es una capa: el servidor todavía debe comprobar permisos y reglas de negocio, como un sku único.

## Actividad guiada

Lee el schema y enumera tres documentos que rechaza y uno que acepta. Luego escribe un schema pequeño para un proveedor ficticio con un nombre obligatorio y un email opcional.

## Resumen

JSON Schema convierte la forma de un documento en un contrato compartible: tipos, miembros obligatorios, reglas de valor y ninguna sorpresa.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Formularios y cargas multipart](../forms-and-multipart/README.es.md) · [Siguiente: Validar payloads de solicitud](../validating-payloads/README.es.md)
