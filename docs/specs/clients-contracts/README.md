# Sprint 09 · API Clients & Contracts

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the eight M07 lessons (24 Markdown documents) and the Inventory Practice API 0.8.0. The API serves its OpenAPI 3.1 document at `/openapi.json` (the file `practice-api/openapi.json`, describing `/health`, `/products` and `/products/{id}`), and `practice-api/contract_check.py` is a standard-library contract checker: it sends nine fixed read-only requests to a local server and checks each status, media type and JSON body against an OpenAPI document, reporting PASS, FAIL or SKIP. Every earlier resource is unchanged, so the M00 to M06 lessons only change their version string. Products, the dataset, stable IDs, prerequisites, the Standard inventory and the 28 remaining planned entries are unchanged.

## Evidence scope

Contract cases 0.8.0 (153 cases, run in order on a fresh server) add `/openapi.json` with `GET`, `HEAD`, `OPTIONS`, 405 and 406, with `urllib` and curl. The M07 smoke runs each lesson's published curl commands in order on a freshly started server, with `urllib` and curl; `-S`, `--fail`, `--json`, `-o` and `-w` are the options added to the reviewed subset (with `--fail`, an error status must end with curl exit code 22 and no body). The smoke also executes, each on a fresh server, the complete `urllib` client the Python lesson prints and the contract checker against the real document, the settings contract the writing lesson prints and a drifted copy, and requires their exit codes and output to equal the text the lessons show. Tests require every curl request in M07 code fences, in all three languages, to be one of those requests, every JSON body and `Content-Length` shown to match, the Python and JSON blocks and checker output shown to be the ones executed, PowerShell URLs to be checked paths, the document to keep the server's versions, product schema and methods, and every status the contract cases produce on its paths to be documented. Unit tests cover the checker's schema subset, references, operation and response lookup, the loopback-only base, drift detection, unreadable contracts and unreachable servers. Lesson Markdown is never executed. PowerShell commands, browser DevTools, GraphQL, gRPC, WebSockets, mock servers and consumer-driven contract tools are explained, not executed; other shells and clients remain unverified.

## Acceptance criteria

- [ ] AC-09.01 · Sprint 08 state recorded and governance unchanged
- [ ] AC-09.02 · Trilingual specification and evidence scope
- [ ] AC-09.03 · Practice API 0.8.0 OpenAPI document, contract checker and contract cases
- [ ] AC-09.04 · Exactly eight M07 lessons, 24 localized files
- [ ] AC-09.05 · Controlled lesson structure and navigation validated
- [ ] AC-09.06 · 93 IDs, paths and dependencies preserved; 28 entries planned
- [ ] AC-09.07 · Published commands, client code, contracts and checker output match fixed, executed checks
- [ ] AC-09.08 · Loopback-only practice with fictional data; the checker refuses non-local servers
- [ ] AC-09.09 · Regression tests for the schema subset, document drift, response lookup and checker errors
- [ ] AC-09.10 · Three runners pass with actual logs
- [ ] AC-09.11 · Codex Review on exact HEAD and independent audit
- [ ] AC-09.12 · Authorized squash and post-merge closure
