# OpenAPI Elements

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Look up the entries of the OpenAPI Elements category by intent, syntax, effect and client differences

## How to read this page

Each entry gives its intent, its syntax, its effect and how clients differ (curl, PowerShell, Python urllib and browsers). Examples run against the local Inventory Practice API on 127.0.0.1 with its fictional data; start a fresh server before trying them, and type curl.exe on Windows.

## Entries

### openapi and info

Intent: Name the OpenAPI version and describe the API.

Syntax: `"openapi": "3.1.0", "info": {"title": "Inventory Practice API", "version": "0.8.0"}`

Effect: openapi is the specification version and decides which rules apply; info.version is the version of this API document.

Client differences: Tools such as the Practice API contract check read it as JSON; YAML documents need a YAML parser.

Example on the Practice API, status 200:

```bash
curl -s -o openapi.json http://127.0.0.1:8080/openapi.json
```

### servers

Intent: List the base URLs the paths are relative to.

Syntax: `"servers": [{"url": "http://127.0.0.1:8080"}]`

Effect: A path such as /products is joined to a server URL to make the request URL.

Client differences: Code generators and documentation viewers use it as the default target; check it before sending real requests.

Example on the Practice API, status 200:

```bash
curl -i http://127.0.0.1:8080/health
```

### paths

Intent: Map each URL path template to its operations.

Syntax: `"paths": {"/products/{id}": {...}}`

Effect: {id} is a path parameter filled in by the client. A concrete path such as /products/search wins over a template that could also match.

Client differences: Replace the template part yourself in curl, PowerShell and urllib, encoding the value.

Example on the Practice API, status 200:

```bash
curl -i http://127.0.0.1:8080/products/3
```

### Operations

Intent: Describe one method on one path.

Syntax: `"get": {"operationId": "getProduct", "responses": {...}}`

Effect: operationId is a unique name that generators turn into a function name. A method missing from the path is not part of the contract.

Client differences: The method you send must match an operation; the Practice API answers 405 with Allow for others.

Example on the Practice API, status 405:

```bash
curl -i -X DELETE http://127.0.0.1:8080/products
```

### parameters

Intent: Describe path, query, header and cookie inputs.

Syntax: `{"name": "limit", "in": "query", "schema": {"type": "integer", "maximum": 100}}`

Effect: in says where the value goes and schema says what is valid. Path parameters are always required.

Client differences: Clients do not validate parameters for you unless generated from the document.

Example on the Practice API, status 400:

```bash
curl -i 'http://127.0.0.1:8080/products?limit=101'
```

### requestBody

Intent: Describe the body an operation accepts, per media type.

Syntax: `"requestBody": {"required": true, "content": {"application/json": {...}}}`

Effect: A media type not listed is not accepted, which usually means 415. The schema says which fields are required.

Client differences: Send the Content-Type the document lists, with -H, --json, -ContentType or the urllib header.

Example on the Practice API, status 422:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990}' http://127.0.0.1:8080/products
```

### responses

Intent: List the status codes an operation may answer, with their bodies and headers.

Syntax: `"responses": {"200": {...}, "404": {"$ref": "#/components/responses/Problem404"}}`

Effect: A status not listed is a contract break unless a default response exists. Each response maps media types to schemas.

Client differences: Handle every listed status in client code, errors included.

Example on the Practice API, status 404:

```bash
curl -i http://127.0.0.1:8080/products/99
```

### components and $ref

Intent: Reuse schemas and responses by reference.

Syntax: `{"$ref": "#/components/schemas/Product"}`

Effect: $ref points to a JSON Pointer inside the document. Resolve it before reading the schema, and watch for references that refer back to themselves.

Client differences: Validators and generators resolve references; when reading by hand, follow the path after #.

Example on the Practice API, status 200:

```bash
curl -s -o openapi.json http://127.0.0.1:8080/openapi.json
```

## Navigation

[Guide](../../README.md) · [Previous: Error Formats and Problem Details](../problem-details/README.md)
