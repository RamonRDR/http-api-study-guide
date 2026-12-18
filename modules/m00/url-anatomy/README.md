# Anatomy of a URL

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Identify the scheme, host, port, path, query and fragment of a URL

## Prerequisites

[Clients, Servers and the Request–Response Cycle](../clients-and-servers/README.md).

## Concepts

A URL (Uniform Resource Locator) tells a client where a resource lives and how to reach it. Its parts, in order, are the scheme (http or https), the host (a name or an IP address), an optional port, the path, an optional query that starts with ? and an optional fragment that starts with #.

When the port is omitted, the scheme decides it: 80 for http and 443 for https. The query is a list of name=value pairs separated by &. The fragment never leaves the client: browsers use it to jump inside a page, and it is not sent in the request.

Some characters have special meaning in a URL. Spaces and reserved characters inside a value are percent-encoded, so a space becomes %20.

## Examples

A URL for the Practice API, with every part present:

```text
http://127.0.0.1:8080/products/1?view=summary#price
```

## Expected results

Scheme `http`, host `127.0.0.1`, port `8080`, path `/products/1`, query `view=summary` and fragment `price`. The request line that curl sends for this URL is GET /products/1?view=summary HTTP/1.1, with the header Host: 127.0.0.1:8080; the fragment is not part of it.

## Common errors

Forgetting the scheme, so a tool cannot tell how to connect. Writing a port that does not match the server. Adding spaces or unencoded special characters in a query value. Expecting the server to see the fragment.

## Safety

Read a URL before you open it: the host decides which computer receives your request. In this guide the host is always 127.0.0.1 or localhost, your own computer.

## Guided activity

Split the URL http://localhost:8080/products?category=tools into its parts. Which parts are missing, and which port would be used if :8080 were removed?

## Summary

A URL is scheme, host, optional port, path, optional query and optional fragment; the fragment stays in the client.

## Navigation

[Guide](../../../README.md) · [Previous: Clients, Servers and the Request–Response Cycle](../clients-and-servers/README.md) · [Next: DNS, TCP and TLS at a Glance](../dns-tcp-tls-overview/README.md)
