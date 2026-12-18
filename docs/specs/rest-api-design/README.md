# Sprint 06 · REST & API Design

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the nine M04 lessons (27 Markdown documents) and the Inventory Practice API 0.5.0. The API adds sorting and inclusive price-range filters to `/products`, offset and cursor pagination with a `next` link and a `Link` header, and an optional `Idempotency-Key` on `POST /products` that replays a successful creation instead of repeating it. The M00 to M03 lessons are updated to the new version string. Products, the dataset, stable IDs, prerequisites, the Standard inventory and the 53 remaining planned entries are unchanged. This pull request is stacked on Sprint 05.

## Evidence scope

Contract cases 0.5.0 (74 cases, run in order on a fresh server) cover sorting, filters, both pagination styles, invalid parameters and cursors, and idempotent creation, replay and mismatch, with `urllib` and curl. The M04 smoke runs each lesson's published curl commands in order on a freshly started server, with `urllib` and curl, including the cursor printed in the lessons. Tests require every curl request in M04 code fences, in all three languages, to be one of those requests, and every JSON body, `Content-Length`, `Link`, `Location` and `Idempotent-Replayed` header shown to match. Unit tests walk every sort order page by page with both styles and check that a cursor still continues correctly after a delete, while an offset can skip an item. Lesson Markdown is never executed. Design guidance on versioning, naming and errors is explanatory and is not checked against other APIs; idempotency keys live only in server memory, and other shells and clients remain unverified.

## Acceptance criteria

- [ ] AC-06.01 · Sprint 05 state recorded and governance unchanged
- [ ] AC-06.02 · Trilingual specification and evidence scope
- [ ] AC-06.03 · Practice API 0.5.0 sorting, filters, pagination, idempotency keys and contract cases
- [ ] AC-06.04 · Exactly nine M04 lessons, 27 localized files
- [ ] AC-06.05 · Controlled lesson structure and navigation validated
- [ ] AC-06.06 · 93 IDs, paths and dependencies preserved; 53 entries planned
- [ ] AC-06.07 · Published commands, results, cursors and headers match fixed per-lesson checks
- [ ] AC-06.08 · Loopback-only practice with fictional data and no credentials
- [ ] AC-06.09 · Regression tests for traversal, cursor stability, parameter validation and replay
- [ ] AC-06.10 · Three runners pass with actual logs
- [ ] AC-06.11 · Codex Review on exact HEAD and independent audit
- [ ] AC-06.12 · Authorized squash and post-merge closure
