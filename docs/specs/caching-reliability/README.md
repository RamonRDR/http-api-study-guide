# Sprint 08 · Caching, Performance & Reliability

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the eight M06 lessons (24 Markdown documents) and the Inventory Practice API 0.7.0. The API adds caching and reliability practice resources under `/lab`: `/lab/cache/catalog` and `/lab/cache/profile` (Cache-Control, ETag, Last-Modified and 304 revalidation), `/lab/settings` (lost-update protection with If-Match, 412 and 428), `/lab/report` (gzip negotiation with Vary), `/lab/slow` (a bounded delay for timeouts), `/lab/flaky` (two 503 answers with Retry-After, then success), `/lab/webhooks` (HMAC-signed deliveries and duplicate ids) and `/lab/trace` (request IDs and redacted log entries). The webhook secret is a published practice value. Every earlier resource is unchanged, so the M00 to M05 lessons only change their version string. Products, the dataset, stable IDs, prerequisites, the Standard inventory and the 36 remaining planned entries are unchanged.

## Evidence scope

Contract cases 0.7.0 (148 cases, run in order on a fresh server) cover every new status, validator and condition, weak and strong ETag comparison, gzip negotiation, a real client timeout, the retry sequence, webhook signatures and duplicates, and request-ID generation and redaction, with `urllib` and curl. The M06 smoke runs each lesson's published curl commands in order on a freshly started server, with `urllib` and curl; `--compressed` and `--max-time` are the options added to the reviewed subset (a timed-out request must end with curl exit code 28 or a `urllib` timeout). Tests require every curl request in M06 code fences, in all three languages, to be one of those requests, every JSON body, `Content-Length`, status line and caching or tracing header shown to match, 304 transcripts to show no body headers, the webhook signature shown to be the one the server computes, and every credential shown to be a published example. Unit tests cover entity-tag parsing, date validators, `Accept-Encoding` weights, chunked gzip framing, delay validation, quiet handling of clients that time out, concurrent writers with one ETag, rejected webhooks and log redaction. Lesson Markdown is never executed. CDNs, proxies, real webhook providers and tracing systems are explained, not executed; timestamp age checks are explained but not enforced, so the fixed examples keep working; other shells and clients remain unverified.

## Acceptance criteria

- [ ] AC-08.01 · Sprint 07 state recorded and governance unchanged
- [ ] AC-08.02 · Trilingual specification and evidence scope
- [ ] AC-08.03 · Practice API 0.7.0 caching and reliability resources and contract cases
- [ ] AC-08.04 · Exactly eight M06 lessons, 24 localized files
- [ ] AC-08.05 · Controlled lesson structure and navigation validated
- [ ] AC-08.06 · 93 IDs, paths and dependencies preserved; 36 entries planned
- [ ] AC-08.07 · Published commands, results, validators and tracing headers match fixed per-lesson checks
- [ ] AC-08.08 · Loopback-only practice with fictional data and a published practice webhook secret
- [ ] AC-08.09 · Regression tests for validators, compression, timeouts, concurrency, webhooks and redaction
- [ ] AC-08.10 · Three runners pass with actual logs
- [ ] AC-08.11 · Codex Review on exact HEAD and independent audit
- [ ] AC-08.12 · Authorized squash and post-merge closure
