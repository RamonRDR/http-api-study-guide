# Media Types

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Look up the entries of the Media Types category by intent, syntax, effect and client differences

## How to read this page

Each entry gives its intent, its syntax, its effect and how clients differ (curl, PowerShell, Python urllib and browsers). Examples run against the local Inventory Practice API on 127.0.0.1 with its fictional data; start a fresh server before trying them, and type curl.exe on Windows.

## Entries

### application/json

Intent: Carry structured data as JSON text in UTF-8.

Syntax: `Content-Type: application/json`

Effect: The default for API bodies. JSON has no charset parameter; it is UTF-8. Numbers have no fixed precision, so send money as integer cents.

Client differences: curl --json sets this type and Accept; Invoke-RestMethod converts objects with ConvertTo-Json; urllib needs json.dumps and the header.

Example on the Practice API, status 201:

```bash
curl -s --json '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### application/problem+json

Intent: Carry a machine-readable error report as defined by RFC 9457.

Syntax: `Content-Type: application/problem+json`

Effect: A JSON object with type, title, status and detail. Clients can detect errors by this type instead of parsing text.

Client differences: Invoke-RestMethod throws on 4xx and 5xx unless PowerShell 7 -SkipHttpErrorCheck is used, so read the body from the error record; curl gives you the body as usual and urllib from the HTTPError it raises.

Example on the Practice API, status 404:

```bash
curl -i http://127.0.0.1:8080/products/999
```

### application/merge-patch+json

Intent: Describe a partial update as a JSON object to merge, as defined by RFC 7396.

Syntax: `Content-Type: application/merge-patch+json`

Effect: Fields present replace the stored ones, absent fields stay, and null removes a field. The Practice API rejects null for required fields with 422.

Client differences: No client sets it for you: pass it with -H, -ContentType or the urllib header.

Example on the Practice API, status 200:

```bash
curl -s -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"quantity":10}' http://127.0.0.1:8080/products/2
```

### application/x-www-form-urlencoded

Intent: Send HTML form fields as name=value pairs joined by ampersands.

Syntax: `Content-Type: application/x-www-form-urlencoded`

Effect: Values are percent-encoded and a name may repeat. Only flat text fields fit; JSON APIs often answer 415.

Client differences: curl -d uses it by default; PowerShell uses it for a hashtable -Body on POST; urllib sends it when you pass urlencode output.

Example on the Practice API, status 200:

```bash
curl -i -d name=Cable -d qty=2 -d qty=3 http://127.0.0.1:8080/lab/echo
```

### multipart/form-data

Intent: Send form fields and files in separate parts of one body.

Syntax: `Content-Type: multipart/form-data; boundary=----practice`

Effect: A boundary string separates the parts, and each part has its own headers, such as a file name and type. Let the client build the boundary.

Client differences: curl -F builds it; PowerShell 7 has -Form; urllib has no builder, so you assemble the parts yourself.

Example on the Practice API, status 200:

Create notes.txt in the current folder with this content:

```text
Cable test notes
```

```bash
curl -i -F sku=CAB-010 -F 'upload=@notes.txt;type=text/plain' http://127.0.0.1:8080/lab/echo
```

### application/schema+json

Intent: Carry a JSON Schema document.

Syntax: `Content-Type: application/schema+json`

Effect: Tells tools the body is a schema, not data. The Practice API serves its product schema with this type and answers 406 to Accept: application/json.

Client differences: curl and urllib return the text, so parse it with json.loads; check whether your PowerShell version parses +json types, or use ConvertFrom-Json.

Example on the Practice API, status 200:

```bash
curl -i http://127.0.0.1:8080/schemas/product
```

## Navigation

[Guide](../../README.md) · [Previous: Response Headers](../response-headers/README.md) · [Next: Authentication Schemes](../authentication/README.md)
