# Describing Data with JSON Schema

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Read and write a small JSON Schema for a resource

## Prerequisites

[Forms and Multipart Uploads](../forms-and-multipart/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data. The /lab/echo resource exists only for practice: it reports how the server parsed the body you sent and changes nothing.

## Concepts

JSON Schema describes the shape of a JSON document in JSON. type restricts the value type, properties describes each member, required lists the members that must be present, additionalProperties set to false forbids any other member, and keywords such as pattern, minLength, maximum and enum restrict values.

A schema is a contract that clients, servers, documentation and tests can share. This API publishes the schema of the product documents it accepts at /schemas/product, written in draft 2020-12; the id is assigned by the server and is therefore not part of it.

## Examples

Fetch the schema, then send a document that misses a required member and one with an extra member. On Windows, type curl.exe and send JSON bodies from a file saved as UTF-8, as in the POST lesson; Windows PowerShell 5.1 can strip the inner quotes of -d arguments.

```bash
curl -s http://127.0.0.1:8080/schemas/product
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990}' http://127.0.0.1:8080/products
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25,"id":7}' http://127.0.0.1:8080/products
```

## Expected results

The schema, formatted here for reading (the server sends it on one line):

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

The first document returns HTTP/1.1 422 Unprocessable Content with `{"detail":"Missing field: quantity.","status":422,"title":"Unprocessable Content","type":"about:blank"}`, and the second returns 422 with `{"detail":"Unknown field: id.","status":422,"title":"Unprocessable Content","type":"about:blank"}`. Each matches a schema rule: required and additionalProperties.

## Common errors

Forgetting additionalProperties, so typos pass silently. Writing a pattern without anchors. Treating the schema as documentation only, so it drifts from the code. Putting server-assigned fields such as id in the input schema.

## Safety

A schema check is one layer: the server must still check permissions and business rules, such as a unique sku.

## Guided activity

Read the schema and list three documents it rejects and one it accepts. Then write a small schema for a fictional supplier with a required name and an optional email.

## Summary

JSON Schema turns the shape of a document into a shareable contract: types, required members, value rules and no surprises.

## Navigation

[Guide](../../../README.md) · [Previous: Forms and Multipart Uploads](../forms-and-multipart/README.md) · [Next: Validating Request Payloads](../validating-payloads/README.md)
