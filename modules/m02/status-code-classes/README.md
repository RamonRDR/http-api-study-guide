# Status Code Classes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Interpret the five status code classes and what each tells the client to do

## Prerequisites

[HTTP Message Structure](../../m01/message-structure/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data. The /lab/status resource exists only for practice: it answers with the status code in its path.

## Concepts

Every response carries a three-digit status code. The first digit is the class, and a client that does not know a specific code must treat it like the x00 code of its class: an unknown 299 is handled as 200, an unknown 499 as 400.

1xx codes are informational and precede the final response; curl rarely shows them. 2xx means the request succeeded, 3xx that the client must look elsewhere, 4xx that the request has a problem the client must fix, and 5xx that the server failed to fulfil a valid request.

The reason phrase after the code, such as OK or Not Found, is only a human hint. Programs must decide by the number.

## Examples

Ask the lab for one code from three classes:

```bash
curl -i http://127.0.0.1:8080/lab/status/200
curl -i http://127.0.0.1:8080/lab/status/404
curl -i http://127.0.0.1:8080/lab/status/503
```

On Windows, type curl.exe, for example:

```powershell
curl.exe -i http://127.0.0.1:8080/lab/status/503
```

The five classes at a glance:

```text
Class  Meaning        What the client should do
1xx    Informational  Wait for the final response
2xx    Success        Use the response
3xx    Redirection    Look at Location or reuse a cached copy
4xx    Client error   Fix the request (429: wait, then repeat)
5xx    Server error   Retry later only if the request is safe to repeat
```

## Expected results

The first request returns HTTP/1.1 200 OK with `{"code":200,"reason":"OK"}`. The second returns HTTP/1.1 404 Not Found with a problem details body. The third returns:

```text
HTTP/1.1 503 Service Unavailable
Server: InventoryPracticeAPI/0.5.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 112
Cache-Control: no-store
Retry-After: 30

{"detail":"The lab simulated this status code.","status":503,"title":"Service Unavailable","type":"about:blank"}
```

## Common errors

Testing the reason phrase instead of the number. Treating every non-200 code as a failure: 201 and 204 are successes. Treating 4xx and 5xx the same way: only some 5xx responses are worth retrying, while most 4xx responses need a changed request; 429 asks you to wait and send the same request again. Expecting curl to fail on 404 or 503: without extra options it reports any HTTP response as success.

## Safety

The lab only returns canned responses; nothing breaks on the server when you ask it for 500 or 503.

## Guided activity

Request /lab/status/201, /lab/status/308 and /lab/status/422 and write the class and the expected client action for each. Then request /lab/status/418 and explain why the lab answers 404.

## Summary

The first digit of a status code is its class; clients decide by the number and treat unknown codes like the x00 of their class.

## Navigation

[Guide](../../../README.md) · [Next: 2xx Success](../success-codes/README.md)
