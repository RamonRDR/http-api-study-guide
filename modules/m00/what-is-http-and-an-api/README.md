# What HTTP and APIs Are

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain what HTTP and an API are and how a web API uses HTTP to exchange data

## Prerequisites

None. This is the first lesson of the guide; you only need a text editor or a browser to read it.

## Concepts

HTTP (Hypertext Transfer Protocol) is a text-based, request–response protocol. A client sends a request message that names a method and a target; a server answers with a response message that carries a three-digit status code, header fields and, often, a body.

An API (application programming interface) is a contract that lets one program use another. A web API publishes that contract over HTTP: each resource has a URL, each operation uses a method such as GET, and data travels in a format such as JSON.

HTTP is stateless: each request carries everything the server needs to answer it. The same messages work from a browser, curl, a script or another server, which is why HTTP is the common language of web APIs.

## Examples

The exchange below is what a client and the Inventory Practice API of this guide send to each other when the client asks for product 1. You will reproduce it yourself in the lesson Your First Requests with curl.

```http
GET /products/1 HTTP/1.1
Host: 127.0.0.1:8080
Accept: */*

HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 102
Cache-Control: no-store

{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"}
```

## Expected results

Read the exchange from top to bottom: the request line GET /products/1 HTTP/1.1, the Host header and an empty line end the request. The response starts with the status line HTTP/1.1 200 OK, then headers, an empty line and a JSON body that describes the USB-C cable 1 m with 120 units in stock.

## Common errors

Thinking HTTP and the web browser are the same thing: a browser is only one HTTP client. Thinking every API is a web API: libraries and operating systems also have APIs that never use HTTP. Treating HTTP as a programming language: it is a message format and a set of rules, not code.

## Safety

This lesson only reads text. Throughout the guide, every request goes to the local Practice API on the loopback address 127.0.0.1 with fictional data; you never need a real account, token or third-party service.

## Guided activity

Write down, in your own words, the five parts of the response above: status line, headers, empty line, body and the JSON fields. Then name two programs you use every day that probably talk to a web API.

## Summary

HTTP is a stateless request–response protocol; a web API is a contract published over HTTP with URLs, methods, status codes and data formats.

## Navigation

[Guide](../../../README.md) · [Next: Clients, Servers and the Request–Response Cycle](../clients-and-servers/README.md)
