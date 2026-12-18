# Contract Testing and Mocks

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Check responses against a contract and explain consumer-driven contracts and mocks

## Prerequisites

[Writing an OpenAPI Contract](../openapi-writing/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data and unused counters. Quote URLs that contain ? or & so the shell passes them unchanged.

## Concepts

A contract test sends real requests and checks that every response is documented: its status, its media type and its body against the schema. It finds drift, the slow divergence between what a document promises and what the code does, before clients do.

```text
Approach                    Who writes the expectations   Catches
provider contract test      the API team (OpenAPI)        the API breaking its published contract
consumer-driven contract    each client team              changes that break a specific client
mock / stub from contract   generated from the contract   lets clients work before the API exists
end-to-end test             anyone                        integration problems, slowly and late
```

Consumer-driven contracts turn it around: each client records the requests it makes and the fields it needs, and the provider runs those expectations in its own pipeline, so it learns which change would break which client. Mocks generated from a contract let a front end or a partner start work against fake but contract-shaped answers, as long as the contract is kept honest by tests like this one.

## Examples

The repository includes a small contract checker written with the Python standard library. It sends nine fixed requests that never change data, so it is safe to run at any time, and checks each answer against practice-api/openapi.json. Run the Python commands from the repository root; on Windows, type py if python is not found.

```bash
python practice-api/contract_check.py
```

Now simulate drift: copy practice-api/openapi.json to drifted.json, change the type of priceCents in the Product schema from integer to string, and check again. The curl command shows what the server really sends.

```bash
python practice-api/contract_check.py --contract drifted.json
curl -s http://127.0.0.1:8080/products/1
```

## Expected results

Against the real contract, everything documented passes and the settings resource, which the document does not describe, is skipped:

```text
PASS GET /health -> 200 application/json
PASS GET /products -> 200 application/json
PASS GET /products?limit=2 -> 200 application/json
PASS GET /products/1 -> 200 application/json
PASS GET /products/99 -> 404 application/problem+json
PASS GET /products?sort=price -> 400 application/problem+json
PASS POST /products -> 422 application/problem+json
SKIP GET /lab/settings: not in the contract
SKIP PUT /lab/settings: not in the contract
Checked 9 requests: 7 passed, 0 failed, 2 skipped.
```

Against the drifted copy, every response that contains a product fails, with the location of the problem, and the checker exits with code 1:

```text
PASS GET /health -> 200 application/json
FAIL GET /products -> 200: $: matches none of 2 oneOf schemas; closest: $.items[0].priceCents: expected string
FAIL GET /products?limit=2 -> 200: $: matches none of 2 oneOf schemas; closest: $.items[0].priceCents: expected string
FAIL GET /products/1 -> 200: $.priceCents: expected string
PASS GET /products/99 -> 404 application/problem+json
PASS GET /products?sort=price -> 400 application/problem+json
PASS POST /products -> 422 application/problem+json
SKIP GET /lab/settings: not in the contract
SKIP PUT /lab/settings: not in the contract
Checked 9 requests: 4 passed, 3 failed, 2 skipped.
```

curl confirms that the server sends priceCents as a number: `{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"}`. Here the contract drifted; in real projects it is usually the code, and the fix is a deliberate decision about which one is right.

## Common errors

Testing only status codes and never bodies. Running contract tests by hand instead of in CI. Letting mocks drift from the contract, so clients build against behaviour the API never had. Sending requests that change shared data from a contract test.

## Safety

Run contract tests against local or dedicated test environments with fictional data, never against production with real accounts. This checker refuses any server other than 127.0.0.1 or localhost.

## Guided activity

Make two more drifted copies: one that removes 404 from getProduct, and one that marks a new field color as required in Product. Predict the checker's output for each, run it, and compare. Then describe which consumer-driven expectation would have caught the color change first.

## Summary

Contract tests compare real responses with the documented status, media type and schema; run them automatically, treat failures as drift to resolve, and use consumer expectations and mocks to keep clients and providers aligned.

## Navigation

[Guide](../../../README.md) · [Previous: Writing an OpenAPI Contract](../openapi-writing/README.md) · [Next: GraphQL, gRPC and WebSockets Compared](../other-api-styles/README.md)
