# Representations and Field Naming

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Design consistent JSON representations, identifiers and field names

## Prerequisites

[Mapping Operations to Methods](../crud-mapping/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data. Quote URLs that contain ? or & so the shell passes them unchanged.

## Concepts

A representation is the document a client receives or sends for a resource. Pick one naming style and keep it everywhere; this API uses camelCase, such as priceCents. Put units in names or types (priceCents, not price), keep identifiers opaque and stable, and use the same field for the same meaning in every resource.

Wrap collections in an object, such as items and count, instead of a bare array: the envelope can later gain fields such as total or next without breaking clients. Keep representations of the same resource identical wherever they appear, in lists and in single reads.

## Examples

Compare a single product, the same kind of product inside a list, and another resource. On Windows, type curl.exe, use double quotes around URLs and send JSON bodies from a file, as in the POST lesson.

```bash
curl -i http://127.0.0.1:8080/products/2
curl -i 'http://127.0.0.1:8080/products?q=box'
curl -i http://127.0.0.1:8080/health
```

## Expected results

Product 2 returns `{"category":"cables","id":2,"name":"HDMI cable 2 m","priceCents":2450,"quantity":45,"sku":"CBL-002"}`. The list returns the same fields for each item inside an envelope with items and count, and /health returns `{"apiVersion":"0.6.0","status":"ok"}`.

## Common errors

Mixing camelCase and snake_case. Returning a bare top-level array. Encoding money as floats or without a unit. Returning different fields for the same resource in different endpoints. Exposing internal fields such as database row versions by accident.

## Safety

Design representations to include only what clients need; extra internal fields are a common source of data leaks.

## Guided activity

Write the JSON representation of a fictional supplier and of a list of suppliers in the style of this API. List three naming decisions and the reason for each.

## Summary

Consistent names, explicit units, stable identifiers and envelopes for collections make representations easy to use and to evolve.

## Navigation

[Guide](../../../README.md) · [Previous: Mapping Operations to Methods](../crud-mapping/README.md) · [Next: Pagination](../pagination/README.md)
