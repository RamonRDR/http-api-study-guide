# Versioning and Evolution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Classify breaking changes and choose a versioning and deprecation strategy

## Prerequisites

[Designing Consistent Errors](../error-design/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data. Quote URLs that contain ? or & so the shell passes them unchanged.

## Concepts

An API is a contract: once clients depend on it, changing it can break them. Additive changes are usually safe; removing, renaming or changing the meaning of anything is breaking. Clients should ignore unknown fields so that additions stay safe.

```text
Change                                     Breaking?
add an optional field to a response        no
add a new resource or query parameter      no
add a new error status for invalid input   usually no
remove or rename a field                   yes
change a field's type or meaning           yes
make an optional request field required    yes
```

Common strategies are a version in the path (/v2/products), a version in a header or media type, or careful evolution without versions. Announce breaking changes early; the Deprecation and Sunset headers (RFC 9745 and RFC 8594) tell clients when a resource will stop working. This Practice API grew from 0.1.0 to 0.5.0 only by additions and reports its version in /health.

## Examples

Read the version the server reports, then a product that has kept the same shape since 0.1.0. On Windows, type curl.exe, use double quotes around URLs and send JSON bodies from a file, as in the POST lesson.

```bash
curl -i http://127.0.0.1:8080/health
curl -i http://127.0.0.1:8080/products/1
```

## Expected results

The health check returns `{"apiVersion":"0.5.0","status":"ok"}`, and product 1 returns `{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"}`: the same fields every earlier lesson showed.

## Common errors

Bumping the version for every additive change. Making breaking changes without a new version or a deprecation period. Clients that fail on unknown fields. Keeping old versions forever without a sunset date.

## Safety

Old versions still need security fixes for as long as they run; a sunset date limits how many versions you must protect.

## Guided activity

Classify five changes to the products resource as breaking or not: add a weightGrams field, rename name to title, allow sort=category, make quantity optional on POST, return 422 instead of 400 for a bad limit. Justify each.

## Summary

Evolve APIs by addition, treat removals and renames as breaking, version deliberately and announce deprecations with dates.

## Navigation

[Guide](../../../README.md) · [Previous: Designing Consistent Errors](../error-design/README.md) · [Next: Idempotency Keys and Safe Retries](../idempotency-keys/README.md)
