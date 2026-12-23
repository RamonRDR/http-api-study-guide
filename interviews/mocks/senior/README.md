# Senior Mock Interview

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Complete a 60-minute Senior mock interview and self-assess with its rubric

## How to run this mock

Run the mock with a partner who plays the interviewer and reads this plan, or alone by recording yourself and answering out loud. Set a timer for each part and move on when it ends. The person being interviewed should not read the Look for notes or the rubric beforehand. Start a fresh Practice API (python practice-api/inventory_api.py) before the hands-on part; on Windows, type curl.exe. The command shown in the plan is checked by the guide.

The person being interviewed should not read the model answers beforehand either. A model answer is one good answer, not a text to memorize: where a part asks about your experience, tell your own story.

## Interview plan

Scenario: You are interviewing for a senior role. The inventory API is becoming a public platform: partners receive stock webhooks and a second version of the API is planned. The interviewer wants to see how you handle an incident, security and long-term design.

Length: 60 minutes.

### 1. Warm-up · 5 min

Prompt: Describe a production incident you helped resolve: what you saw first, what you checked and what changed afterwards.

Look for: A structured story with evidence, a root cause and a lasting fix, not only a quick patch.

Model answer:

- What I saw first: an alert that 20 percent of the checkout requests were answered with 504. Customers could not pay for about 25 minutes.
- What I checked: the errors began ten minutes after a release. The traces showed the time inside the shipping service, and our workers were all waiting for it, because the new call had no timeout.
- What we did: first we went back to the previous version, and the checkout recovered. Then we separated the trigger, a slow shipping service, from the cause, a call without a limit.
- What changed: every outgoing call has a timeout by default, the checkout shows a fixed shipping price when the service fails, and a test in CI makes the dependency slow on purpose. My mistake was to approve the review without asking about the timeout, so that question is now in our checklist.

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

Model answer:

- I reproduce before I propose. The command below sends the same delivery, with an id and a timestamp and no signature. The answer is 400 with application/problem+json, and the detail asks for a Webhook-Signature of sha256= and 64 hex digits.
- So the receiver works: it refuses a delivery that it cannot authenticate. The cause is in the partner's sender. A present but wrong signature would get 403, which helps to separate the two cases.
- What the partner changes: calculate an HMAC-SHA256 with the shared secret over the id, a dot, the timestamp, a dot and the exact bytes of the body. Sign the bytes that are sent, not JSON that is written again afterwards. After a failure, send again with the same id and a new timestamp and signature.
- What our side changes: publish an example with a secret, a body and the expected signature, so partners can test alone. Compare in constant time, refuse timestamps older than five minutes, store the processed ids and answer 2xx before the slow work. The practice receiver does not check the age, so in production I would add that check.
- Rollout: never accept unsigned deliveries in the meantime. The partner tests against the test receiver, we send the secret through a safe channel, and then they send the lost events again. The ids make that safe. I watch the rate of 400 and 403 for this partner until it stays at zero.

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

Model answer:

- Questions first: how many partners and requests per second, which of them only read, why version 1 is not enough, and how long partners need to change. I assume 50 partners, a breaking change in the price format and partners that release once per quarter.
- Versioning: /v2 in the path, because it is easy to see, route and measure. The cost is that addresses change. Both versions share the same business rules and differ only in the outer layer. New optional fields do not create a version 3, and an OpenAPI diff in CI stops accidental breaks.
- Deprecation: announce version 2 with a migration guide, keep version 1 for 12 months, and send the Deprecation and Sunset headers. Each month I look at who still calls version 1 and contact them. I turn it off after the date and only when the use is known, with short planned interruptions before the end.
- Authentication: OAuth 2.0 client credentials, because there is no user, only a partner's server. Each partner has its own client, short tokens and scopes such as inventory:read and inventory:write. The API checks the signature, issuer, audience, expiration and scope, and also that the data belongs to that partner. Compared with an API key it needs an authorization server, but access is short and easy to revoke.
- Limits: a limit per partner, not per IP address, for example 10 requests per second with short bursts, and a lower one for writes. Above it, 429 with Retry-After. The counters live in a shared store, because there are several servers. If that store fails, I let reads pass and alert.
- Observability: an X-Request-ID in every response, log line and error, and traces between services. Metrics per version and per partner: rate, errors, p95 and p99 latency, and age of the oldest webhook not delivered. The alerts follow a target that partners know, such as 99.9 percent of successful reads. Tokens and personal data stay out of the logs.

### 5. Wrap-up · 5 min

Prompt: Name the two biggest risks in your design and how you would reduce them in the first month.

Look for: Honest, specific risks with measurable first steps, such as a contract test suite or an alert on webhook failures.

Model answer:

- Risk 1: partners do not leave version 1, and we maintain two versions for years. In the first month I publish the migration guide, measure the use per partner and move two volunteer partners. The sign of success is two partners in production on version 2.
- Risk 2: webhooks fail in silence, and partners sell stock that does not exist. In the first month I create an alert for events not delivered after 15 minutes, a way to send them again, and an endpoint where partners compare their stock with ours.
- I would also say what I am not sure about: the limit of 10 requests per second is a guess until I see one month of real traffic.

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
