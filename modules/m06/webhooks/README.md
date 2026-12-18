# Webhooks and Callbacks

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain webhook delivery, signatures and duplicate handling

## Prerequisites

[Retries and Exponential Backoff](../retries-backoff/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data and unused counters. Quote URLs that contain ? or & so the shell passes them unchanged.

## Concepts

A webhook reverses the usual direction: instead of your client polling an API, the provider sends an HTTP POST to a URL you registered when an event happens, such as stock running low or a payment succeeding. Your endpoint is a small API whose client is the provider.

```text
provider                                receiver (your API)
event happens
POST /webhooks  ----------------------> verify signature over the raw body
  Webhook-Id, Webhook-Timestamp,        reject old timestamps
  Webhook-Signature                     skip ids already processed
                <---------------------- 2xx quickly, process later
no 2xx? retry later with backoff        so duplicates will arrive
```

Anyone who learns the URL can post to it, so the provider signs each delivery. A common scheme is an HMAC-SHA256 over the event id, a timestamp and the raw body, with a secret shared only by the provider and you. The receiver recomputes the signature over the exact bytes it received, compares in constant time, and rejects old timestamps to stop replays. Delivery is at least once: when the provider gets no 2xx in time it sends the event again, so receivers store processed ids and ignore duplicates, answer quickly and do the slow work later.

```text
signed text  evt_0001.1798200000.{"type":"stock.low","productId":3,"quantity":4}
key          practice-webhook-secret (published practice value)
signature    sha256=6f38f1604f8186a5669383221d34611e0f5a4b3aaf309baffa98b3a907e2b28f  (HMAC-SHA256, hex)
```

## Examples

Act as the provider: deliver a signed event, deliver it again, deliver a changed body with the old signature, and deliver without a signature. The practice receiver checks the signature and the id but not the age of the timestamp, so that these fixed examples keep working. These commands are written for bash. PowerShell 7.3 or later passes the single-quoted values with their inner double quotes unchanged to curl.exe; Windows PowerShell 5.1 removes those inner quotes, so use Git Bash or WSL there.

```bash
curl -i -H 'Content-Type: application/json' -H 'Webhook-Id: evt_0001' -H 'Webhook-Timestamp: 1798200000' -H 'Webhook-Signature: sha256=6f38f1604f8186a5669383221d34611e0f5a4b3aaf309baffa98b3a907e2b28f' -d '{"type":"stock.low","productId":3,"quantity":4}' http://127.0.0.1:8080/lab/webhooks
curl -i -H 'Content-Type: application/json' -H 'Webhook-Id: evt_0001' -H 'Webhook-Timestamp: 1798200000' -H 'Webhook-Signature: sha256=6f38f1604f8186a5669383221d34611e0f5a4b3aaf309baffa98b3a907e2b28f' -d '{"type":"stock.low","productId":3,"quantity":4}' http://127.0.0.1:8080/lab/webhooks
curl -i -H 'Content-Type: application/json' -H 'Webhook-Id: evt_0001' -H 'Webhook-Timestamp: 1798200000' -H 'Webhook-Signature: sha256=6f38f1604f8186a5669383221d34611e0f5a4b3aaf309baffa98b3a907e2b28f' -d '{"type":"stock.low","productId":3,"quantity":40}' http://127.0.0.1:8080/lab/webhooks
curl -i -H 'Content-Type: application/json' -H 'Webhook-Id: evt_0001' -H 'Webhook-Timestamp: 1798200000' -d '{"type":"stock.low","productId":3,"quantity":4}' http://127.0.0.1:8080/lab/webhooks
```

## Expected results

The first delivery returns `{"duplicate":false,"id":"evt_0001","type":"stock.low"}` and the repeat returns `{"duplicate":true,"id":"evt_0001","type":"stock.low"}`: the receiver recognised the id. Changing one number in the body breaks the signature:

```text
HTTP/1.1 403 Forbidden
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 100
Cache-Control: no-store

{"detail":"Webhook signature does not match.","status":403,"title":"Forbidden","type":"about:blank"}
```

Without a signature header the delivery is refused with 400 before any check of its content.

## Common errors

Verifying the signature over re-serialised JSON instead of the raw bytes. Comparing signatures with a normal string comparison. Doing slow work before answering, so the provider times out and sends duplicates. Processing the same event twice. Ignoring the timestamp, which lets a captured delivery be replayed later.

## Safety

The secret here is published practice data; a real webhook secret must stay out of code and logs and be rotated if exposed. Only register webhook URLs you control, use HTTPS, and never point a provider at someone else's server.

## Guided activity

Design the receiver for a stock.low event: list the checks in order, the status code for each failure, where you store processed ids and for how long, and what work happens after the 2xx. Then explain how a five-minute timestamp tolerance limits replay attacks.

## Summary

Webhooks are POSTs from the provider to you; verify an HMAC over the raw body, reject old timestamps, answer 2xx fast and deduplicate by event id because deliveries repeat.

## Navigation

[Guide](../../../README.md) · [Previous: Retries and Exponential Backoff](../retries-backoff/README.md) · [Next: Request IDs, Logging and Observability](../observability/README.md)
