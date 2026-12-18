# Sprint 07 · Authentication, Authorization & Security

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the nine M05 lessons (27 Markdown documents) and the Inventory Practice API 0.6.0. The API adds security practice resources under `/lab`: `/lab/whoami` (Basic, API key or bearer token), `/lab/admin` (401 versus 403 and scopes), `/lab/jwt` (verification of fixed HS256 practice JWTs), `/lab/cors` (one allowed origin and preflight) and `/lab/limited` (three requests, then 429 with `Retry-After`). Every credential is a published fictional example that works only on the local server. Products and every earlier resource stay open, so the M00 to M04 lessons only change their version string. Products, the dataset, stable IDs, prerequisites, the Standard inventory and the 44 remaining planned entries are unchanged.

## Evidence scope

Contract cases 0.6.0 (101 cases, run in order on a fresh server) cover every new status and challenge, the four practice JWTs, CORS answers for allowed and other origins and preflights, and the rate limit, with `urllib` and curl. The M05 smoke runs each lesson's published curl commands in order on a freshly started server, with `urllib` and curl; `-u user:password` is the only option added to the reviewed subset, translated to the same Basic header curl sends. Tests require every curl request in M05 code fences, in all three languages, to be one of those requests, every JSON body, `Content-Length` and security header shown to match, the JWTs shown to be the ones the server signs, and every credential shown to be a published example or a deliberately invalid one. Unit tests cover Basic parsing, repeated credentials, JWT claim checks and malformed tokens, CORS with other origins and refused preflights, and the rate-limit window with a controlled clock. Lesson Markdown is never executed. HTTPS, OAuth 2.0 and OpenID Connect are explained, not executed: no real provider, certificate or third-party API is called, and other shells and clients remain unverified.

## Acceptance criteria

- [ ] AC-07.01 · Sprint 06 state recorded and governance unchanged
- [ ] AC-07.02 · Trilingual specification and evidence scope
- [ ] AC-07.03 · Practice API 0.6.0 security resources and contract cases
- [ ] AC-07.04 · Exactly nine M05 lessons, 27 localized files
- [ ] AC-07.05 · Controlled lesson structure and navigation validated
- [ ] AC-07.06 · 93 IDs, paths and dependencies preserved; 44 entries planned
- [ ] AC-07.07 · Published commands, results, JWTs and security headers match fixed per-lesson checks
- [ ] AC-07.08 · Loopback-only practice with published fictional credentials and no real secrets
- [ ] AC-07.09 · Regression tests for credential parsing, JWT rules, CORS and rate limiting
- [ ] AC-07.10 · Three runners pass with actual logs
- [ ] AC-07.11 · Codex Review on exact HEAD and independent audit
- [ ] AC-07.12 · Authorized squash and post-merge closure
