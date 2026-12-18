# Sprint 12 · Quizzes & Challenges

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: four M10 entries in English, Portuguese and Spanish (12 Markdown documents): the Junior, Mid-level and Senior quizzes, 12 multiple-choice questions each with an answer key, and Challenges, 12 tasks (four per level) with a hint, the lessons they draw on and a solution. `curriculum/assessments.json` holds the 48 records with stable IDs (quiz-junior-01 to challenge-senior-04); `scripts/assessments.py` renders the pages, and the curriculum validator requires every published assessment page to equal its rendering. Technical interview questions and mock interviews stay planned for Sprints 13 and 14. The Inventory Practice API stays at 0.8.0 and no published lesson, project or reference page changes. Products, the dataset, stable IDs, prerequisites, the Standard inventory and the 4 remaining planned entries are unchanged.

## Evidence scope

The record checker requires the counts of the Standard inventory (12 questions per quiz, four challenges per level), sequential IDs, four distinct options per question with each of A to D as the answer three times per quiz, plain prose in all three languages, and lessons that are published and at or below the record's level. Every status that is part of an answer or a solution comes from a one-line loopback curl command; the explanation must state that status in every language. The M10 smoke requires each of those 36 commands (24 quiz checks and 12 solutions) to be a command the lessons or projects already check, with the same status, and runs it with `urllib` and curl on its own freshly started server. Tests reject an edited page, missing records, unbalanced answers, a lesson above the level, unsafe prose and commands that are not checked cases. Conceptual answers without a status are reviewed by people, not executed; quiz scoring and the written parts of challenges are done by the learner.

## Acceptance criteria

- [ ] AC-12.01 · Sprint 11 state recorded and governance unchanged
- [ ] AC-12.02 · Trilingual specification and evidence scope
- [ ] AC-12.03 · Single record source with generated pages enforced by the curriculum validator
- [ ] AC-12.04 · Three quizzes of 12 questions and 12 challenges, 4 entries and 12 localized files
- [ ] AC-12.05 · Answer key, lesson link and explanation for every question; task, hint and solution for every challenge
- [ ] AC-12.06 · 93 IDs, paths and dependencies preserved; 4 entries planned
- [ ] AC-12.07 · Every status in an answer or solution comes from a checked lesson command and passes on a fresh server
- [ ] AC-12.08 · Loopback-only commands with fictional data and published practice credentials
- [ ] AC-12.09 · Regression tests for the record checker, the generator and the M10 smoke
- [ ] AC-12.10 · Three runners pass with actual logs
- [ ] AC-12.11 · Codex Review on exact HEAD and independent audit
- [ ] AC-12.12 · Authorized squash and post-merge closure
