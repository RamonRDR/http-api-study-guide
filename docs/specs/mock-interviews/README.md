# Sprint 14 · Mock Interviews

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: three M10 entries in English, Portuguese and Spanish (9 Markdown documents): the Junior (30 minutes), Mid-level (45 minutes) and Senior (60 minutes) mock interviews. Each has a scenario, timed parts with a prompt and notes on what to look for, questions drawn from the Sprint 13 question bank, one hands-on part with a checked curl command, a four-criterion rubric scored 0 to 3, a debrief and lessons to review. The 3 records join `curriculum/assessments.json` with stable IDs (mock-junior-01 to mock-senior-01); `scripts/assessments.py` renders the pages, and the curriculum validator requires them to equal their rendering. With this sprint every one of the 93 curriculum entries is published, so the manifest status becomes published, as the existing validator rule requires; this is not a release, which stays with Sprint 19. The Inventory Practice API stays at 0.8.0 and no other published page changes apart from navigation links.

## Evidence scope

The record checker requires one mock per level, parts that add up to the inventory length (30, 45 and 60 minutes), three to six parts with distinct titles, plain prose in all three languages, questions that exist in the question bank at or below the mock's level, lessons that are published and at or below the level, four distinct rubric criteria, and, when every assessment kind is published, a record total equal to the inventory (75). Every hands-on status comes from a one-line loopback curl command, and the look-for note must state that status in every language. The M10 smoke requires each of the 56 commands in the records to be a command the lessons or projects already check, with the same status, and runs it with `urllib` and curl on its own freshly started server. A test requires a model answer in every part that the question bank does not answer, and the checked status in the hands-on answer, in all three languages; the record checker keeps the field optional, because the locked 1.0.0 content does not have it. Tests reject an empty or untranslated model answer, a wrong length, a question above the level or missing from the bank, a changed status, a short rubric, repeated titles or criteria and unsafe prose. Running the mock and scoring it are done by people; prompts, look-for notes, model answers and rubrics are reviewed, not executed. The figures in the experience and design answers are examples, not measurements.

## Acceptance criteria

- [ ] AC-14.01 · Sprint 13 state recorded and governance unchanged
- [ ] AC-14.02 · Trilingual specification and evidence scope
- [ ] AC-14.03 · Mock records join the single assessment source, with the pages enforced by the curriculum validator
- [ ] AC-14.04 · Three mocks of 30, 45 and 60 minutes, 3 entries and 9 localized files
- [ ] AC-14.05 · Scenario, timed parts with prompts and look-for notes, a four-criterion rubric, debrief and lessons in every mock
- [ ] AC-14.06 · 93 IDs, paths and dependencies preserved; every entry published and the record total matching the inventory
- [ ] AC-14.07 · Every hands-on status comes from a checked lesson command and passes on a fresh server
- [ ] AC-14.08 · Loopback-only commands with fictional data and published practice credentials
- [ ] AC-14.09 · Regression tests for the mock checker, the generator and the M10 smoke
- [ ] AC-14.10 · Three runners pass with actual logs
- [ ] AC-14.11 · Codex Review on exact HEAD and independent audit
- [ ] AC-14.12 · Authorized squash and post-merge closure
