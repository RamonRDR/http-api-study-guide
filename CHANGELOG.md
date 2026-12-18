# Changelog

[English](CHANGELOG.md) · [Português](docs/localized/CHANGELOG.pt-BR.md) · [Español](docs/localized/CHANGELOG.es.md)

## Unreleased

- Sprint 07 candidate: nine M05 lessons in three languages (27 files); Inventory Practice API 0.6.0 with security practice resources: /lab/whoami (Basic, API key and bearer token), /lab/admin (401 versus 403 and scopes), /lab/jwt (fixed HS256 practice JWTs), /lab/cors (one allowed origin and preflight) and /lab/limited (429 with Retry-After); all credentials are published fictional examples; contract cases 0.6.0; per-lesson M05 smoke with urllib and curl; the lesson curl subset accepts -u.
- Sprint 06 candidate: nine M04 lessons in three languages (27 files); Inventory Practice API 0.5.0 with sorting, price-range filters, offset and cursor pagination with a next link and the Link header, and Idempotency-Key replay on POST /products; contract cases 0.5.0; per-lesson M04 smoke with urllib and curl.
- Sprint 05 candidate: seven M03 lessons in three languages (21 files); Inventory Practice API 0.4.0 with Accept negotiation (406), a UTF-8 charset rule (415), the product JSON Schema at /schemas/product and the /lab/echo practice resource for JSON, URL-encoded forms and multipart uploads; contract cases 0.4.0; per-lesson M03 smoke with urllib and curl.
- Sprint 04 candidate: seven M02 lessons in three languages (21 files); Inventory Practice API 0.3.0 with the /lab/status/{code} practice resource (20 simulated codes, Location, Retry-After and WWW-Authenticate); contract cases 0.3.0 with redirect handling in both clients; per-lesson M02 smoke with urllib and curl.
- Sprint 03 candidate: nine M01 lessons in three languages (27 files); Inventory Practice API 0.2.0 with POST, PUT, PATCH, DELETE, OPTIONS, query parameters, validation and problem details; contract cases 0.2.0; per-lesson M01 smoke with urllib and curl.
- Sprint 02 candidate: eight M00 lessons in three languages (24 files), guide status in-progress, fixed M00 smoke against the Practice API with urllib and curl, publication and lesson-structure tests.
- Sprint 01D candidate: planned curriculum manifest (11 modules, 93 entries), schema, curriculum validator and negative fixtures, preliminary contracts, Inventory Practice API 0.1.0 skeleton with fixed contract cases, CI on every pull request.
- Sprint 01B merged (`a3b5879`); Sprint 01C strict required checks configured.
- Sprint 01B candidate: foundation documents, nine ADRs, repository configuration, bootstrap validator and tests, loopback HTTP smoke and CI on Ubuntu, Windows and macOS. No release or tag created.
