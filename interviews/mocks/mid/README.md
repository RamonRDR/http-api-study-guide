# Mid-level Mock Interview

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Complete a 45-minute Mid-level mock interview and self-assess with its rubric

## How to run this mock

Run the mock with a partner who plays the interviewer and reads this plan, or alone by recording yourself and answering out loud. Set a timer for each part and move on when it ends. The person being interviewed should not read the Look for notes or the rubric beforehand. Start a fresh Practice API (python practice-api/inventory_api.py) before the hands-on part; on Windows, type curl.exe. The command shown in the plan is checked by the guide.

## Interview plan

Scenario: You are interviewing for a mid-level role on a team whose inventory API is used by a mobile app. The app is slow on poor networks and sometimes shows stale stock. The interviewer wants to see how you reason about caching, errors and retries.

Length: 45 minutes.

### 1. Warm-up · 5 min

Prompt: Describe an API you built or used recently and one problem you had with it.

Look for: A concrete example with the cause of the problem and what was done about it.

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
