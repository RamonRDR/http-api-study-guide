# Mid-level Mock Interview

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Complete a 45-minute Mid-level mock interview and self-assess with its rubric

## How to run this mock

Run the mock with a partner who plays the interviewer and reads this plan, or alone by recording yourself and answering out loud. Set a timer for each part and move on when it ends. The person being interviewed should not read the Look for notes or the rubric beforehand. Start a fresh Practice API (python practice-api/inventory_api.py) before the hands-on part; on Windows, type curl.exe. The command shown in the plan is checked by the guide.

The person being interviewed should not read the model answers beforehand either. A model answer is one good answer, not a text to memorize: where a part asks about your experience, tell your own story.

## Interview plan

Scenario: You are interviewing for a mid-level role on a team whose inventory API is used by a mobile app. The app is slow on poor networks and sometimes shows stale stock. The interviewer wants to see how you reason about caching, errors and retries.

Length: 45 minutes.

### 1. Warm-up · 5 min

Prompt: Describe an API you built or used recently and one problem you had with it.

Look for: A concrete example with the cause of the problem and what was done about it.

Model answer:

- I built an order API that a small shop uses to send orders to its warehouse. My part was the endpoint that receives the orders.
- The problem was duplicate orders. The logs showed two equal requests, a few seconds apart: the first one had worked, but its response was lost, and the client sent it again.
- We made the client send an Idempotency-Key, and the server now returns the stored result for a repeated key. We also added a test that sends the same request twice. The duplicates stopped, and we accepted the cost of storing the keys for one day.

### 2. Concepts from the question bank · 12 min

Prompt: The interviewer asks the three questions below, about four minutes each, and uses at least one follow-up.

Questions from the bank:

- [Mid-level 1 · How would you paginate a large collection, and when would you choose cursors over offsets?](../../questions/README.md)
- [Mid-level 2 · What are ETags for, and how do conditional requests use them?](../../questions/README.md)
- [Mid-level 5 · What is inside a JWT, and what must a server check before trusting one?](../../questions/README.md)

Look for: Answers that cover the key points in the question bank and connect them to the mobile app scenario.

### 3. Hands-on with curl · 18 min

Prompt: The app downloads the catalog on every launch. With a fresh Practice API, show with curl how the app could find out whether the catalog changed without downloading it again, and explain the response headers that make it work.

Look for: A first request shows the ETag and Cache-Control max-age; a second request sends If-None-Match with that ETag and gets 304 Not Modified with no body. The candidate explains max-age, revalidation and what changes for personalized data.

Model answer:

- First I request the catalog normally: curl -i http://127.0.0.1:8080/lab/cache/catalog. I get 200 with the body, an ETag with the value catalog-v1 in double quotes, and Cache-Control: public, max-age=300.
- For 300 seconds the app can use its copy without any request. After that the copy is stale, not wrong: the app asks whether it is still valid.
- The question is the command below, with the saved ETag in If-None-Match. The answer is 304 Not Modified without a body, so the app keeps its copy and starts a new period of 300 seconds. If the catalog had changed, the answer would be 200 with the new body and a new ETag.
- A 304 saves the download, not the round trip. On a poor network I would show the saved copy at once and revalidate in the background.
- For personalized data I would use private, so that shared caches do not store it, or no-store if it is sensitive. For stock, which changes fast, I would use no-cache: the copy can be stored but must be revalidated before each use.

Check on the Practice API, status 304:

```bash
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

### 4. Design discussion · 10 min

Prompt: Design how the app should send a stock adjustment over an unreliable network: the request, the error responses and the retry rules.

Questions from the bank:

- [Mid-level 4 · How should a client retry failed requests without making things worse?](../../questions/README.md)
- [Mid-level 8 · How would you design consistent error responses, and when do you use 400 versus 422?](../../questions/README.md)

Look for: An idempotent request or an Idempotency-Key, problem details errors that separate 400 from 422, and retries only for temporary failures with backoff, jitter and Retry-After.

Model answer:

- Assumptions: the app must work offline for some minutes, and a lost adjustment is as bad as a duplicate one. The names below are my proposal, not endpoints of the Practice API.
- Request: POST /products/3/adjustments with the change, such as minus 2, and the reason. The app creates one Idempotency-Key per adjustment and saves both on the device before sending. Every attempt, even after a restart, uses the same key.
- Server: it saves the key, the adjustment and the new quantity in one transaction. A repeated key with the same body returns the first result. The same key with another body is an error.
- Errors: always application/problem+json with a stable type. 400 for broken JSON or a missing key, 404 for an unknown product, 409 when the stock would become negative and 422 for a value that breaks a rule, naming the field.
- Retries: only for timeouts, connection failures, 429, 502, 503 and 504. Wait 1, 2, 4 seconds and so on, with jitter and a maximum, and obey Retry-After when it is present. After some attempts, keep the adjustment in the queue and tell the user that it is pending. For the other 4xx, stop and show what must be corrected.
- Trade-off: I send the change and not the final quantity. A PUT with the final quantity is idempotent, but two devices could overwrite each other, so it would need If-Match. The cost of my choice is storing the keys for longer than the app can keep trying.

## Scoring rubric

Score each criterion from 0 to 3: 3 matches the strong description, 2 is close to it, 1 shows only part of it and 0 matches the needs-work description. A total of 9 or more out of 12 means you are ready for this level.

### Technical accuracy

Strong: Caching, conditional requests, errors and retries are described correctly, with the right status codes.

Needs work: Mixes up no-cache and no-store, or retries non-idempotent requests blindly.

### Communication

Strong: Structures answers, states assumptions and adapts when the interviewer pushes back.

Needs work: Jumps between ideas or does not notice when an answer misses the scenario.

### Working with curl

Strong: Uses curl to prove each claim, reading headers such as ETag, Cache-Control and Retry-After.

Needs work: Describes behaviour without checking it, or misreads the headers.

### Design judgement

Strong: Weighs trade-offs for the mobile client, such as bandwidth, battery and consistency, and picks a clear option.

Needs work: Gives a single answer without trade-offs, or cannot decide.

After the mock: Write down the score for each criterion and one design decision you would explain differently next time, with the reason.

Lessons: [Pagination](../../../modules/m04/pagination/README.md), [ETags and Conditional Requests](../../../modules/m06/conditional-requests/README.md), [Retries and Exponential Backoff](../../../modules/m06/retries-backoff/README.md), [Designing Consistent Errors](../../../modules/m04/error-design/README.md)

## Navigation

[Guide](../../../README.md) · [Previous: Junior Mock Interview](../junior/README.md) · [Next: Senior Mock Interview](../senior/README.md)
