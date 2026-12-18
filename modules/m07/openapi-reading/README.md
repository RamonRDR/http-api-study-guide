# Reading an OpenAPI Document

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Find paths, operations, parameters, schemas and responses in an OpenAPI document

## Prerequisites

[Inspecting Traffic in Browser DevTools](../browser-devtools/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data and unused counters. Quote URLs that contain ? or & so the shell passes them unchanged.

## Concepts

OpenAPI is a standard, machine-readable description of an HTTP API, written in JSON or YAML. Version 3.1 uses JSON Schema for data, so the schemas you met in M03 appear again. Tools read the same document to render reference pages, generate clients and servers, build mocks and test responses.

```text
OpenAPI part                    Answers
info, servers                   what API, which version, where it runs
paths -> /products/{id}         which URLs exist
  get, put, patch, delete       which operations, with operationId and summary
  parameters                    path, query and header inputs with schemas
  requestBody                   what to send, by media type
  responses -> 200, 404 ...     what comes back, by status and media type
components -> schemas           reusable data shapes, referenced with $ref
```

Read an operation from the outside in: the path and method, then its parameters, then the request body, then each response by status. A $ref such as #/components/schemas/Product points to a shared definition elsewhere in the document.

## Examples

The Practice API publishes its own contract for the products resources. Download it, open openapi.json in an editor (it is also in the repository as practice-api/openapi.json), and compare one documented response with the real one. On Windows, type curl.exe and use double quotes around URLs and headers.

```bash
curl -s -o openapi.json http://127.0.0.1:8080/openapi.json
curl -i http://127.0.0.1:8080/products/99
```

This is the GET operation of /products/{id}, taken from the document:

```json
{
  "operationId": "getProduct",
  "summary": "Read one product.",
  "responses": {
    "200": {
      "description": "The product.",
      "content": {
        "application/json": {
          "schema": {
            "$ref": "#/components/schemas/Product"
          }
        }
      }
    },
    "404": {
      "$ref": "#/components/responses/Problem404"
    },
    "406": {
      "$ref": "#/components/responses/Problem406"
    }
  }
}
```

## Expected results

The first command saves the whole document, which starts with openapi 3.1.0 and info.version 0.8.0. The documented 404 points to a Problem response, and the real one matches it:

```text
HTTP/1.1 404 Not Found
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 90
Cache-Control: no-store

{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}
```

## Common errors

Reading only the 200 response and ignoring documented errors. Confusing path parameters ({id}) with query parameters. Missing that a schema with additionalProperties false rejects unknown fields. Trusting a contract that nobody tests against the running API.

## Safety

Published contracts tell attackers what exists too; never document internal or admin endpoints in a public contract by accident, and never put real credentials or internal hostnames in examples.

## Guided activity

Using openapi.json, answer: which operations accept a request body, which query parameter selects cursor pagination, which statuses can createProduct return, and what the ProductPage schema requires. Then find one /lab resource from M06 that the document does not describe.

## Summary

An OpenAPI document lists paths, operations, parameters, request bodies, responses and shared schemas; read it from the path down to each status, and follow $ref links to components.

## Navigation

[Guide](../../../README.md) · [Previous: Inspecting Traffic in Browser DevTools](../browser-devtools/README.md) · [Next: Writing an OpenAPI Contract](../openapi-writing/README.md)
