# PowerShell HTTP Clients

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Send the same requests with Invoke-RestMethod and Invoke-WebRequest and compare them with curl

## Prerequisites

[curl in Depth](../curl-in-depth/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data and unused counters. Quote URLs that contain ? or & so the shell passes them unchanged.

## Concepts

PowerShell has two built-in HTTP commands. Invoke-RestMethod sends a request and converts a JSON answer into objects you can use directly. Invoke-WebRequest returns the whole response: StatusCode, Headers and the raw Content. In PowerShell 7, -SkipHttpErrorCheck keeps 4xx and 5xx answers as normal results instead of errors, and -StatusCodeVariable stores the status.

```text
Task                    curl                         PowerShell 7                        Python urllib
read JSON               curl -s URL                  Invoke-RestMethod URL               urlopen + json.loads
status and headers      curl -i URL                  Invoke-WebRequest URL               response.status, .headers
send JSON               --json 'data'                -Body (ConvertTo-Json) -ContentType Request(data=..., headers=...)
4xx/5xx                 printed (or --fail)          error, or -SkipHttpErrorCheck       HTTPError exception
```

Windows PowerShell 5.1 differs: it lacks those two options, throws an error for every 4xx and 5xx, and in it curl is an alias of Invoke-WebRequest, so type curl.exe for the real curl. Both versions may send local requests through a configured proxy; add -NoProxy in PowerShell 7 if a proxy gets in the way.

## Examples

These are the PowerShell 7 versions of three requests. This guide's checks do not run PowerShell; the curl commands below send the same requests and are checked.

```powershell
Invoke-RestMethod http://127.0.0.1:8080/products/1
$response = Invoke-WebRequest http://127.0.0.1:8080/products/1
$response.StatusCode
$response.Headers['Content-Type']
Invoke-RestMethod http://127.0.0.1:8080/products/99 -SkipHttpErrorCheck -StatusCodeVariable status
$status
$body = @{ sku = 'TOL-003'; name = 'Cable crimper'; category = 'tools'; priceCents = 2990; quantity = 25 } | ConvertTo-Json
Invoke-RestMethod http://127.0.0.1:8080/products -Method Post -ContentType 'application/json' -Body $body
```

```bash
curl -s http://127.0.0.1:8080/products/1
curl -i http://127.0.0.1:8080/products/99
curl -s --json '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

## Expected results

Invoke-RestMethod prints the product as a list of properties (category, id, name, priceCents, quantity, sku), the same data curl prints as `{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"}`. Invoke-WebRequest gives StatusCode 200 and the Content-Type application/json. The missing product leaves 404 in $status instead of throwing, as curl shows:

```text
HTTP/1.1 404 Not Found
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 90
Cache-Control: no-store

{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}
```

The POST creates product 7 and prints it as properties; curl shows `{"category":"tools","id":7,"name":"Cable crimper","priceCents":2990,"quantity":25,"sku":"TOL-003"}`.

## Common errors

Typing curl in Windows PowerShell 5.1 and getting Invoke-WebRequest. Building JSON by string concatenation instead of ConvertTo-Json. Forgetting -ContentType 'application/json'. Expecting the same error handling in 5.1 and 7. Forgetting that ConvertTo-Json stops at two levels of nesting unless you pass -Depth.

## Safety

PowerShell history and transcripts keep the commands you type; do not put real tokens on the command line. Read them from a secret store or an environment variable instead.

## Guided activity

Write a PowerShell 7 script that reads product 1, lowers its quantity by 5 with a PATCH and prints the new quantity, and stops with a clear message if any request does not return 200. If you have PowerShell, run it against your local Practice API and compare the result with the same steps in curl.

## Summary

Invoke-RestMethod returns parsed JSON, Invoke-WebRequest the full response; PowerShell 7 adds -SkipHttpErrorCheck, and curl.exe is always the real curl on Windows.

## Navigation

[Guide](../../../README.md) · [Previous: curl in Depth](../curl-in-depth/README.md) · [Next: Python urllib as an HTTP Client](../python-urllib/README.md)
