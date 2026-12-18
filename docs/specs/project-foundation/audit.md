# Audit

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

Current state: Sprint 01B candidate; nothing below is a final acceptance.

Baseline verified 2026-12-18 through the GitHub API: public repository, MIT license, default branch `main` with a single root commit signed by GitHub (verification valid) and noreply authorship; files README, LICENSE and the GitHub Python `.gitignore` template. Description and website set; zero topics. Settings: squash merge only, automatic deletion of head branches on, auto-merge off. The maintainer created the active ruleset `main protection` (29872073) before the bootstrap: default branch target, empty bypass list, deletion and force push blocked, pull request required with zero approvals and resolved review threads, squash as the only merge method, linear history, and a required status checks rule with strict policy and an empty check list until the real names exist. Zero pull requests, workflow runs, tags or releases before the bootstrap. No release, tag, topics, consumer activation or cross-repository change is authorized.

- Base: `262543d9b4ccae536a0df6a76d405f21821f8406`
- Tree: `9cf078693ab34ebb96c213862debc6314c11e18e`
- Repository: `RamonRDR/http-api-study-guide`
- Profile: Standard

The bootstrap uses the Python standard library for maintainers only. The CI smoke runs fixed loopback cases; HTTP clients, versions and platforms beyond the CI runners are not certified. CI results, Codex Review, the pre-merge audit and post-merge evidence remain pending.
