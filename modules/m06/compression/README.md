# Compression and Payload Size

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Negotiate compression and reduce payload size

## Prerequisites

[ETags and Conditional Requests](../conditional-requests/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data and unused counters. Quote URLs that contain ? or & so the shell passes them unchanged.

## Concepts

Text formats such as JSON compress well. The client lists the encodings it can decode in Accept-Encoding; the server may compress the body and says how in Content-Encoding. Because the same URL now has several representations, the server sends Vary: Accept-Encoding so caches do not hand a compressed body to a client that cannot read it.

```text
Content-Encoding   Notes
gzip               supported almost everywhere
br                 Brotli: smaller text, common in browsers and CDNs
zstd               fast, newer; check client support
identity           no compression (the default)
```

A server that compresses on the fly often does not know the final size in advance, so instead of Content-Length it sends the body in chunks with Transfer-Encoding: chunked. Compression costs CPU and helps little for small or already compressed bodies (images, archives). Payload size also shrinks by sending less: pagination, sparse field selection and leaving out unused fields.

## Examples

Request the stock report three ways: without asking for compression, with curl's --compressed option (curl sends Accept-Encoding and decompresses the answer for you), and refusing gzip explicitly with q=0. On Windows, type curl.exe and use double quotes around URLs and headers.

```bash
curl -i http://127.0.0.1:8080/lab/report
curl -i --compressed http://127.0.0.1:8080/lab/report
curl -i -H 'Accept-Encoding: gzip;q=0' http://127.0.0.1:8080/lab/report
```

## Expected results

The first and third responses are identical and uncompressed, with Content-Length and Vary; the JSON report follows these headers and is not repeated here:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 415
Cache-Control: no-store
Vary: Accept-Encoding
```

With --compressed the server sends gzip in chunks; curl prints the headers it received and then the decompressed body, the same 415-byte report:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Encoding: gzip
Transfer-Encoding: chunked
Cache-Control: no-store
Vary: Accept-Encoding
```

## Common errors

Sending Accept-Encoding: gzip by hand without --compressed and then printing binary data to the terminal. Forgetting Vary: Accept-Encoding, so a cache serves gzip to a client that did not ask for it. Compressing tiny responses or JPEG images. Measuring payload size before compression and drawing conclusions about the network.

## Safety

Compressing responses that mix secrets with text an attacker controls can leak the secret through the compressed size (the BREACH attack over HTTPS). Avoid compressing such responses or keep secrets out of them.

## Guided activity

Compare the two downloads with curl -s -o report.json -w '%{size_download}' and the same with --compressed added, and compute the saving in percent. Then list three ways to reduce the size of the /products listing without compression.

## Summary

Accept-Encoding and Content-Encoding negotiate compression, Vary: Accept-Encoding keeps caches correct, and smaller payloads also come from sending only the data the client needs.

## Navigation

[Guide](../../../README.md) · [Previous: ETags and Conditional Requests](../conditional-requests/README.md) · [Next: Timeouts](../timeouts/README.md)
