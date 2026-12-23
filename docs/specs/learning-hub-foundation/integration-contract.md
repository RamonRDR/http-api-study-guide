# Learning Hub integration contract 1.0.0

[English](integration-contract.md) · [Português](integration-contract.pt-BR.md) · [Español](integration-contract.es.md)

Status: integrated. The Learning Hub registry lists this guide with a lock on v1.0.0 (PR 18 of that repository), and the README links the other guides and the [related guides register](related-guides.md). The website does not change.

## 1. What the guide provides

One commit of this public repository, identified by its full 40-character SHA-1 and its tree. The canonical data is `curriculum/manifest.json` (stable entry IDs, order, titles, objectives, prerequisites, seniority and the three localized paths of each entry), `curriculum/assessments.json` (quizzes, challenges, interview questions and mocks by stable record ID), `reference/catalog.json` (12 categories, 100 entries) and `practice-api/openapi.json` (Practice API 0.8.0). Every localized page path comes from the manifest; navigation follows manifest order. Consumers use guide ID, entity kind and stable ID as the key and never infer IDs from titles or paths.

## 2. The revision lock

A lock is strict UTF-8 JSON matching `schemas/revision-lock.schema.json`: `lockVersion` 1.0.0, `guideId` http-api-study-guide, full lowercase `revision` and `tree`, `versions` with `manifest` 0.1.0 and `practiceApi` 0.8.0, and `blobs` with exactly the Git blob IDs of the five data files above. Duplicate keys, extra or missing fields, other versions, abbreviated or symbolic revisions and non-JSON constants are rejected. A lock is trusted only when the maintainer approved its exact revision; a self-consistent lock from an untrusted source is not an authorization.

## 3. How a snapshot is accepted

The consumer runs from trusted tooling, never from the snapshot. It reads Git objects by full ID from a local object database with replacement objects, lazy fetches and network protocols disabled, checks that the revision is a commit whose tree is the locked tree, lists the whole tree, and rejects any entry that is not a regular file (mode 100644), any unsafe, reserved or colliding path, and any snapshot over 1,024 files, 16 MiB in total, 2 MiB per file or the time limits. The listing is read in chunks and Git is stopped as soon as a limit is passed, and one tree entry may not exceed 4,096 bytes, so a small repository with shared subtrees cannot make the consumer buffer a huge listing. The locked blobs must match. Every blob is written, after its hash is checked, into a new private staging folder; the staged inventory must equal the tree exactly. The trusted validators then run on the staged bytes: the snapshot schema must equal the tooling schema, versions and guide ID must match the lock, and the curriculum, reference and assessment checks must pass. The folder is removed before the command returns, and the source repository is not modified.

## 4. Handoff

Command, run from a trusted checkout of this guide: `python -m scripts.learning_hub_consumer --repository PATH --lock PATH`. Exit 0 prints a PASS line with the revision, file count, bytes, entries and an inventory digest; exit 1 prints one bounded reason. The reference lock in `tests/fixtures/learning-hub/reference-lock.json` pins the published v1.0.0 revision for tests and CI only. A future consumer keeps its last accepted lock and switches to a new one only after that one passes (`choose` in the same module shows the rule). The release revision, its tag and the reviewed tooling revision are recorded separately after their own gates. Out of scope here: registry or catalog entries, adapters, career paths, website rendering, learner progress, signature verification and any network acquisition; each needs separate approval.
