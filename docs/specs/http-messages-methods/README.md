# Sprint 03 · HTTP Messages & Methods

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the nine M01 lessons (27 Markdown documents) and the Inventory Practice API 0.2.0. The API adds `POST /products` (201 with `Location`), `PUT`, `PATCH` (JSON Merge Patch or JSON) and `DELETE` on `/products/{id}`, `OPTIONS` with `Allow` on every resource, and the `category` and `q` query parameters; it validates product documents (422), rejects duplicate SKUs (409), unsupported media types (415), invalid JSON including duplicate keys (400) and bad body framing (400, 411, 413 with the connection closed). State stays in memory and resets on every start; the dataset is unchanged. The M00 lessons are updated to the new version string. Stable IDs, prerequisites, the Standard inventory and the 76 remaining planned entries are unchanged. This pull request is stacked on Sprint 02.

## Evidence scope

Contract cases 0.2.0 (25 cases, run in order on a fresh server) cover every status the API returns, with `urllib` and curl. The M01 smoke runs each lesson's published curl commands in order on a freshly started server, as the lessons instruct, with `urllib` and curl. Commands are parsed by a reviewed subset of curl options (`-i`, `-v`, `-s`, `-I`, `-G`, `-X`, `-H`, `-d`, `--data-binary` with a documented file, `--data-urlencode`); anything else fails. Tests require every curl request in M01 code fences, in all three languages, to be one of those requests, including the Windows file variant, and every JSON body and `Content-Length` shown to match. Lesson Markdown is never executed. Windows PowerShell quoting is documented, not executed; other shells and clients remain unverified.

## Acceptance criteria

- [ ] AC-03.01 · Sprint 02 state recorded and governance unchanged
- [ ] AC-03.02 · Trilingual specification and evidence scope
- [ ] AC-03.03 · Practice API 0.2.0 write methods, query parameters and contract cases
- [ ] AC-03.04 · Exactly nine M01 lessons, 27 localized files
- [ ] AC-03.05 · Controlled lesson structure and navigation validated
- [ ] AC-03.06 · 93 IDs, paths and dependencies preserved; 76 entries planned
- [ ] AC-03.07 · Published commands and results match fixed per-lesson checks
- [ ] AC-03.08 · Loopback-only practice with fictional data and no credentials
- [ ] AC-03.09 · Regression tests for validation, framing and parser limits
- [ ] AC-03.10 · Three runners pass with actual logs
- [ ] AC-03.11 · Codex Review on exact HEAD and independent audit
- [ ] AC-03.12 · Authorized squash and post-merge closure
