# Cross-Origin Resource Sharing (CORS)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Read preflight requests and CORS headers and explain what CORS does not protect

## Prerequisites

[HTTPS and Certificates](../https-tls/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data and an unused rate limit. Every credential in this module is a published practice example that works only against this local server; never reuse one anywhere else.

## Concepts

Browsers apply the same-origin policy: a script on one origin (scheme, host and port) cannot read responses from another origin unless that origin allows it. Cross-Origin Resource Sharing (CORS) is how a server gives that permission, with response headers.

```text
Browser page at http://localhost:3000 calls http://127.0.0.1:8080
simple GET      -> sent with Origin; the browser reads the answer only
                   if Access-Control-Allow-Origin allows that origin
non-simple      -> preflight OPTIONS with Access-Control-Request-Method
                   and Access-Control-Request-Headers first
```

For a simple GET the browser sends the request with an Origin header and shows the response to the script only if Access-Control-Allow-Origin names that origin. A request that is not simple, such as a PUT or DELETE, a POST with a JSON body or any request with a header such as Authorization, first triggers a preflight OPTIONS request; the real request follows only if the preflight answer allows the method and the headers. Vary: Origin tells caches the answer depends on the Origin header.

CORS is enforced by browsers, not by servers: curl, scripts and other servers ignore it. It protects users of a browser, and it is not a substitute for authentication.

## Examples

curl does not send Origin by itself, so add it with -H to see what a browser would get: an allowed origin, another origin, an allowed preflight and a preflight for a method the server does not allow. On Windows, type curl.exe and use double quotes instead of single quotes around each header.

```bash
curl -i -H 'Origin: http://localhost:3000' http://127.0.0.1:8080/lab/cors
curl -i -H 'Origin: http://localhost:4000' http://127.0.0.1:8080/lab/cors
curl -i -X OPTIONS -H 'Origin: http://localhost:3000' -H 'Access-Control-Request-Method: GET' -H 'Access-Control-Request-Headers: authorization' http://127.0.0.1:8080/lab/cors
curl -i -X OPTIONS -H 'Origin: http://localhost:3000' -H 'Access-Control-Request-Method: DELETE' http://127.0.0.1:8080/lab/cors
```

## Expected results

The allowed origin gets the permission header:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 37
Cache-Control: no-store
Vary: Origin
Access-Control-Allow-Origin: http://localhost:3000

{"message":"CORS practice resource."}
```

The other origin receives the same body, `{"message":"CORS practice resource."}`, but no Access-Control-Allow-Origin, so a browser would hide it from the script. The allowed preflight answers:

```text
HTTP/1.1 204 No Content
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Cache-Control: no-store
Allow: GET, HEAD, OPTIONS
Vary: Origin
Access-Control-Allow-Methods: GET
Access-Control-Allow-Headers: Authorization
Access-Control-Max-Age: 600
Access-Control-Allow-Origin: http://localhost:3000
```

The DELETE preflight returns 204 with only Allow and Vary: no CORS permission, so a browser would never send the DELETE.

## Common errors

Answering Access-Control-Allow-Origin: * on resources that use cookies or credentials. Reflecting any Origin value back without checking it. Thinking CORS blocks curl or attackers' servers. Forgetting Vary: Origin when the answer depends on the origin.

## Safety

An overly open CORS policy lets any website read responses with your users' browser credentials. Keep an explicit list of trusted origins and test it with the origins you do not trust, as above.

## Guided activity

A front end at http://localhost:3000 must call GET /lab/cors with an Authorization header. Write the preflight request the browser sends and the headers the answer must contain, then check them against the third command's result. Explain what changes if the page moves to http://localhost:4000.

## Summary

CORS lets a server allow specific browser origins to read its responses; preflights check methods and headers first. Browsers enforce it, so it complements authentication rather than replacing it.

## Navigation

[Guide](../../../README.md) · [Previous: HTTPS and Certificates](../https-tls/README.md) · [Next: Common API Security Risks](../api-security-risks/README.md)
