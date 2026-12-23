# Status & Error Triage: reference solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## How to use this page

Finish your own triage.md first. This is one complete answer, not the only one: compare the facts and the reasons, not the wording.

## The seven failures

| Step | Status | Class | Cause and evidence | Who acts |
| --- | --- | --- | --- | --- |
| 1 | 404 | Client error | The path /product/1 does not exist: the collection is /products. The detail says that no resource matches this path. | Client |
| 2 | 400 | Client error | category was sent twice. The detail says that it must appear at most once. | Client |
| 3 | 415 | Client error | The body was sent as text/plain. The detail asks for application/json. | Client |
| 4 | 422 | Client error | The JSON is valid, but PUT replaces the whole product and the body has only quantity. The detail names the first missing field, sku. | Client |
| 5 | 405 | Client error | The collection does not support DELETE. The Allow header lists what it supports. | Client |
| 6 | 401 | Client error | The request has no credentials. The WWW-Authenticate header asks for them. | Client |
| 7 | 503 | Server error | The service is unavailable for now. The Retry-After header gives the wait: 30 seconds. | Client waits; the operator investigates if it continues |

## Corrected requests

The corrections for steps 1, 2 and 6 are the last three commands of the project. All of them answer 200:

```bash
curl -i http://127.0.0.1:8080/products/1
curl -i 'http://127.0.0.1:8080/products?category=tools'
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/whoami
```

Step 3 needs the right media type and a complete product. It answers 201 with Location: /products/7:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

Step 4 has two corrections. To change only the quantity, use PATCH. To replace the product, send PUT with every field. Both answer 200:

```bash
curl -i -X PATCH -H 'Content-Type: application/json' -d '{"quantity":1}' http://127.0.0.1:8080/products/1
curl -i -X PUT -H 'Content-Type: application/json' -d '{"sku":"CBL-001","name":"USB-C cable 1 m","category":"cables","priceCents":1290,"quantity":1}' http://127.0.0.1:8080/products/1
```

Step 5 cannot delete the whole collection. If the partner wanted to remove one product, the request needs its id. It answers 204 without a body:

```bash
curl -i -X DELETE http://127.0.0.1:8080/products/1
```

## The headers that decide the next step

- 401, WWW-Authenticate: it lists the accepted schemes, Basic and Bearer. The client sends credentials in one of them; repeating the same request changes nothing.
- 405, Allow: it lists GET, HEAD, POST and OPTIONS. The client chooses one of them or another resource.
- 503, Retry-After: the client waits at least 30 seconds and sends the same request again, with a limit of attempts. The request was not wrong.

## Other good answers

Another correction is fine if you ran it and it worked. Restart the server before testing, because POST, PUT, PATCH and DELETE change the data. Every cause must point to a header or to the problem details, not to a guess.

## Navigation

[Back to the project](../README.md)
