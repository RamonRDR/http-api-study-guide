# Sprint 13 · Technical Interviews

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: one M10 entry in English, Portuguese and Spanish (3 Markdown documents): Technical Interview Questions, 24 questions (eight Junior, eight Mid-level, eight Senior), each with three key points, a model answer, a common pitfall, a follow-up question and the lessons it draws on, scored with a shared 0 to 3 rubric. The 24 records join `curriculum/assessments.json` with stable IDs (question-junior-01 to question-senior-08); `scripts/assessments.py` renders the page, and the curriculum validator requires it to equal its rendering. Mock interviews stay planned for Sprint 14. The Inventory Practice API stays at 0.8.0 and no published lesson, project, reference page, quiz or challenge changes. Products, the dataset, stable IDs, prerequisites, the Standard inventory and the 3 remaining planned entries are unchanged.

## Evidence scope

The record checker requires the counts of the Standard inventory (eight questions per level), sequential IDs, three distinct key points per question, plain prose in all three languages, and lessons that are published and at or below the question's level. Every status that is part of a model answer comes from a one-line loopback curl command, and the model answer must state that status in every language. The M10 smoke requires each of the 53 commands in the records (24 quiz checks, 12 solutions and 17 question checks) to be a command the lessons or projects already check, with the same status, and runs it with `urllib` and curl on its own freshly started server. Tests reject an edited page, missing records, a missing field, repeated key points, a lesson above the level, unsafe prose and a model answer that does not state its status. Model answers, pitfalls and follow-ups are reviewed by people, not executed; scoring against the rubric is done by the learner.

## Acceptance criteria

- [ ] AC-13.01 · Sprint 12 state recorded and governance unchanged
- [ ] AC-13.02 · Trilingual specification and evidence scope
- [ ] AC-13.03 · Question records join the single assessment source, with the page enforced by the curriculum validator
- [ ] AC-13.04 · 24 questions, eight per level, 1 entry and 3 localized files
- [ ] AC-13.05 · Three key points, model answer, common pitfall, follow-up and lesson links for every question, with a shared 0 to 3 rubric
- [ ] AC-13.06 · 93 IDs, paths and dependencies preserved; 3 entries planned
- [ ] AC-13.07 · Every status in a model answer comes from a checked lesson command and passes on a fresh server
- [ ] AC-13.08 · Loopback-only commands with fictional data and published practice credentials
- [ ] AC-13.09 · Regression tests for the question checker, the generator and the M10 smoke
- [ ] AC-13.10 · Three runners pass with actual logs
- [ ] AC-13.11 · Codex Review on exact HEAD and independent audit
- [ ] AC-13.12 · Authorized squash and post-merge closure
