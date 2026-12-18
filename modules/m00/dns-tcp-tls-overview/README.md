# DNS, TCP and TLS at a Glance

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Outline how name resolution, a TCP connection and TLS precede an HTTP request

## Prerequisites

[Anatomy of a URL](../url-anatomy/README.md).

## Concepts

Before the first byte of HTTP, three things happen. DNS (Domain Name System) turns a host name such as api.example.com into an IP address; an IP address such as 127.0.0.1 needs no lookup, and localhost is resolved locally by your operating system.

TCP (Transmission Control Protocol) then opens a reliable connection to that address and port. HTTP/1.1 messages travel over this connection in order and without loss.

With https, TLS (Transport Layer Security) runs on top of TCP before any HTTP is sent: the client checks the server certificate and both sides agree on encryption keys. Plain http skips TLS, so anyone on the path could read the messages; that is acceptable only on the loopback address of your own computer.

## Examples

The first lines of a verbose curl transcript against the Practice API show the TCP step; there is no DNS lookup because the host is an IP address, and no TLS because the scheme is http:

```text
*   Trying 127.0.0.1:8080...
* Connected to 127.0.0.1 (127.0.0.1) port 8080
> GET /health HTTP/1.1
> Host: 127.0.0.1:8080
```

## Expected results

Trying 127.0.0.1:8080 is the TCP connection attempt, Connected confirms it, and the lines that start with the greater-than sign are the HTTP request. Against an https URL, extra lines about the TLS handshake and the certificate would appear between Connected and the request.

## Common errors

Blaming the API for a DNS failure such as Could not resolve host: the name lookup failed before HTTP started. Reading Connection refused as an HTTP error: nothing was listening on that port. Disabling certificate checks with -k to silence a TLS error instead of fixing the cause.

## Safety

The Practice API uses plain http only because it never leaves 127.0.0.1. Real APIs must use https; never send credentials over plain http to another computer, and never turn off certificate verification outside a disposable test.

## Guided activity

For the URL https://api.example.com/products, list the steps DNS, TCP, TLS and HTTP in order, and write which port TCP would use. Then explain why http://127.0.0.1:8080/health needs only TCP and HTTP.

## Summary

DNS finds the address, TCP opens the connection, TLS protects it for https, and only then does HTTP send the request.

## Navigation

[Guide](../../../README.md) · [Previous: Anatomy of a URL](../url-anatomy/README.md) · [Next: Installing and Checking curl](../installing-curl/README.md)
