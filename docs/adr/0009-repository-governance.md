# Repository governance & CI

[English](0009-repository-governance.md) · [Português](0009-repository-governance.pt-BR.md) · [Español](0009-repository-governance.es.md)

Status: proposed in the bootstrap PR; accepted only after its authorized squash. Implementation claims remain limited to verified evidence.

Each PR: scope approval, verify baseline, authorized branch, implementation/tests, PR, Actions logs, Codex Review on exact HEAD, fix and revalidate findings, separate Final Pre-Merge Audit, explicit squash authorization, squash, post-merge main CI/commit/tree/parent/branch/protection verification, closure. No direct push to main, auto-merge, bypass, force push, or unresolved review threads. Conventional Commits in English; maintainer noreply authorship; verify actual metadata. Signal green is not permission. The maintainer created the active ruleset `main protection` before the bootstrap PR (PR required, squash only, linear history, resolved conversations, no bypass, no force push or deletion of main, auto-delete head branches); strict required checks are added by the administrator only after their real names appear in CI, and are read back before further work. Never disable checks to merge.

Revision of 2026-12-23, accepted only after its authorized squash: Repository Quality is verified and required on Ubuntu and Windows on every pull request and on `main`. On macOS it runs every week on `main` and manually before each release, and is not a required check. Reason: across the study guide repositories, GitHub often had no macOS runner available, and some jobs were cancelled before they started. Consequence: an error that happens only on macOS may be found after a merge. A release needs a manual run of its exact commit that passed on the three systems.

Second revision of 2026-12-23, accepted only after its authorized squash: macOS leaves CI. Repository Quality runs on Ubuntu and Windows on every pull request, on `main` and in manual runs; there is no weekly run. This replaces the macOS rules of the previous revision. Reason: the macOS jobs kept waiting for a runner and held back releases. Consequence: an error that happens only on macOS may not be found, and macOS is unverified from now on. A release needs its exact commit to pass on Ubuntu and Windows. Earlier macOS results remain historical evidence.

Revisit through a reviewed ADR; preserve prior revisions.
