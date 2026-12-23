# API Review & Versioning Plan

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Review an API design and write a versioning and deprecation plan

## Prerequisites

[Versioning and Evolution](../../modules/m04/versioning/README.md) and [Contract Testing and Mocks](../../modules/m07/contract-testing/README.md).

Start a fresh Practice API (python practice-api/inventory_api.py) before the validation: the commands assume the original data and unused counters, and run in the order shown. On Windows, type curl.exe; the commands are written for bash, so use Git Bash or WSL with Windows PowerShell 5.1.

## Scenario

Product management wants to rename priceCents to price with a currency and to add a warehouse field to products. Before anyone changes code, you will review the current API as a senior reviewer and write the versioning and deprecation plan that lets existing clients keep working.

## Instructions

Download the contract and read it with the live responses from the other validation commands. List what the API does well and at least five concrete review findings, each with severity and a suggested change: naming, errors, pagination, caching and documentation are all fair game.

Classify each requested change as compatible (adding an optional field) or breaking (renaming or retyping a field). For the breaking change, write a plan: the new version and how clients select it, the period during which both shapes are served, how clients are told (Deprecation and Sunset headers, changelog, contract), and how contract tests protect the old version until it is removed.

Write the plan as review.md with a timeline table and a checklist for the release.

## Expected results

Four answers you can cite in the review:

```text
Step   Status   Media type
1      200      application/json
2      200      application/json
3      200      application/json
4      404      application/problem+json
```

The health check reports `{"apiVersion":"0.8.0","status":"ok"}`, the version clients can log. Product 1 is `{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"}`, the shape a rename of priceCents would break. Errors use problem details, as in `{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}`.

## Validation

Run these commands and compare each status and media type with the table in Expected results. Any difference means your notes or your environment need a second look; restart the server and run them again from the top.

```bash
curl -s -o openapi.json http://127.0.0.1:8080/openapi.json
curl -i http://127.0.0.1:8080/health
curl -i http://127.0.0.1:8080/products/1
curl -i http://127.0.0.1:8080/products/999
```

When you finish, compare your work with the [reference solution](solution/README.md).

## Rubric

Score each criterion as 0 (missing), 1 (partial) or 2 (complete); 8 or more out of 10 passes.

- At least five findings, each with evidence from the contract or a response, severity and a suggested change.
- Compatible and breaking changes are told apart correctly.
- The versioning plan names how clients select a version and how long both versions run.
- Deprecation is communicated through headers, the changelog and the contract, with dates.
- Contract tests are part of the plan for both versions until removal.

## Safety

Work only against the local Practice API on 127.0.0.1 with its fictional data. Do not point these commands at real services, and do not paste real credentials into your notes.

## Navigation

[Guide](../../README.md) · [Previous: Resilient Integration](../resilient-integration/README.md)
