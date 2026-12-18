# Specification

[English](specification.md) · [Português](specification.pt-BR.md) · [Español](specification.es.md)

Target v1.0.0, public MIT, guide ID `http-api-study-guide`. Learners can explain client/server, URLs, DNS and TLS at an introductory level; read and write raw HTTP messages; choose methods and status codes by their semantics (safe, idempotent, cacheable); handle JSON correctly; design resource-oriented APIs with errors, pagination, filtering and versioning; apply authentication and authorization concepts safely; use caching, conditional requests, timeouts and retries; and consume and specify an HTTP contract with OpenAPI, independent of any framework. Evidence for the Junior Python Backend path: consume and specify an HTTP contract for the inventory project. curl is the primary client (`curl.exe` on Windows); PowerShell and Python `urllib` are documented variants. Practice runs against the local Inventory Practice API (Python 3.12 standard library, `127.0.0.1` only, fictional data). GraphQL, gRPC, WebSockets and server frameworks are compared briefly in M07, not taught in depth. No public third-party APIs in practice or CI, real credentials, server-side learner code, AI grading or interviewer, paid service, mandatory Docker or framework, or modifications to existing guides.

Architecture: localized Markdown is the learning source; a structured manifest (Sprint 01D) describes stable `mNN.semantic-slug` IDs, order, objectives and prerequisites under preliminary contracts. The Inventory Practice API, the canonical reference catalog (about 100 logical entries in 12 categories), assessment banks, schemas and validators evolve in their own sprints. Challenges are checked by deterministic comparison of status, selected headers and JSON bodies. Trusted independent consumer, exact versions and external lock in Sprint 15; reject unsafe paths, missing/extra/modified content, duplicate JSON keys, symlinks/submodules, unsupported versions, invalid IDs and broken references. Never execute snapshot code; stage, validate and activate only approved pins; retain the previous pin and test rollback. Mark unverified compatibility and distinguish evidence by client, version and OS.

Standard: 36 quizzes (12/12/12), 12 challenges (4/4/4), 24 technical questions (8/8/8), 8 projects (3/3/2), 3 mocks (1/1/1; 30/45/60 minutes), ordered Junior/Mid-level/Senior. 75 assessment records plus 8 projects; locales and client variants do not multiply counts. Difficulty and recommended seniority are distinct.

## Planned curriculum

- M00 Getting Started & Web Fundamentals: 8
- M01 HTTP Messages & Methods: 9
- M02 Status Codes & Errors: 7
- M03 JSON & Data Formats: 7
- M04 REST & API Design: 9
- M05 Authentication, Authorization & Security: 9
- M06 Caching, Performance & Reliability: 8
- M07 API Clients & Contracts: 8
- M08 Practical Projects: 8
- M09 HTTP & API Reference: 12
- M10 Practice & Technical Interviews: 8

Total: 93 planned entries (65 lessons, 8 projects, 12 reference categories, 8 assessment chapters), not completed.

## Practical projects

- Junior: Inventory API Explorer
- Junior: HTTP Message Inspector
- Junior: Status & Error Triage
- Mid-level: Inventory API Contract (OpenAPI)
- Mid-level: Paginated Sync Client
- Mid-level: Secure Access Workflow
- Senior: Resilient Integration
- Senior: API Review & Versioning Plan

All projects use the Inventory Practice API and fictional data, and require instructions, expected results, validation and a rubric.
