# GraphQL, gRPC and WebSockets Compared

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare REST with GraphQL, gRPC and WebSockets and choose by use case

## Prerequisites

[Contract Testing and Mocks](../contract-testing/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data and unused counters. Quote URLs that contain ? or & so the shell passes them unchanged.

## Concepts

REST over HTTP is not the only way to build an API. GraphQL exposes one endpoint where the client sends a query naming exactly the fields it wants. gRPC defines services and messages in Protocol Buffers and calls them over HTTP/2 with compact binary messages. WebSockets upgrade an HTTP connection into a long-lived channel where both sides send messages whenever they like.

```text
Style       Transport and format            Good for
REST        HTTP methods on resources, JSON  public APIs, caching, simple tooling
GraphQL     one POST endpoint, a query       clients choosing exactly the fields they need
gRPC        HTTP/2, Protocol Buffers         fast typed calls between internal services
WebSockets  one long-lived two-way channel   live updates: chat, dashboards, games
```

Each choice trades something. GraphQL avoids over- and under-fetching but makes HTTP caching and rate limiting harder, because everything is a POST to one URL. gRPC is fast and strictly typed but needs generated clients and is awkward in browsers. WebSockets push data instantly but keep a connection open per client and bypass the request-response tools you learned. Many systems combine them: REST for public resources, gRPC inside, WebSockets or server-sent events for live updates.

## Examples

With REST, a page that shows names and quantities fetches whole products, possibly in several requests:

```bash
curl -s 'http://127.0.0.1:8080/products?limit=2'
curl -s http://127.0.0.1:8080/products/1
```

A GraphQL client would send one query naming only the fields it needs, and a gRPC service declares the call in a .proto file. These are illustrations only; the Practice API speaks REST:

```text
query {
  product(id: 1) { name quantity }
}
```

```text
service Inventory {
  rpc GetProduct (GetProductRequest) returns (Product);
}
message GetProductRequest { int32 id = 1; }
```

## Expected results

The page request returns two full products with paging data, and the single product returns `{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"}`: the page needed only name and quantity, so most fields travelled for nothing. A GraphQL server would answer the query above with data.product holding just name and quantity.

## Common errors

Choosing a style because it is fashionable instead of by client needs. Assuming GraphQL removes the need for authorization per field. Using WebSockets for data that changes once an hour. Exposing gRPC directly to browsers without a gateway.

## Safety

Every style needs the same protections: authentication, authorization on each field or call, input validation, limits on query depth and message size, and timeouts. A flexible query language makes expensive requests easy to send, so limit them.

## Guided activity

For each scenario choose REST, GraphQL, gRPC or WebSockets and justify it in two sentences: a public product catalog, a mobile app screen that combines products, stock and reviews, a stock service called thousands of times per second by other services, and a warehouse dashboard showing stock changes live.

## Summary

REST, GraphQL, gRPC and WebSockets solve different problems; choose by clients, data shape, performance and real-time needs, and keep security and limits in every style.

## Navigation

[Guide](../../../README.md) · [Previous: Contract Testing and Mocks](../contract-testing/README.md)
