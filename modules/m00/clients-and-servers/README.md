# Clients, Servers and the Request–Response Cycle

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Describe the roles of client and server and trace one request–response cycle

## Prerequisites

[What HTTP and APIs Are](../what-is-http-and-an-api/README.md).

## Concepts

The client starts every exchange: it opens a connection, sends one request and waits. The server listens on an address and port, reads the request, decides what to do and sends exactly one response. Browsers, curl and mobile apps are clients; the Inventory Practice API is a server.

One request–response cycle has four steps: the client connects, the client sends the request, the server processes it, and the server returns the response. With HTTP/1.1 the connection can stay open and carry the next cycle, but each request still gets its own response.

A server never sends a response that nobody asked for. If the client gets no status line at all, no HTTP response arrived: the server may not be running (connection refused), the network may have failed, or the server may have received and even processed the request but not answered before the client gave up. A missing response therefore does not prove that the request was not processed, which matters before you repeat a request that changes data.

## Examples

A health check is the smallest useful cycle. The client asks whether the service is up, and the server answers with a short JSON document:

```http
GET /health HTTP/1.1
Host: 127.0.0.1:8080

HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 36
Cache-Control: no-store

{"apiVersion":"0.5.0","status":"ok"}
```

## Expected results

The client sent one request (GET /health) and received one response with status 200 and the body `{"apiVersion":"0.5.0","status":"ok"}`. If the Practice API were stopped, curl would report that it failed to connect, and there would be no status line at all.

## Common errors

Expecting the server to push data without a request. Confusing a connection error (the server is not reachable) with an HTTP error status such as 404 (the server answered, but the resource does not exist). Assuming the client and the server must be on different computers: in this guide both run on your machine.

## Safety

Your computer plays both roles in this guide. The Practice API listens only on 127.0.0.1, so no other computer on your network can send it requests.

## Guided activity

Draw the four steps of the cycle above as boxes and arrows. Mark which steps happen on the client and which on the server, and where a connection error would stop the cycle.

## Summary

The client sends one request and the server returns one response; without a status line no HTTP response arrived, which does not prove the request was never processed.

## Navigation

[Guide](../../../README.md) · [Previous: What HTTP and APIs Are](../what-is-http-and-an-api/README.md) · [Next: Anatomy of a URL](../url-anatomy/README.md)
