# Sprint 04 · Status Codes & Errors

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the seven M02 lessons (21 Markdown documents) and the Inventory Practice API 0.3.0. The API adds the practice resource `/lab/status/{code}` (`GET` and `HEAD`), which answers with one of 20 fixed status codes and changes no state: success codes with a small JSON body, redirects with `Location` and no body, errors with problem details, `WWW-Authenticate` on 401 and `Retry-After` on 429 and 503. Reason phrases are fixed, so every Python version sends the same status lines. The contract clients follow redirects only when a case asks for it. The M00 and M01 lessons are updated to the new version string. Products, the dataset, stable IDs, prerequisites, the Standard inventory and the 69 remaining planned entries are unchanged. This pull request is stacked on Sprint 03.

## Evidence scope

Contract cases 0.3.0 (42 cases, run in order on a fresh server) cover every status the API returns, including every simulated code, followed and unfollowed redirects and `HEAD` on a redirect, with `urllib` and curl. The M02 smoke runs each lesson's published curl commands in order on a freshly started server, with `urllib` and curl; `-L` is the only option added to the reviewed subset. Tests require every curl request in M02 code fences, in all three languages, to be one of those requests, and every JSON body, `Content-Length`, `Location`, `Retry-After` and `WWW-Authenticate` value shown to match. Lesson Markdown is never executed. The connection-refused example is described, not executed. Windows PowerShell quoting is documented, not executed; other shells and clients remain unverified.

## Acceptance criteria

- [ ] AC-04.01 · Sprint 03 state recorded and governance unchanged
- [ ] AC-04.02 · Trilingual specification and evidence scope
- [ ] AC-04.03 · Practice API 0.3.0 status lab, fixed reason phrases and contract cases
- [ ] AC-04.04 · Exactly seven M02 lessons, 21 localized files
- [ ] AC-04.05 · Controlled lesson structure and navigation validated
- [ ] AC-04.06 · 93 IDs, paths and dependencies preserved; 69 entries planned
- [ ] AC-04.07 · Published commands, results and headers match fixed per-lesson checks
- [ ] AC-04.08 · Loopback-only practice with fictional data and no credentials
- [ ] AC-04.09 · Regression tests for the lab resource and redirect handling
- [ ] AC-04.10 · Three runners pass with actual logs
- [ ] AC-04.11 · Codex Review on exact HEAD and independent audit
- [ ] AC-04.12 · Authorized squash and post-merge closure
