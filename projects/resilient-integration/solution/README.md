# Resilient Integration: reference solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## How to use this page

Finish your own design.md first. This is one complete answer, not the only one: compare the facts and the reasons, not the wording.

## What each command proves

| Steps | Observed | What it proves |
| --- | --- | --- |
| 1, 2 | 201 twice, both with id 7; the second has Idempotent-Replayed: true | A repeated POST with the same key and body creates one product. |
| 3 | 422 | A key belongs to one request. Another body needs another key. |
| 4 | curl exit code 28, no status | The client gave up. It does not know if the server finished. |
| 5, 6, 7 | 503, 503, 200 | A temporary failure ends if the client waits and tries again. |
| 8, 9 | duplicate false, then true | The same event can arrive twice, and its id shows that it is the same. |

## Idempotency keys

- The client creates a random UUID when the order is confirmed, before the first attempt, and saves it with the order and the exact body.
- Every retry of that order sends the same key and the same body, even after the client restarts.
- Another order, or a changed body, gets a new key.
- The client keeps the key for 24 hours and stops retrying before that. The real limit is the time that the server remembers keys, so confirm it with the provider.

## Timeouts and retries

| Call | Connect timeout | Total timeout |
| --- | --- | --- |
| Read products | 2 s | 5 s |
| Create a product | 2 s | 10 s |
| Answer a webhook | Not used | Answer in less than 2 s |

These numbers are a starting point. Adjust them with the response times that you measure.

- Retry: connection errors, timeouts, 408, 429, 502, 503 and 504. A POST is retried only with its key.
- Never retry: 400, 401, 403, 404, 409, 412, 415 and 422. The request or the credential is wrong, and sending it again repeats the mistake.
- Limit: five attempts in total, the first one and four retries.
- Wait: the base is 0.5, 1, 2 and 4 seconds, with a cap of 8 seconds. Jitter picks a random time between zero and that base, so many clients do not return together.
- With Retry-After, wait at least the time that the server asked for, even when it is longer than the cap. If it is longer than 60 seconds, leave the order for a later job.
- After the last attempt, mark the order as pending and alert a person. Do not invent a result.

## Webhooks

1. Check the signature over the raw body, and refuse an old timestamp.
2. In one database transaction, insert the Webhook-Id in a table with a unique constraint and save the event in a queue table.
3. If the id already exists, answer 200 and do nothing else.
4. If it is new, answer 200 and let another process handle the queue.

Store the id, the event type, the time it arrived and whether it was processed. Keep the ids for 30 days, or longer if the provider can repeat a delivery after that. Saving the id and the event together matters: if only the id were saved and the program stopped, the event would be lost.

## Sequence for one order

```text
client                                   inventory API
create key K, save it with the order
POST /products, key K  ----------------> creates product 7
timeout: no answer  x------------------- 201 is lost
wait with jitter
POST /products, key K  ----------------> finds K, creates nothing
                    <------------------- 201, id 7, Idempotent-Replayed: true
save id 7 in the order

                    <------------------- webhook evt_0001, stock.low
save evt_0001 and the event together
200  ----------------------------------> delivered
process the event from the queue

                    <------------------- webhook evt_0001 again
evt_0001 already exists: do nothing
200  ----------------------------------> delivered
```

In the lab, the timeout comes from /lab/slow and not from the POST. The diagram joins both results to show the real case.

## Other good answers

Other numbers are fine if they are concrete and you can explain them. The design must keep four ideas: one key per operation, a timeout on every call, retries only for temporary failures with a limit, and an event id that is stored before the event is processed.

## Navigation

[Back to the project](../README.md)
