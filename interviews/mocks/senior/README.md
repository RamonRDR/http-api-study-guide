# Senior Mock Interview

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Complete a 60-minute Senior mock interview and self-assess with its rubric

## How to run this mock

Run the mock with a partner who plays the interviewer and reads this plan, or alone by recording yourself and answering out loud. Set a timer for each part and move on when it ends. The person being interviewed should not read the Look for notes or the rubric beforehand. Start a fresh Practice API (python practice-api/inventory_api.py) before the hands-on part; on Windows, type curl.exe. The command shown in the plan is checked by the guide.

## Interview plan

Scenario: You are interviewing for a senior role. The inventory API is becoming a public platform: partners receive stock webhooks and a second version of the API is planned. The interviewer wants to see how you handle an incident, security and long-term design.

Length: 60 minutes.

### 1. Warm-up · 5 min

Prompt: Describe a production incident you helped resolve: what you saw first, what you checked and what changed afterwards.

Look for: A structured story with evidence, a root cause and a lasting fix, not only a quick patch.

### 2. Concepts from the question bank · 15 min

Prompt: The interviewer asks the three questions below, about five minutes each, and pushes on at least two follow-ups.

Questions from the bank:

- [Senior 2 · Which API security risks would you look for first in a design review?](../../questions/README.md)
- [Senior 3 · How do you design webhooks that are secure and reliable?](../../questions/README.md)
- [Senior 7 · An upstream dependency becomes slow. How do you stop it from taking your API down with it?](../../questions/README.md)

Look for: Answers that cover the key points in the question bank and name concrete risks, limits and failure modes.

### 3. Incident investigation · 15 min

Prompt: A partner reports that every stock webhook they send to the Practice API test receiver is rejected. Reproduce their delivery, which has an id and a timestamp but no signature, explain the response and say what both sides should change.

Look for: The delivery returns 400 with a problem details body asking for the Webhook-Signature header. The candidate explains HMAC signing over the id, timestamp and raw body, replay protection, deduplication by id, and how to roll out the fix with the partner.

Check on the Practice API, status 400:

```bash
curl -i -H 'Content-Type: application/json' -H 'Webhook-Id: evt_0001' -H 'Webhook-Timestamp: 1798200000' -d '{"type":"stock.low","productId":3,"quantity":4}' http://127.0.0.1:8080/lab/webhooks
```

### 4. System design · 20 min

Prompt: Design version 2 of the public inventory API for partners: how it is versioned and deprecated, how partners authenticate, how usage is limited and how you will observe it in production.

Questions from the bank:

- [Senior 1 · How do you evolve a public API without breaking existing clients?](../../questions/README.md)
- [Senior 4 · A request is slow somewhere across several services. How do you make that traceable?](../../questions/README.md)
- [Senior 8 · Which OAuth 2.0 flows would you use for a single-page app, a mobile app and a backend service, and where does OpenID Connect fit?](../../questions/README.md)

Look for: A versioning strategy with a deprecation timeline, OAuth client credentials with scopes, per-partner rate limits with 429 and Retry-After, request ids with structured logs, metrics and traces, and the trade-offs of each choice.

### 5. Wrap-up · 5 min

Prompt: Name the two biggest risks in your design and how you would reduce them in the first month.

Look for: Honest, specific risks with measurable first steps, such as a contract test suite or an alert on webhook failures.

## Scoring rubric

Score each criterion from 0 to 3: 3 matches the strong description, 2 is close to it, 1 shows only part of it and 0 matches the needs-work description. A total of 9 or more out of 12 means you are ready for this level.

### Technical accuracy

Strong: Security, reliability and evolution choices are correct and tied to the scenario.

Needs work: Generic answers, or a design with an obvious hole such as unsigned webhooks or unlimited partner traffic.

### Investigation

Strong: Reproduces the problem first, reads the evidence and separates cause from symptom.

Needs work: Proposes fixes before confirming what is wrong.

### Trade-offs and leadership

Strong: Makes decisions explicit, explains the costs, and plans how partners and the team are brought along.

Needs work: Presents one option as obviously right, or ignores migration and communication.

### Communication

Strong: Keeps the discussion structured within the time, checks in with the interviewer and summarizes decisions.

Needs work: Runs out of time on details, or does not respond to hints.

After the mock: Write down the score for each criterion, the risk you missed during the design and how you would bring it up earlier next time.

Lessons: [Common API Security Risks](../../../modules/m05/api-security-risks/README.md), [Webhooks and Callbacks](../../../modules/m06/webhooks/README.md), [Request IDs, Logging and Observability](../../../modules/m06/observability/README.md), [Versioning and Evolution](../../../modules/m04/versioning/README.md)

## Navigation

[Guide](../../../README.md) · [Previous: Mid-level Mock Interview](../mid/README.md)
