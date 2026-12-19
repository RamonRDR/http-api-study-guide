# Junior Mock Interview

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Complete a 30-minute Junior mock interview and self-assess with its rubric

## How to run this mock

Run the mock with a partner who plays the interviewer and reads this plan, or alone by recording yourself and answering out loud. Set a timer for each part and move on when it ends. The person being interviewed should not read the Look for notes or the rubric beforehand. Start a fresh Practice API (python practice-api/inventory_api.py) before the hands-on part; on Windows, type curl.exe. The command shown in the plan is checked by the guide.

## Interview plan

Scenario: You are interviewing for a junior back-end role on a small team that maintains an inventory API. The interviewer wants to see that you understand requests and responses and can use curl calmly.

Length: 30 minutes.

### 1. Warm-up · 5 min

Prompt: Introduce yourself in one minute, then explain to a non-technical person what an API is.

Look for: A short, plain explanation: one program asks another for data or an action through agreed requests and responses, with an everyday example.

### 2. Concepts from the question bank · 10 min

Prompt: The interviewer asks the three questions below, about three minutes each, and may use their follow-ups.

Questions from the bank:

- [Junior 2 · What is the difference between GET and POST?](../../questions/README.md)
- [Junior 4 · What is the difference between 401 Unauthorized and 403 Forbidden?](../../questions/README.md)
- [Junior 7 · What is the difference between the Content-Type and Accept headers?](../../questions/README.md)

Look for: Answers that cover the key points listed for each question in the question bank, using correct terms.

### 3. Hands-on with curl · 12 min

Prompt: With a fresh Practice API running, create a new product for a cable crimper with curl, then read it back. Explain each status code and header you rely on.

Look for: The create request sends JSON and gets 201 Created with a Location header pointing to /products/7; the candidate then requests that URL and gets 200, and explains why POST was the right method.

Check on the Practice API, status 201:

```bash
curl -s --json '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### 4. Wrap-up · 3 min

Prompt: Summarize what you did in two sentences and ask the interviewer one question about the team or the API.

Look for: A clear summary and a genuine question, for example how the API is tested or how errors are reported.

## Scoring rubric

Score each criterion from 0 to 3: 3 matches the strong description, 2 is close to it, 1 shows only part of it and 0 matches the needs-work description. A total of 9 or more out of 12 means you are ready for this level.

### Technical accuracy

Strong: Methods, status codes and headers are named and used correctly.

Needs work: Confuses methods or status classes, or guesses without checking.

### Communication

Strong: Explains in plain words, thinks aloud and checks understanding.

Needs work: Long silences or jargon without explanation.

### Working with curl

Strong: Writes the curl command without help, reads the status line and headers with -i and fixes mistakes from the error body.

Needs work: Cannot form the request, or ignores the response when it fails.

### Learning attitude

Strong: Says what they do not know and how they would find out, for example in the docs or with a quick request.

Needs work: Bluffs, or gives up without proposing a next step.

After the mock: Write down the score for each criterion, the question you found hardest and one lesson to revisit before the next attempt.

Lessons: [Your First Requests with curl](../../../modules/m00/first-requests/README.md), [POST](../../../modules/m01/post/README.md), [2xx Success](../../../modules/m02/success-codes/README.md), [Authentication vs Authorization](../../../modules/m05/authn-vs-authz/README.md)

## Navigation

[Guide](../../../README.md) · [Previous: Technical Interview Questions](../../questions/README.md) · [Next: Mid-level Mock Interview](../mid/README.md)
