# API Review & Versioning Plan: reference solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## How to use this page

Finish your own review.md first. This is one complete answer, not the only one: compare the facts and the reasons, not the wording.

## What the API does well

- Prices are integers in cents, and the name says so: priceCents. There are no rounding errors.
- Every error uses problem details, so a client needs only one error parser.
- Pages have next in the body and in the Link header.
- POST accepts an Idempotency-Key, and /health reports the version.

## Findings

| Severity | Finding and evidence | Suggested change |
| --- | --- | --- |
| High | The contract declares no security scheme, but it allows POST, PUT, PATCH and DELETE on products. | Before any use outside this computer, add a security scheme and require a write scope. |
| High | PUT and PATCH on a product have no If-Match parameter. If two people edit at the same time, the last one erases the work of the first. | Send an ETag in GET and accept If-Match, as /lab/settings does. |
| Medium | GET /products without limit returns every product, and the size of the answer grows with the catalog. | Use a default limit in the next major version. |
| Medium | The same GET has two answer shapes, ProductList and ProductPage, so each client needs two paths in its code. | Always answer with ProductPage in the next major version. |
| Medium | Product has additionalProperties set to false. A client that validates answers with this schema fails when a new field appears. | Keep the rule for request bodies, but remove it from answers, and tell clients to ignore unknown fields. |
| Low | The errors observed use type about:blank. A client cannot tell two 422 errors apart without reading detail. | Publish one type URI for each problem that clients must handle. |
| Low | A product answers with Cache-Control: no-store, so each read downloads it again. | Use no-cache with an ETag, so the client can revalidate and receive a 304. |

## Compatible or breaking

| Change | Class | Reason |
| --- | --- | --- |
| Add an optional field to Product | Compatible, with one condition | Clients that ignore unknown fields keep working. First relax additionalProperties and warn those who validate with the current schema. |
| Rename priceCents to unitPriceCents | Breaking | Clients that read priceCents stop finding the price. |
| Change priceCents from an integer to a text such as 12.90 | Breaking | The type and the meaning change, and calculations fail. |

## Versioning plan

The plan covers the rename of priceCents to unitPriceCents. The current paths, such as /products, are version 1 and do not change. Version 2 is served at /v2/products, so a client chooses the version by the path. Both versions read and write the same data for six months. The dates are an example.

| Date | Step | What clients see |
| --- | --- | --- |
| 2027-02-01 | Publish version 2 and its contract | Both versions work. The changelog shows the new name and a migration example. |
| 2027-03-01 | Deprecate version 1 | Version 1 answers with the Deprecation and Sunset headers, and its operations are marked as deprecated in the contract. |
| 2027-06-01 | Contact the clients that still use version 1 | A direct message with the date and the change they need. |
| 2027-08-02 | Remove version 1 | Version 1 answers 410 Gone with a link to the migration notes. |

From 2027-03-01, version 1 sends these headers. Deprecation carries the date as seconds since 1970, and Sunset uses the usual HTTP date:

```http
Deprecation: @1803859200
Sunset: Mon, 02 Aug 2027 00:00:00 GMT
```

## Contract tests

- Keep one contract file for each version and run the checker against both in every change.
- Test that version 1 still has priceCents as an integer and that version 2 has unitPriceCents.
- Create a product in one version and read it in the other: the amount must be the same.
- Remove the version 1 tests only in the same change that removes version 1.

## Release checklist

- Contracts of both versions published and checked.
- Changelog and migration example published.
- Deprecation and Sunset tested on every version 1 path.
- Use of version 1 measured by client, without personal data.
- A person named to approve the removal, and a way back if a client is still using version 1.

## Other good answers

A version in a header or media type is also valid if you explain how the client chooses it. Other findings count when they have evidence from the contract or from a response. The plan needs dates, both versions running together, a warning to clients and tests for both.

## Navigation

[Back to the project](../README.md)
