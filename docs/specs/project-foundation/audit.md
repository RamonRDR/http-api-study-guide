# Audit

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

Current state: Sprint 01D candidate; 01B and 01C are closed, nothing about 01D is a final acceptance.

Baseline verified 2026-12-18 through the GitHub API: public repository, MIT license, default branch `main` with a single root commit signed by GitHub (verification valid) and noreply authorship; files README, LICENSE and the GitHub Python `.gitignore` template. Description and website set; zero topics. Settings: squash merge only, automatic deletion of head branches on, auto-merge off. The maintainer created the active ruleset `main protection` (29872073) before the bootstrap: default branch target, empty bypass list, deletion and force push blocked, pull request required with zero approvals and resolved review threads, squash as the only merge method, linear history, and a required status checks rule with strict policy and an empty check list until the real names exist. Zero pull requests, workflow runs, tags or releases before the bootstrap. No release, tag, topics, consumer activation or cross-repository change is authorized.

- Base: `262543d9b4ccae536a0df6a76d405f21821f8406`
- Tree: `9cf078693ab34ebb96c213862debc6314c11e18e`
- Repository: `RamonRDR/http-api-study-guide`
- Profile: Standard

The bootstrap uses the Python standard library for maintainers only. The CI smoke runs fixed loopback cases; HTTP clients, versions and platforms beyond the CI runners are not certified. CI results, Codex Review, the pre-merge audit and post-merge evidence remain pending.

## Sprint 01B and 01C closure

PR #1 passed CI on the three runners (run 50217451054), Codex Review on its exact HEAD without findings and the separate pre-merge audit; after explicit authorization it was squashed as `a3b5879e712c368912580c99ba40edf67bec7927` (tree `e0f21cbf21f1d2deeb3b72093f57541bf3976dfd`, single parent, verified signature). Post-merge CI on `main` passed (run 50218118762) and the head branch was deleted. The maintainer then added `Repository Quality (ubuntu-latest)`, `Repository Quality (windows-latest)` and `Repository Quality (macos-latest)` as strict required checks; readback confirmed them. Observation: macOS unit tests take about 37 seconds against 2–4 seconds elsewhere; to be investigated, not a blocker.

## Sprint 01D candidate

Adds the planned manifest (11 modules, 93 entries, zero published), the schema and stdlib validator with 24 negative fixtures, the trilingual preliminary contracts, the Inventory Practice API 0.1.0 skeleton with a fictional dataset and eight fixed contract cases checked with `urllib` and curl, and the CI steps for both. The workflow now runs on every pull request so stacked pull requests are checked before they target `main`. CI, Codex Review, the pre-merge audit and post-merge evidence remain pending.
