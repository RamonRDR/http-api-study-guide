# HTTP Message Inspector: reference solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## How to use this page

Finish your own exchanges.md first. This is one complete answer, not the only one: compare the facts and the reasons, not the wording.

The Date header is left out of the blocks below because it changes on every run.

## Exchange 1: GET with a body

```bash
curl -i http://127.0.0.1:8080/products/3
```

```http
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.8.0
Content-Type: application/json
Content-Length: 104
Cache-Control: no-store

{"category":"storage","id":3,"name":"Storage box small","priceCents":890,"quantity":300,"sku":"STO-001"}
```

- HTTP/1.1 200 OK: the status line, with the protocol version, the code and its short text. The request worked.
- Server and Date: which program answered, and when. They change between environments and are not part of the contract.
- Content-Type: the body is JSON.
- Content-Length: the body has 104 bytes, so the client knows where it ends.
- Cache-Control: no-store means that no cache may keep this response.
- The empty line ends the headers. The body follows.

## Exchange 2: HEAD

```bash
curl -I http://127.0.0.1:8080/products/6
```

```http
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.8.0
Content-Type: application/json
Content-Length: 96
Cache-Control: no-store
```

HEAD asks for the same headers as GET, without the body. Content-Length: 96 is the size that the GET body would have, not the size of what was sent. That is why the header is present and nothing follows the empty line. The other headers mean the same as in exchange 1.

## Exchange 3: OPTIONS

```bash
curl -i -X OPTIONS http://127.0.0.1:8080/products
```

```http
HTTP/1.1 204 No Content
Server: InventoryPracticeAPI/0.8.0
Cache-Control: no-store
Allow: GET, HEAD, POST, OPTIONS
```

- 204 No Content: the request worked and there is no body, so there is no Content-Type or Content-Length.
- Allow: the methods that this resource supports. A client learns that it can list and create here, but cannot send DELETE to the whole collection.

## Exchange 4: redirect

```bash
curl -i http://127.0.0.1:8080/lab/status/301
```

```http
HTTP/1.1 301 Moved Permanently
Server: InventoryPracticeAPI/0.8.0
Content-Length: 0
Cache-Control: no-store
Location: /products
```

- 301 Moved Permanently: the resource has a new address, and the change is permanent.
- Location: the new address. It is relative, so the client joins it to the current host and sends a second request to http://127.0.0.1:8080/products. curl does this only with -L.
- Content-Length: 0 says that no body follows.

## Exchange 5: revalidation

```bash
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

```http
HTTP/1.1 304 Not Modified
Server: InventoryPracticeAPI/0.8.0
Cache-Control: public, max-age=300
ETag: "catalog-v1"
Last-Modified: Tue, 01 Dec 2026 09:00:00 GMT
```

- 304 Not Modified: the copy that the client already has is still good, so sending the body again would be a waste.
- The request header If-None-Match made this possible: it carried the ETag of the stored copy, and the server found the same value.
- Cache-Control: any cache may keep the copy and use it for 300 seconds without asking again.
- ETag and Last-Modified: the version of the resource and the date of its last change.

## The request that curl sent

Run curl -v http://127.0.0.1:8080/products/3 and read the lines that start with the greater-than sign. The curl version in User-Agent will be yours.

```http
> GET /products/3 HTTP/1.1
> Host: 127.0.0.1:8080
> User-Agent: curl/8.5.0
> Accept: */*
>
```

- GET /products/3 HTTP/1.1: the request line, with the method, the path and the protocol version.
- Host: the server and port that the request is for. HTTP/1.1 requires it.
- User-Agent: the client program and its version.
- Accept: the client takes any media type.
- The last line is empty: it ends the headers, and this GET has no body.

## Other good answers

Your own words are better than these. A good answer explains every line, says for each exchange whether a body follows and why, and connects the HEAD, the 301 and the 304 to the header that explains them.

## Navigation

[Back to the project](../README.md)
