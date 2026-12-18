# HTTPS and Certificates

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain what HTTPS protects and why certificate verification must stay on

## Prerequisites

[OAuth 2.0 and OpenID Connect Concepts](../oauth-oidc-overview/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data and an unused rate limit. Every credential in this module is a published practice example that works only against this local server; never reuse one anywhere else.

## Concepts

HTTPS is HTTP inside a TLS connection. TLS gives three guarantees: confidentiality (others on the network cannot read the messages), integrity (they cannot change them unnoticed) and server authentication (the certificate proves the client reached the name it asked for).

```text
1. DNS finds the server address.
2. TCP connects to port 443.
3. TLS handshake: the server sends its certificate chain;
   the client checks the name, the dates and a trusted issuer;
   both agree on keys.
4. HTTP messages travel encrypted inside the TLS connection.
```

A certificate binds a host name to a public key and is signed by a certificate authority the client already trusts. Clients reject a certificate whose name does not match, whose dates are not valid or whose chain does not reach a trusted root. TLS hides the content and the path of a request, but not the host name the client connects to or the size and timing of the traffic.

## Examples

The Practice API speaks plain HTTP on 127.0.0.1, which never leaves your machine. Compare its response with what you would see over HTTPS: run curl with -v against any HTTPS site you trust, and the extra lines starting with an asterisk show the TLS version, the certificate subject and its issuer. That second command is not part of the checked examples.

```bash
curl -i http://127.0.0.1:8080/health
```

## Expected results

The local request works without TLS:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.6.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 36
Cache-Control: no-store

{"apiVersion":"0.6.0","status":"ok"}
```

Over HTTPS, the same HTTP lines appear only after the handshake lines, and curl stops with an error if the certificate cannot be verified.

## Common errors

Turning off certificate checks with -k or a library option to make an error go away. Sending credentials to http URLs outside your own machine. Thinking HTTPS makes a server trustworthy; it only proves which server you reached. Letting certificates expire unnoticed.

## Safety

Never disable certificate verification in real code, even temporarily; fix the trust store or the host name instead. Plain HTTP is acceptable here only because the Practice API listens on the loopback address.

## Guided activity

Open a site you use in a browser, view its certificate and note the subject name, the issuer and the expiry date. Then explain which of the three TLS guarantees would be lost if a client accepted any certificate.

## Summary

HTTPS wraps HTTP in TLS for confidentiality, integrity and server authentication; certificates bind names to keys through trusted authorities, and certificate checks must stay on.

## Navigation

[Guide](../../../README.md) · [Previous: OAuth 2.0 and OpenID Connect Concepts](../oauth-oidc-overview/README.md) · [Next: Cross-Origin Resource Sharing (CORS)](../cors/README.md)
