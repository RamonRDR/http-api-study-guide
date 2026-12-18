# Sprint 02 · Getting Started & Web Fundamentals

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the eight M00 lessons (24 Markdown documents) published under curriculum contract 0.1.0, which already defines publication status and the controlled lesson structure; the Inventory Practice API 0.1.0 and its dataset are unchanged. Stable IDs, prerequisites, the Standard inventory and the 85 remaining planned entries are unchanged. English is canonical; PT-BR and ES share objectives, sequence, commands and expected results. Guide status is in-progress while only some entries are published. No release, reference catalog, assessment bank or integration changes.

Sequence: specification → content → fixed checks → CI/Codex → audit → authorized squash → post-merge closure. This pull request is stacked on Sprint 01D and targets `main` only after 01D is squashed. No gate is claimed before its evidence.

## Evidence scope

The M00 smoke starts the Practice API in-process on an ephemeral loopback port and runs only the curl commands published in M00 (rewritten from port 8080), with `urllib` and with curl, comparing status, media type, selected headers (`Server`, `Cache-Control`, `Content-Length`) and exact JSON bodies; it also checks the URL breakdown, the server start-up banner and the curl version line. Tests require every curl request inside M00 code fences, in all three languages, to be one of those cases, and every body and `Content-Length` shown in the lessons to match them. Lesson Markdown is never executed. Installers, Windows PowerShell behaviour beyond the documented `curl.exe` rule, other clients, verbose transcript formatting and timing remain unverified. Lesson structure checks are structural, not a semantic-quality assessment.

## Acceptance criteria

- [ ] AC-02.01 · Sprint 01 closure recorded and governance unchanged
- [ ] AC-02.02 · Trilingual specification and evidence scope
- [ ] AC-02.03 · Exactly eight M00 lessons, 24 localized files
- [ ] AC-02.04 · Controlled lesson structure and navigation validated
- [ ] AC-02.05 · 93 IDs, paths and dependencies preserved; 85 entries planned
- [ ] AC-02.06 · Published commands and results match fixed Practice API checks
- [ ] AC-02.07 · Loopback-only practice with fictional data and no credentials
- [ ] AC-02.08 · Publication and lesson-structure negative tests
- [ ] AC-02.09 · Three runners pass with actual logs
- [ ] AC-02.10 · Codex Review on exact HEAD and independent audit
- [ ] AC-02.11 · Authorized squash and post-merge closure
