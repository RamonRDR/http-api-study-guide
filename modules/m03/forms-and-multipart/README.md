# Forms and Multipart Uploads

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Send URL-encoded forms and multipart uploads with curl

## Prerequisites

[Content Types and Negotiation](../content-negotiation/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data. The /lab/echo resource exists only for practice: it reports how the server parsed the body you sent and changes nothing.

## Concepts

HTML forms send application/x-www-form-urlencoded by default: name=value pairs joined with &, with reserved and non-ASCII characters percent-encoded. A name can repeat, so servers read each field as a list. curl -d sends this type and joins several -d values with &; --data-urlencode encodes the value for you.

multipart/form-data sends each field as a separate part with its own headers, separated by a boundary string the client chooses; it is the type for file uploads. curl -F builds it: name=value for text, name=@file for a file, and ;type= to set the file's media type.

An API endpoint accepts only the types it documents: the products resource reads JSON, so a form body gets 415.

## Examples

Echo a form with a repeated field, an encoded field and a multipart upload, then send a form to the products resource. The file notes.txt contains the line Cable test notes.

```bash
curl -i -d 'name=Cable' -d 'qty=2' -d 'qty=3' http://127.0.0.1:8080/lab/echo
curl -i --data-urlencode 'name=Cabo de força' http://127.0.0.1:8080/lab/echo
curl -i -F 'sku=CAB-010' -F 'upload=@notes.txt;type=text/plain' http://127.0.0.1:8080/lab/echo
curl -i -d 'sku=TOL-003' http://127.0.0.1:8080/products
```

On Windows, type curl.exe, for example:

```powershell
curl.exe -i -F "sku=CAB-010" -F "upload=@notes.txt;type=text/plain" http://127.0.0.1:8080/lab/echo
```

## Expected results

The first form returns `{"fields":{"name":["Cable"],"qty":["2","3"]},"mediaType":"application/x-www-form-urlencoded"}`, and the encoded field returns `{"fields":{"name":["Cabo de força"]},"mediaType":"application/x-www-form-urlencoded"}`. The upload returns:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 153
Cache-Control: no-store

{"fields":{"sku":["CAB-010"]},"files":[{"contentType":"text/plain","field":"upload","filename":"notes.txt","size":17}],"mediaType":"multipart/form-data"}
```

The echo reports no length for forms: curl versions encode spaces and pick boundaries differently, so the byte count varies. The form sent to /products returns 415 with `{"detail":"Send the body as application/json.","status":415,"title":"Unsupported Media Type","type":"about:blank"}`.

## Common errors

Building form bodies by hand without encoding. Forgetting that a field can repeat. Setting Content-Type: multipart/form-data yourself without a boundary. Sending files to an endpoint that expects JSON.

## Safety

Upload only fictional files to practice endpoints. Real upload endpoints must limit size and type and never trust the file name the client sends.

## Guided activity

Send a multipart request with two text fields and two files to /lab/echo and check the order of files. Then send the same text fields as a URL-encoded form and compare the reports.

## Summary

Forms are URL-encoded name=value pairs; uploads use multipart parts separated by a boundary, and curl builds both with -d and -F.

## Navigation

[Guide](../../../README.md) · [Previous: Content Types and Negotiation](../content-negotiation/README.md) · [Next: Describing Data with JSON Schema](../json-schema/README.md)
