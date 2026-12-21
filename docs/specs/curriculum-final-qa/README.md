# Sprint 16 · Curriculum Final QA

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: a final quality pass over the published guide before the visual identity, presentation and release sprints. It adds `scripts/curriculum_qa.py`, a read-only check that keeps the three languages aligned and the URLs inside the guide's policy, runs it in CI, records the review below and fixes what the review found. No entry, ID, path, assessment record, reference entry or Practice API behaviour changes; the Practice API stays at 0.8.0 and the reference lock from Sprint 15 stays pinned to the same commit.

## Method

Mechanical checks cover every tracked Markdown document: 406 documents in 135 language trios plus the English pull request template, including the 93 curriculum entries. In each trio the line count, the heading levels and the code blocks (fenced at any indentation, also inside quotes and list items, or indented by four spaces) must match; blocks marked `text` hold prose or output and may be translated, every other block (bash, powershell, http, json, python) must be byte-identical, and in curriculum pages the inline code spans must be the same in all three languages. Every trio has the same URLs, text blocks included. Every page must stay inside a Markdown subset the check can compare: no raw HTML, headings in ATX form at column 0, LF line endings, no Setext underlines or thematic breaks, and inline code as single-backtick spans closed on the same line. The one exception is the README presentation: the exact header and roadmap table that `scripts/presentation.py` generates may hold HTML, and the presentation gate compares them byte for byte. All 1,368 URLs, whatever the case of their scheme, must be loopback, a reserved example name, the placeholder host of a syntax illustration or an allowed documentation host over https (json-schema.org), and no page may keep `TODO`, `TBD`, `FIXME`, `XXX` or `lorem ipsum`. The existing gates still run unchanged: the bootstrap and curriculum validators, the reference and assessment generators, the Practice API contract cases, the Learning Hub reference lock and every module's commands with urllib and curl on fresh servers.

Human review, risk first: the Concepts sections of the 65 English lessons, the 100 reference entries (intent and effect), the 36 quiz questions with their answers and every RFC citation were read for technical correctness. Portuguese and Spanish were compared through the mechanical parity checks and by reading the passages that changed. Commands and statuses were not re-judged by hand, because the module smoke runs every one of them.

## Findings

| ID | Severity | Where | Observed | Resolution |
| --- | --- | --- | --- | --- |
| QA16-001 | Minor | M05 CORS lesson, Concepts, three languages | "For other methods" implied that every method except GET triggers a preflight; a form POST is a simple request and does not | Rewritten to name what is not simple: PUT or DELETE, a POST with a JSON body, or a header such as Authorization; the diagram says non-simple |
| QA16-002 | Minor | M01 message body lesson, Concepts, three languages | "Some messages never have a body" listed most GET and DELETE requests next to responses that never have one | Split into responses that never have a body and requests that usually do not carry one |

No blocker or major finding. The eight RFCs cited (3339, 6750, 7396, 7519, 8259, 8594, 9457 and 9745) name the right documents.

## Limitations

The review is risk-based: it read the parts that make technical claims, not every sentence of the 279 curriculum files in all three languages. Translation quality beyond structure and code relies on the earlier per-sprint reviews. External documentation links are checked by policy, not for availability. A host written without a scheme is not a URL for this check; the module smokes refuse any curl command that does not target http://127.0.0.1:8080.

## Acceptance criteria

- [ ] AC-16.01 · Sprint 15 state recorded and governance unchanged
- [ ] AC-16.02 · Trilingual specification with method, findings and limitations
- [ ] AC-16.03 · Curriculum QA check covers every tracked Markdown document and runs in CI
- [ ] AC-16.04 · Three languages keep the same lines, headings, code blocks and curriculum inline code
- [ ] AC-16.05 · Every URL is loopback, a reserved example or an allowed documentation host; no unfinished text markers
- [ ] AC-16.06 · Risk-based human review recorded with coverage and finding IDs
- [ ] AC-16.07 · Every finding fixed in all three languages, or recorded as accepted with a reason
- [ ] AC-16.08 · 93 IDs, paths, records, reference entries, Practice API 0.8.0 and the reference lock unchanged
- [ ] AC-16.09 · Roadmap shows the merged sprints and this sprint in progress
- [ ] AC-16.10 · Regression tests for the QA check; three runners pass with actual logs
- [ ] AC-16.11 · Codex Review on exact HEAD and independent audit
- [ ] AC-16.12 · Authorized squash and post-merge closure
