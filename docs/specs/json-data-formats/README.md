# Sprint 05 · JSON & Data Formats

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the seven M03 lessons (21 Markdown documents) and the Inventory Practice API 0.4.0. The API adds `Accept` negotiation on product and health reads (406), a UTF-8 rule for request charsets (415), the product JSON Schema at `/schemas/product` served as `application/schema+json`, and the practice resource `/lab/echo`, which reports how a JSON, URL-encoded or multipart body was parsed and changes no state. The M00, M01 and M02 lessons are updated to the new version string. Products, the dataset, stable IDs, prerequisites, the Standard inventory and the 62 remaining planned entries are unchanged. This pull request is stacked on Sprint 04.

## Evidence scope

Contract cases 0.4.0 (60 cases, run in order on a fresh server) cover every status the API returns, negotiation, the schema, the charset rule and every echo body type, with `urllib` and curl; for multipart, curl builds the body itself with `--form`, and `urllib` sends a fixed-boundary body. The M03 smoke runs each lesson's published curl commands in order on a freshly started server, with `urllib` and curl; `-F` with documented files and an explicit `type` is the only option added to the reviewed subset, and documented files may be stored in another encoding. `--data-urlencode` is translated by the parser, not run by curl itself, and the echo reports no length for forms because clients encode spaces differently. Tests require every curl request in M03 code fences, in all three languages, to be one of those requests, every JSON body, `Content-Length` and header shown to match, and the schema shown to equal the served schema. Lesson Markdown is never executed. Windows PowerShell quoting and the JavaScript precision example are documented, not executed; other shells and clients remain unverified.

## Acceptance criteria

- [ ] AC-05.01 · Sprint 04 state recorded and governance unchanged
- [ ] AC-05.02 · Trilingual specification and evidence scope
- [ ] AC-05.03 · Practice API 0.4.0 negotiation, charset rule, schema, echo and contract cases
- [ ] AC-05.04 · Exactly seven M03 lessons, 21 localized files
- [ ] AC-05.05 · Controlled lesson structure and navigation validated
- [ ] AC-05.06 · 93 IDs, paths and dependencies preserved; 62 entries planned
- [ ] AC-05.07 · Published commands, results and schema match fixed per-lesson checks
- [ ] AC-05.08 · Loopback-only practice with fictional data and no credentials
- [ ] AC-05.09 · Regression tests for negotiation, encodings, forms and multipart parsing
- [ ] AC-05.10 · Three runners pass with actual logs
- [ ] AC-05.11 · Codex Review on exact HEAD and independent audit
- [ ] AC-05.12 · Authorized squash and post-merge closure
