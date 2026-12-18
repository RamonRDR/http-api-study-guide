# Resources and URI Design

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Model resources and collections with consistent, predictable URIs

## Prerequisites

[REST Principles and Constraints](../rest-principles/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data. Quote URLs that contain ? or & so the shell passes them unchanged.

## Concepts

A resource is anything worth naming: a product, the collection of products, a schema. Name resources with nouns, use plural collection names, put an item's identifier in the path and leave verbs to the HTTP method. Query parameters refine a collection; they do not name a different resource.

Keep URIs predictable and stable: lowercase, hyphens between words, no file extensions and one canonical form. This API treats /products/ with a trailing slash as a different, unknown path.

## Examples

Read the collection, one item and a filtered view, then two URIs that are not resources here. On Windows, type curl.exe, use double quotes around URLs and send JSON bodies from a file, as in the POST lesson.

```bash
curl -i http://127.0.0.1:8080/products
curl -i http://127.0.0.1:8080/products/3
curl -i 'http://127.0.0.1:8080/products?category=storage'
curl -i http://127.0.0.1:8080/products/
curl -i http://127.0.0.1:8080/product/3
```

The resources of this API:

```text
/products               collection of products
/products/3             one product, identified by id
/products?category=x    the same collection, filtered
/schemas/product        a related resource: the product schema
/product/3, /products/  not resources here: 404
```

## Expected results

The first three requests return 200 with the six products, product 3 and the two storage products. The last two return HTTP/1.1 404 Not Found with `{"detail":"No resource matches this path.","status":404,"title":"Not Found","type":"about:blank"}`.

## Common errors

Verbs in paths, such as /createProduct. Mixing singular and plural. Exposing database table names or internal ids that may change. Treating /products and /products/ as interchangeable without redirecting one to the other.

## Safety

Identifiers in URIs end up in logs and browser history; never put secrets or personal data in a path or query string.

## Guided activity

Design URIs for fictional suppliers and their price lists, including one supplier, all price lists of a supplier and price lists filtered by currency. Explain each choice.

## Summary

URIs name resources with nouns and stable identifiers; methods carry the action and query parameters refine collections.

## Navigation

[Guide](../../../README.md) · [Previous: REST Principles and Constraints](../rest-principles/README.md) · [Next: Mapping Operations to Methods](../crud-mapping/README.md)
