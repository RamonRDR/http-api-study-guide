# curl in Depth

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Combine curl options for headers, bodies, output, verbosity and failure handling

## Prerequisites

[Mapping Operations to Methods](../../m04/crud-mapping/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data and unused counters. Quote URLs that contain ? or & so the shell passes them unchanged.

## Concepts

Until now the lessons mostly used curl -i to see the whole response. In scripts you usually want something else: only the body, only the status, a saved file, a clear failure when the server returns an error, or every detail when something is wrong. curl options combine to do each of these.

```text
Option                        Effect
-i                            print the status line and headers before the body
-s, -S (together: -sS)        hide the progress meter; -S still shows errors
-o file                       save the body to a file instead of printing it
-w '%{http_code}\n'           print chosen details after the transfer
--fail                        exit with code 22 on 4xx/5xx and print no error body
--json 'data'                 send JSON with Content-Type and Accept set (curl 7.82+)
-v                            show the request and response headers and connection steps
-X METHOD, -H 'Name: value'   choose the method, add a header
--max-time, --connect-timeout limit how long curl waits
```

Two details matter in automation. By default curl exits with code 0 even for a 404 or 500, because the transfer itself worked; --fail turns HTTP errors into exit code 22 so a script can stop. And -o, -w and -s change only what curl prints or saves, never the request it sends.

## Examples

Print only a body; save a body and print its status and type; fail on a missing product and show the exit code; update with --json; and watch a request in verbose mode. These commands are written for bash. PowerShell 7.3 or later passes the single-quoted values with their inner double quotes unchanged to curl.exe; Windows PowerShell 5.1 removes those inner quotes, so use Git Bash or WSL there.

```bash
curl -s http://127.0.0.1:8080/products/1
curl -sS -o product.json -w '%{http_code} %{content_type}\n' http://127.0.0.1:8080/products/1
curl -sS --fail http://127.0.0.1:8080/products/99
echo $?
curl -s -X PATCH --json '{"quantity":30}' http://127.0.0.1:8080/products/1
curl -v http://127.0.0.1:8080/health
```

## Expected results

The first command prints only `{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"}`. The second prints 200 application/json and leaves the same JSON in product.json. The third prints no body, only the error line, and echo $? shows the exit code:

```text
curl: (22) The requested URL returned error: 404
22
```

The PATCH prints `{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":30,"sku":"CBL-001"}`. In verbose mode, lines starting with `>` are what curl sent and lines starting with `<` are what it received; lines starting with `*` (connection details) and the curl version differ between systems:

```text
> GET /health HTTP/1.1
> Host: 127.0.0.1:8080
> User-Agent: curl/8.x.y
> Accept: */*
>
< HTTP/1.1 200 OK
< Server: InventoryPracticeAPI/0.8.0
< Date: Fri, 18 Dec 2026 12:00:00 GMT
< Content-Type: application/json
< Content-Length: 36
< Cache-Control: no-store
<
{"apiVersion":"0.8.0","status":"ok"}
```

## Common errors

Expecting curl to fail on a 404 without --fail. Combining --fail with -i and wondering where the error body went. Using -s alone in scripts, which also hides real errors; use -sS. Leaving -v output with Authorization headers in shared logs.

## Safety

Verbose output prints every request header, including credentials. Use it on this local server freely, and redact it before sharing output from real services.

## Guided activity

Write a one-line command that checks whether product 6 exists: it must print nothing on success, fail with a non-zero exit code if it does not, and save the body to product6.json. Then explain what $? would show after deleting the product and running it again.

## Summary

curl options control what is printed (-i, -s, -S, -o, -w, -v) and how failures are reported (--fail); --json and -X shape the request, and the exit code is what scripts should check.

## Navigation

[Guide](../../../README.md) · [Next: PowerShell HTTP Clients](../powershell-clients/README.md)
