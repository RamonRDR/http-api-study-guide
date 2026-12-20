# Sprint 15 · Learning Hub Foundation

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: a guide-side integration contract only. This sprint adds `schemas/revision-lock.schema.json` (lock 1.0.0), a reference lock in `tests/fixtures/learning-hub/reference-lock.json`, the read-only consumer `scripts/learning_hub_consumer.py`, its tests, a CI step and this specification with the [integration contract and handoff](integration-contract.md). It changes no curriculum file, no published page and no existing validator. Nothing is written to the Learning Hub registry, other guides or any website, and nothing is released or activated: integration after the release needs the maintainer's separate approval.

## Pinned content

The original reference lock named main after Sprint 14, commit `27d7525dc1d150f97eded634682811b6f0e2898b` with tree `4017ffa129d122af7c6dad6454f7ff5d2b4f5a0b`: 450 regular files, 2,651,094 bytes, 11 modules and 93 published entries (65 lessons, 8 projects, 12 reference categories and 8 assessment entries), 279 localized pages, 100 reference entries and 75 assessment records. It locks the Git blob IDs of `curriculum/manifest.json`, `curriculum/assessments.json`, `reference/catalog.json`, `schemas/curriculum-manifest.schema.json` and `practice-api/openapi.json`, with manifest 0.1.0 and Practice API 0.8.0. The lock is reference data for tests and CI, not an active site lock, and it does not name the commit that adds it.

The post-release fixture uses the published v1.0.0 revision `9c2bfe357797bc33375f053e7aa5b2eaefcb62ac`, matching the Learning Hub catalog. Only the fixture revision and tree changed.

## Evidence scope

Tests build throwaway repositories with Git plumbing to prove each rejection: lock shape and versions, absent and mixed revisions, symlinks, submodules and executable files, unsafe names and collisions, changed and missing locked blobs, file, byte, blob and time limits, the trusted schema and the curriculum validators. They also check the real pin, a repeat run, that the source checkout is unchanged and that no staging folder is left, and a local rollback: a broken candidate keeps the last accepted lock, a distinct valid candidate (main after Sprint 13) is selected only after it passes, and reselecting the reference returns the identical inventory. Mutation runs confirmed that disabling any of eight checks makes a test fail. CI checks out full history so the pinned commits are present and fails if they are not. Limits: Git identity is not signature verification, the staging is single-writer and not a sandbox against hostile concurrency, and semantic quality stays a human review.

## Acceptance criteria

- [ ] AC-15.01 · Sprint 14 state recorded and governance unchanged
- [ ] AC-15.02 · Trilingual specification, integration contract and handoff
- [ ] AC-15.03 · Revision lock schema 1.0.0 with strict shape, exact versions and five locked blobs
- [ ] AC-15.04 · Reference lock names the approved Sprint 14 main commit and tree; it is not an active or self-referential lock
- [ ] AC-15.05 · Trusted tooling and schema bytes; snapshot content is never checked out, imported or executed
- [ ] AC-15.06 · Raw Git objects by full ID; no replacement objects, lazy fetch, network or filters; fail closed on a missing or mixed object
- [ ] AC-15.07 · Only regular files at safe paths; symlinks, submodules, executable modes, case and file/directory collisions rejected
- [ ] AC-15.08 · Bounded files, bytes, blob size and time, with one sanitized reason
- [ ] AC-15.09 · Private disposable staging with exact inventory and verified bytes; source repository unchanged
- [ ] AC-15.10 · Trusted curriculum, reference and assessment validators pass on the staged bytes
- [ ] AC-15.11 · Real pinned positive, discriminating negatives, repeat run and local rollback
- [ ] AC-15.12 · No registry, other guide, website, runtime or release change; integration needs separate approval
- [ ] AC-15.13 · Three runners pass with actual logs, including the reference lock check on full history
- [ ] AC-15.14 · Codex Review on exact HEAD, independent audit, authorized squash and post-merge closure
