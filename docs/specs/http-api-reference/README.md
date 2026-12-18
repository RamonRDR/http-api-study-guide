# Sprint 11 · HTTP & API Reference

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the twelve M09 reference categories (36 Markdown documents) with 100 entries: Methods (9), Status Codes (12), Request Headers (10), Response Headers (10), Media Types (6), Authentication Schemes (8), Caching Directives (8), CORS Headers (6), curl Options (12), URLs and Query Parameters (6), Error Formats and Problem Details (5) and OpenAPI Elements (8). Each entry gives its intent, its syntax, its effect and how clients differ (curl, PowerShell, Python urllib and browsers), and most add an example on the Practice API with its status. `reference/catalog.json` is the single source; `scripts/reference.py` renders the pages, and the curriculum validator requires every published page to equal its rendering. The Inventory Practice API stays at 0.8.0 and no published lesson or project changes. Products, the dataset, stable IDs, prerequisites, the Standard inventory and the 8 remaining planned entries are unchanged.

## Evidence scope

The catalog checker requires the categories and entry counts of the manifest, unique entry names, one-line syntax, plain prose in all three languages (no Markdown or HTML markup and no character references) and examples that are single curl commands reaching only `http://127.0.0.1:8080/`; a file an example uploads is declared in the catalog and the page shows how to create it. The M09 smoke requires every example to be a command the lessons or projects already check, with the same status, and runs it with `urllib` and curl on its own freshly started server against that lesson's expected response. Tests reject an edited page, a missing catalog, duplicate keys, unsafe prose, foreign URLs and examples that are not checked cases. The intent, effect and client-difference text is reviewed by people, not executed; behaviour of PowerShell, browsers and other clients described there remains unverified. TRACE and CONNECT have no example: the Practice API answers them with the standard library's HTML 501 page, not problem+json.

## Acceptance criteria

- [ ] AC-11.01 · Sprint 10 state recorded and governance unchanged
- [ ] AC-11.02 · Trilingual specification and evidence scope
- [ ] AC-11.03 · Single catalog source with generated pages enforced by the curriculum validator
- [ ] AC-11.04 · Exactly twelve M09 categories, 36 localized files, 100 entries matching the targets
- [ ] AC-11.05 · Intent, syntax, effect and client differences in every entry and language
- [ ] AC-11.06 · 93 IDs, paths and dependencies preserved; 8 entries planned
- [ ] AC-11.07 · Every example is a checked lesson command with the same status and passes on a fresh server
- [ ] AC-11.08 · Loopback-only examples with fictional data and published practice credentials
- [ ] AC-11.09 · Regression tests for the catalog checker, the generator and the M09 smoke
- [ ] AC-11.10 · Three runners pass with actual logs
- [ ] AC-11.11 · Codex Review on exact HEAD and independent audit
- [ ] AC-11.12 · Authorized squash and post-merge closure
