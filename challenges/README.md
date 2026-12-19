# Challenges

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Solve 12 practical challenges checked against fixed Practice API responses

## How to use these challenges

Each challenge asks for one request against the local Inventory Practice API. Start a fresh server (python practice-api/inventory_api.py), try the task with the hint only, and then compare with the solution: the command and status shown there are checked by the guide. On Windows, type curl.exe.

## Challenges

### Junior 1 · Read one product

Task: Fetch product 3 with its status line and headers, then name its category, its media type and how caches may treat it.

Hint: curl -i shows the headers before the body; look for Content-Type and Cache-Control.

Lessons: [GET and HEAD](../modules/m01/get-and-head/README.md), [Reading a Raw HTTP Exchange](../modules/m00/reading-an-exchange/README.md)

### Junior 2 · Create a product

Task: Create the product TOL-003, Cable crimper, in the tools category at 2990 cents with 25 units, and find the URL of the new product in the response.

Hint: Send JSON with a Content-Type header and read the Location header.

Lessons: [POST](../modules/m01/post/README.md)

### Junior 3 · Read a problem detail

Task: Ask for product 999 and explain the error using only the fields of the response body.

Hint: Check Content-Type first: application/problem+json has type, title, status and detail.

Lessons: [Problem Details (RFC 9457)](../modules/m02/problem-details/README.md), [Diagnosing Failed Requests](../modules/m02/diagnosing-failures/README.md)

### Junior 4 · Search with a space

Task: Search the products whose name contains box large, letting curl encode the space for you.

Hint: Combine -G with --data-urlencode so the value goes into the query string.

Lessons: [Query Strings and Parameters](../modules/m01/query-strings/README.md)

### Mid-level 1 · Revalidate the catalog

Task: You hold the catalog with ETag "catalog-v1". Ask whether it changed without downloading it again.

Hint: Send the ETag, quotes included, in If-None-Match.

Lessons: [ETags and Conditional Requests](../modules/m06/conditional-requests/README.md), [HTTP Caching Basics](../modules/m06/http-caching/README.md)

### Mid-level 2 · Update without losing changes

Task: Set lowStockThreshold to 8 on /lab/settings so that the change is refused if someone changed the settings since your read of version settings-v1.

Hint: Use PUT with If-Match carrying the ETag you read.

Lessons: [ETags and Conditional Requests](../modules/m06/conditional-requests/README.md)

### Mid-level 3 · Follow the next page

Task: List products two at a time and fetch the second page using the link the first page gives you.

Hint: The first page sends a Link header with rel="next"; copy its URL as is.

Lessons: [Pagination](../modules/m04/pagination/README.md)

### Mid-level 4 · Call with a bearer token

Task: Ask /lab/whoami who you are, authenticating with the published practice token practice-token-reader.

Hint: The token goes in the Authorization header after the word Bearer.

Lessons: [Bearer Tokens](../modules/m05/bearer-tokens/README.md), [Authentication vs Authorization](../modules/m05/authn-vs-authz/README.md)

### Senior 1 · Require a precondition

Task: Show that the settings resource refuses a blind update, and explain why a server should require it for shared configuration.

Hint: Send the PUT without If-Match.

Lessons: [ETags and Conditional Requests](../modules/m06/conditional-requests/README.md), [Designing Consistent Errors](../modules/m04/error-design/README.md)

### Senior 2 · Check least privilege

Task: Prove that the reader token cannot reach the admin resource, and say what a 200 here would mean for the API.

Hint: Call /lab/admin with Bearer practice-token-reader.

Lessons: [Common API Security Risks](../modules/m05/api-security-risks/README.md), [Authentication vs Authorization](../modules/m05/authn-vs-authz/README.md)

### Senior 3 · Plan a retry

Task: Call the flaky resource once and write the retry rule your client should follow, based only on the response.

Hint: Read the status and Retry-After; the method is GET.

Lessons: [Retries and Exponential Backoff](../modules/m06/retries-backoff/README.md)

### Senior 4 · Trace a request

Task: Send a request with your own correlation id and confirm the server used it, so support can find your call in its logs.

Hint: Use the X-Request-ID header on /lab/trace.

Lessons: [Request IDs, Logging and Observability](../modules/m06/observability/README.md)

## Solutions

### Solution: Junior 1 · Read one product

Expected status 200:

```bash
curl -i http://127.0.0.1:8080/products/3
```

The answer is 200 with application/json and Cache-Control: no-store, so no cache may keep it; the category is in the body.

### Solution: Junior 2 · Create a product

Expected status 201:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

The API answers 201 Created and Location: /products/7 on a fresh server.

### Solution: Junior 3 · Read a problem detail

Expected status 404:

```bash
curl -i http://127.0.0.1:8080/products/999
```

The answer is 404 with a problem detail; detail says no product has this id, and the status in the body matches the status line.

### Solution: Junior 4 · Search with a space

Expected status 200:

```bash
curl -G --data-urlencode 'q=box large' http://127.0.0.1:8080/products
```

curl sends q=box%20large and the API answers 200 with the matching products.

### Solution: Mid-level 1 · Revalidate the catalog

Expected status 304:

```bash
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

304 Not Modified has no body: keep using your copy.

### Solution: Mid-level 2 · Update without losing changes

Expected status 200:

```bash
curl -i -X PUT -H 'Content-Type: application/json' -H 'If-Match: "settings-v1"' -d '{"lowStockThreshold":8}' http://127.0.0.1:8080/lab/settings
```

The first update answers 200 with a new ETag; repeating it with settings-v1 would now get 412.

### Solution: Mid-level 3 · Follow the next page

Expected status 200:

```bash
curl -i 'http://127.0.0.1:8080/products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19'
```

The second page answers 200 with products 3 and 4 and another next link; never build the cursor yourself.

### Solution: Mid-level 4 · Call with a bearer token

Expected status 200:

```bash
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/whoami
```

The answer is 200 with the subject and the read scope; without the header the same call gets 401.

### Solution: Senior 1 · Require a precondition

Expected status 428:

```bash
curl -i -X PUT -H 'Content-Type: application/json' -d '{"lowStockThreshold":8}' http://127.0.0.1:8080/lab/settings
```

428 Precondition Required stops lost updates: every writer must prove which version it read.

### Solution: Senior 2 · Check least privilege

Expected status 403:

```bash
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/admin
```

403 with insufficient_scope is correct; a 200 would be broken function level authorization.

### Solution: Senior 3 · Plan a retry

Expected status 503:

```bash
curl -i http://127.0.0.1:8080/lab/flaky
```

503 with Retry-After: 1 on an idempotent GET: wait at least one second, add jitter, and cap the attempts.

### Solution: Senior 4 · Trace a request

Expected status 200:

```bash
curl -i -H 'X-Request-ID: checkout-42' http://127.0.0.1:8080/lab/trace
```

The answer is 200 and echoes checkout-42 in the X-Request-ID header and as requestId in the body.

## Navigation

[Guide](../README.md) · [Previous: Senior Quiz](../quizzes/senior/README.md) · [Next: Technical Interview Questions](../interviews/questions/README.md)
