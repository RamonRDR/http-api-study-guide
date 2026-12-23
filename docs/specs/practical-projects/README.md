# Sprint 10 · Practical Projects

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the eight M08 projects (24 Markdown documents): Inventory API Explorer, HTTP Message Inspector and Status & Error Triage (junior); Inventory API Contract (OpenAPI), Paginated Sync Client and Secure Access Workflow (mid-level); Resilient Integration and API Review & Versioning Plan (senior). Each project has a scenario, instructions, expected results with a status table, validation commands and a rubric scored 0 to 2 per criterion. Projects use the controlled template, now enforced by the curriculum validator with the sections Objective, Prerequisites, Scenario, Instructions, Expected results, Validation, Rubric, Safety and Navigation. The Inventory Practice API stays at 0.8.0 and no published lesson changes. Products, the dataset, stable IDs, prerequisites, the Standard inventory and the 20 remaining planned entries are unchanged.

## Evidence scope

The M08 smoke runs each project's validation commands in order on a freshly started server, with `urllib` and curl. Every step is an exact case already checked for the lessons the project builds on, plus the last cursor page of the sync project, so a project never shows a result the lessons do not. The smoke also runs the published reference solutions of the contract project (the published document extended with the M07 settings contract, checked with the contract checker) and of the sync project; both outputs must equal the text the projects show. Tests require every project's validation block, in all three languages, to list exactly the checked steps in order, every status table to match the cases, every JSON body and header shown to come from a case, every credential shown to be a published example, and the contract target to keep the published document unchanged. Since the solutions were published, every project also links a complete example of its deliverable in solution/, in the three languages, and tests require the commands, JSON bodies and code shown there to match the checked cases and the files that run. Curriculum tests require the project template and reject a project without a rubric, with a renamed section or with hidden markup. Learner deliverables (notes, scripts, contracts, designs and reviews) are assessed with the rubric by the learner or a mentor, not by CI; project Markdown is never executed; other shells and clients remain unverified.

## Acceptance criteria

- [ ] AC-10.01 · Sprint 09 state recorded and governance unchanged
- [ ] AC-10.02 · Trilingual specification and evidence scope
- [ ] AC-10.03 · Controlled project template enforced by the curriculum validator
- [ ] AC-10.04 · Exactly eight M08 projects, 24 localized files, 3/3/2 by seniority
- [ ] AC-10.05 · Instructions, expected results, validation and rubric in every project
- [ ] AC-10.06 · 93 IDs, paths and dependencies preserved; 20 entries planned
- [ ] AC-10.07 · Validation commands, status tables, bodies and outputs match fixed, executed checks
- [ ] AC-10.08 · Loopback-only practice with fictional data and published practice credentials
- [ ] AC-10.09 · Regression tests for the project template and the project checks
- [ ] AC-10.10 · Three runners pass with actual logs
- [ ] AC-10.11 · Codex Review on exact HEAD and independent audit
- [ ] AC-10.12 · Authorized squash and post-merge closure
