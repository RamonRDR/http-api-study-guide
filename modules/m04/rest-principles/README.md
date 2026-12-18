# REST Principles and Constraints

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain the REST constraints and what they mean for an HTTP API

## Prerequisites

[Problem Details (RFC 9457)](../../m02/problem-details/README.md) and [Content Types and Negotiation](../../m03/content-negotiation/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data. Quote URLs that contain ? or & so the shell passes them unchanged.

## Concepts

REST is an architectural style with a few constraints. Client and server are separate. Every request is stateless: it carries everything the server needs, so any server instance can answer it. Responses say whether they can be cached. Layers, such as proxies, can sit in between without the client noticing. And the interface is uniform.

A uniform interface means resources are identified by URIs, manipulated through representations such as JSON, described by self-descriptive messages (method, status, media type, headers) and connected by links, so a client can follow a next link instead of building URLs itself.

## Examples

Read one resource, ask which methods a collection supports, and follow a link the server provides. On Windows, type curl.exe, use double quotes around URLs and send JSON bodies from a file, as in the POST lesson.

```bash
curl -i http://127.0.0.1:8080/products/1
curl -i -X OPTIONS http://127.0.0.1:8080/products
curl -i 'http://127.0.0.1:8080/products?limit=2'
```

## Expected results

The GET returns product 1, OPTIONS answers 204 No Content with Allow: GET, HEAD, POST, OPTIONS, and the paginated request carries a link to the next page in the body and in the Link header:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 304
Cache-Control: no-store
Link: </products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19>; rel="next"

{"count":2,"items":[{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"},{"category":"cables","id":2,"name":"HDMI cable 2 m","priceCents":2450,"quantity":45,"sku":"CBL-002"}],"limit":2,"next":"/products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19","total":6}
```

## Common errors

Calling any JSON over HTTP REST. Keeping session state on the server between requests. Putting verbs in URIs, such as /getProducts. Ignoring links and hard-coding URL patterns in clients.

## Safety

Statelessness means every request carries its own credentials; later modules show how to send them safely. These examples only read data.

## Guided activity

For each REST constraint, name one thing in the Practice API that follows it or breaks it. Then explain what a client gains by following the next link instead of computing the next offset.

## Summary

REST constrains how clients and servers interact: stateless requests, cacheable responses, layers and a uniform interface of URIs, representations, self-descriptive messages and links.

## Navigation

[Guide](../../../README.md) · [Next: Resources and URI Design](../resources-and-uris/README.md)
