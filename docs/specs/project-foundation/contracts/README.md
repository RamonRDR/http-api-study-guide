# Preliminary foundation contracts

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Status: 0.1.0 proposed in Sprint 01D; accepted only after its authorized squash. No active integration.

## 1. Curriculum manifest
Canonical planned inventory: [manifest](../../../../curriculum/manifest.json) and [schema](../../../../schemas/curriculum-manifest.schema.json). Module IDs M00–M10, stable entry IDs `mNN.semantic-slug`, explicit one-based orders. IDs are independent of translated titles; changing an ID requires a reviewed migration. Entry order is navigation order; inside a lesson module each lesson depends on the previous one, and the first lesson of a module names its cross-module prerequisite. Module prerequisites only point to earlier modules; entry prerequisites only point to earlier entries, so cycles are impossible. Titles and objectives require en, pt-BR and es with the same number of objectives. Difficulty (foundational, intermediate, advanced, mixed) and recommended seniority (junior, mid-level, senior, all) are independent fields. 11 modules, 93 entries: 65 lessons (M00–M07), 8 projects (M08), 12 reference categories (M09), 8 assessment entries (M10). Guide status is planned with zero published entries, in-progress with some, published with all; entry status is planned or published. Planned paths are reserved and must stay absent; a published entry requires its three tracked, nonempty files, and a published lesson the controlled lesson structure (title, locale row, ten localized sections, objectives matching the manifest and one navigation row) that the validator already enforces.

## 2. Localization
One semantic entry, three reserved paths; locales and client variants do not multiply counts. English is canonical for identifiers, not a substitute for translated content. Paths are canonical relative POSIX paths; case-insensitive collisions, file/directory conflicts and Windows reserved device names are rejected. No private Drive links in public files.

## 3. HTTP & API reference
12 reference categories with a planning budget of 100 logical entries (methods 9, status codes 12, request headers 10, response headers 10, media types 6, authentication 8, caching 8, CORS 6, curl options 12, URLs and queries 6, problem details 5, OpenAPI 8). Concrete entry IDs, fields and client variants are deferred to Sprint 11.

## 4. Assessment
Standard inventory: quizzes 12/12/12, challenges 4/4/4, technical questions 8/8/8, projects 3/3/2, mocks 1/1/1 of 30/45/60 minutes, ordered Junior/Mid-level/Senior. 75 assessment records plus eight projects, distinct from the eight assessment navigation entries. Challenges will be checked by deterministic comparison of status, selected headers and JSON bodies against the Practice API. Banks and rubrics are future deliverables.

## 5. Inventory Practice API
[Server](../../../../practice-api/inventory_api.py) 0.2.0 with the [fictional dataset](../../../../practice-api/data/inventory.json) 0.1.0: Python 3.12 standard library, listens on `127.0.0.1` only (default port 8080, `--port` to change), copies the data on every start so nothing persists. Resources: `/health` (`GET`, `HEAD`, `OPTIONS`); `/products` (`GET` and `HEAD` with optional `category` and `q` parameters, each at most once; `POST` with `application/json`, 201 and `Location`; `OPTIONS`); `/products/{id}` (`GET`, `HEAD`, `PUT` with a complete document, `PATCH` with `application/merge-patch+json` or `application/json`, `DELETE` with 204, `OPTIONS`). Product documents have exactly `sku` (three capital letters, a hyphen, three digits; unique), `name` (1–80 characters), `category` (a dataset category), `priceCents` and `quantity` (integers from 0 to 100000000); ids are assigned by the server and never reused while it runs. Errors use `application/problem+json`: 400 invalid JSON (including duplicate keys or non-standard constants), invalid framing or repeated parameters; 404; 405 with `Allow`; 409 duplicate SKU; 411 chunked body; 413 body over 1 MiB; 415 media type; 422 validation, reporting the first problem. Framing errors close the connection with `Connection: close`. Every response has `Cache-Control: no-store`; 204 responses carry no `Content-Type` or `Content-Length`. The [fixed contract cases](../../../../tests/fixtures/practice-api/contract-cases.json) 0.2.0 are checked with `urllib` and curl. Later sprints extend the contract (pagination, authentication, caching) through reviewed version bumps.

## 6. Compatibility
curl is the primary client (`curl.exe` on Windows); smoke evidence records OS, Python and curl versions. CI runs on Ubuntu, Windows and macOS; other clients, versions and platforms stay unverified until there is evidence.

## 7. Runtime boundaries
Local practice with fictional data and example tokens only; no third-party APIs, real credentials, administrator rights, paid service, Docker, framework, server-side learner code, simulator, AI grader or interviewer. Maintainer validators use the Python standard library only; the schema evaluator implements a documented keyword subset and fails closed on unknown keywords.

## 8. Learning Hub integration
Independent trusted consumer, versioned contract and exact approved pin and lock; reject invalid IDs, duplicate JSON keys, unsafe paths, symlinks/submodules, missing/extra/changed content, unsupported versions and broken references. Never execute snapshot code; keep the last accepted pin and test rollback. Finalized in Sprint 15; no registry, other guide, website or release changes here.

## Verification
CI adds the curriculum contract and the Practice API contract cases on the three runners. Negative fixtures are synthetic mutations, not curriculum. Review on exact HEAD, separate audit, explicit squash authorization and post-merge verification.
