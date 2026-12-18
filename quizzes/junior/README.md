# Junior Quiz

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Check Junior-level HTTP and API knowledge with 12 deterministic questions

## How to use this quiz

Answer the twelve questions before opening the answer key. Each answer names the lesson that teaches it; when a status is part of the answer, the key shows the command that returns it on the local Inventory Practice API, checked by the guide. Aim for at least 10 correct answers, and revisit the lessons behind the ones you missed.

## Questions

### 1. In http://127.0.0.1:8080/products?category=storage, which part is the query string?

- A: /products
- B: category=storage
- C: 127.0.0.1
- D: 8080

### 2. What does a HEAD request return compared with GET on the same URL?

- A: The same status and headers, without a body
- B: Only the body, without headers
- C: A list of the allowed methods
- D: Nothing, because HEAD is deprecated

### 3. Which status does the Practice API return when a POST to /products creates a product?

- A: 200 OK
- B: 204 No Content
- C: 201 Created
- D: 202 Accepted

### 4. Which method is safe, meaning it must not change state on the server?

- A: POST
- B: PATCH
- C: DELETE
- D: GET

### 5. A PUT to /products/4 sends only the quantity field. What does the Practice API answer?

- A: 422, because PUT replaces the whole product and required fields are missing
- B: 200, and only the quantity changes
- C: 201, and a new product is created
- D: 405, because PUT is not allowed

### 6. What does a status code in the 5xx class tell the client?

- A: The request was malformed and must be fixed
- B: The resource moved to another URL
- C: The request succeeded without a body
- D: The server failed to handle a request that may be valid

### 7. A request to /lab/whoami without any credentials gets which status?

- A: 403 Forbidden
- B: 401 Unauthorized
- C: 404 Not Found
- D: 400 Bad Request

### 8. You run curl -i on a URL that answers 301. What happens without -L?

- A: curl follows the Location header automatically
- B: curl exits with an error code
- C: curl prints the 301 response and stops
- D: curl retries the same URL

### 9. Which of these request bodies is valid JSON?

- A: {sku: "TOL-003"}
- B: {"sku": "TOL-003",}
- C: {"sku": "TOL-003"}
- D: {'sku': 'TOL-003'}

### 10. A client sends Accept: text/csv for /products/1, but the API only produces JSON. What is the answer?

- A: 200 with a CSV body
- B: 406 Not Acceptable
- C: 415 Unsupported Media Type
- D: 400 Bad Request

### 11. curl -d sku=TOL-003 sends a body with which Content-Type when you set none?

- A: application/json
- B: text/plain
- C: multipart/form-data
- D: application/x-www-form-urlencoded

### 12. Which curl option makes a 4xx or 5xx response end the command with a non-zero exit code?

- A: --fail
- B: -i
- C: -L
- D: -v

## Answer key

### 1

Answer: B. category=storage

Everything after ? is the query string; /products is the path, 127.0.0.1 the host and 8080 the port.

Lesson: [Anatomy of a URL](../../modules/m00/url-anatomy/README.md)

### 2

Answer: A. The same status and headers, without a body

HEAD answers like GET without the body: curl -I on product 6 shows status 200 and the headers only. The list of allowed methods comes from OPTIONS.

Lesson: [GET and HEAD](../../modules/m01/get-and-head/README.md)

Check on the Practice API, status 200:

```bash
curl -I http://127.0.0.1:8080/products/6
```

### 3

Answer: C. 201 Created

A creation answers 201 Created with a Location header pointing to the new product.

Lesson: [POST](../../modules/m01/post/README.md)

Check on the Practice API, status 201:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### 4

Answer: D. GET

GET is safe, idempotent and cacheable. DELETE is idempotent but not safe; POST and PATCH are neither in general.

Lesson: [Safe, Idempotent and Cacheable Methods](../../modules/m01/safe-idempotent-cacheable/README.md)

### 5

Answer: A. 422, because PUT replaces the whole product and required fields are missing

PUT sends the full representation, so missing fields fail validation with 422. To change one field, use PATCH with a merge patch.

Lesson: [PUT and PATCH](../../modules/m01/put-and-patch/README.md)

Check on the Practice API, status 422:

```bash
curl -i -X PUT -H 'Content-Type: application/json' -d '{"quantity":40}' http://127.0.0.1:8080/products/4
```

### 6

Answer: D. The server failed to handle a request that may be valid

5xx means a server-side failure; 503 on /lab/status/503 is an example. Malformed requests are 4xx, moves are 3xx and success is 2xx.

Lesson: [Status Code Classes](../../modules/m02/status-code-classes/README.md)

Check on the Practice API, status 503:

```bash
curl -i http://127.0.0.1:8080/lab/status/503
```

### 7

Answer: B. 401 Unauthorized

401 means the client is not authenticated and comes with WWW-Authenticate. 403 is for a known client that lacks permission.

Lesson: [Authentication vs Authorization](../../modules/m05/authn-vs-authz/README.md)

Check on the Practice API, status 401:

```bash
curl -i http://127.0.0.1:8080/lab/whoami
```

### 8

Answer: C. curl prints the 301 response and stops

curl shows the 301 with its Location and stops; add -L to follow it. PowerShell, urllib and browsers follow redirects by default.

Lesson: [3xx Redirection](../../modules/m02/redirects/README.md)

Check on the Practice API, status 301:

```bash
curl -i http://127.0.0.1:8080/lab/status/301
```

### 9

Answer: C. {"sku": "TOL-003"}

JSON needs double-quoted keys and strings and allows no trailing comma; the echo resource answers 400 to the trailing comma.

Lesson: [JSON Syntax and Types](../../modules/m03/json-syntax/README.md)

Check on the Practice API, status 400:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003",}' http://127.0.0.1:8080/lab/echo
```

### 10

Answer: B. 406 Not Acceptable

406 means the server cannot produce any type the client accepts. 415 is about the type of the body the client sent.

Lesson: [Content Types and Negotiation](../../modules/m03/content-negotiation/README.md)

Check on the Practice API, status 406:

```bash
curl -i -H 'Accept: text/csv' http://127.0.0.1:8080/products/1
```

### 11

Answer: D. application/x-www-form-urlencoded

curl -d defaults to form encoding, so the JSON-only /products answers 415; use --json or set Content-Type.

Lesson: [Forms and Multipart Uploads](../../modules/m03/forms-and-multipart/README.md)

Check on the Practice API, status 415:

```bash
curl -i -d sku=TOL-003 http://127.0.0.1:8080/products
```

### 12

Answer: A. --fail

With --fail, curl exits with code 22 on an HTTP error such as the 404 for product 99. -i shows headers, -L follows redirects and -v shows the exchange.

Lesson: [curl in Depth](../../modules/m07/curl-in-depth/README.md)

Check on the Practice API, status 404:

```bash
curl -sS --fail http://127.0.0.1:8080/products/99
```

## Navigation

[Guide](../../README.md) · [Next: Mid-level Quiz](../mid/README.md)
