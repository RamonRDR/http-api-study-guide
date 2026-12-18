# Your First Requests with curl

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Send GET requests with curl and read the status, headers and body of each response

## Prerequisites

[Running the Inventory Practice API](../practice-api-setup/README.md), with the server running on port 8080.

## Concepts

Without options, curl sends a GET request and prints only the response body. The option -i (include) also prints the status line and the response headers before the body.

The Practice API has three resources: /health, the collection /products and one product per id under /products/. A collection response wraps the items in an object with a count. A product that does not exist returns status 404 with a problem details body, a standard JSON shape for errors.

## Examples

Four requests on macOS or Linux:

```bash
curl http://127.0.0.1:8080/health
curl http://127.0.0.1:8080/products
curl -i http://127.0.0.1:8080/products/1
curl -i http://127.0.0.1:8080/products/999
```

On Windows, type curl.exe instead of curl, for example:

```powershell
curl.exe http://127.0.0.1:8080/health
curl.exe -i http://127.0.0.1:8080/products/1
```

## Expected results

The first command prints `{"apiVersion":"0.4.0","status":"ok"}`. The second prints one line of JSON that starts like this, with six products and a count of 6:

```text
{"count":6,"items":[{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"},...]}
```

The third prints the status line HTTP/1.1 200 OK, headers such as Content-Type: application/json and Content-Length: 102, an empty line and the body `{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"}`. The fourth prints HTTP/1.1 404 Not Found, Content-Type: application/problem+json and the body `{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}`.

## Common errors

Connection refused or Failed to connect: the server is not running or uses another port. Expecting a 404 to make curl fail: curl reports any HTTP response as success, so read the status line with -i. Typing a trailing slash or a misspelled path such as /product/1: the API answers 404 for paths it does not know.

## Safety

GET requests only read data, so you can repeat them as often as you like. All four requests stay on 127.0.0.1.

## Guided activity

Request products 3 and 4 with -i. Which product has zero units in stock? Then request /products/0 and /products/abc and compare their status codes and detail messages with the 404 above.

## Summary

curl sends GET by default and prints the body; -i adds the status line and headers, which tell you whether the request succeeded.

## Navigation

[Guide](../../../README.md) · [Previous: Running the Inventory Practice API](../practice-api-setup/README.md) · [Next: Reading a Raw HTTP Exchange](../reading-an-exchange/README.md)
