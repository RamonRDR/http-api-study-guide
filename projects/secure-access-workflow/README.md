# Secure Access Workflow

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Exercise token-protected operations and explain each 401 and 403

## Prerequisites

[Bearer Tokens](../../modules/m05/bearer-tokens/README.md).

Start a fresh Practice API (python practice-api/inventory_api.py) before the validation: the commands assume the original data and unused counters, and run in the order shown. On Windows, type curl.exe; the commands are written for bash, so use Git Bash or WSL with Windows PowerShell 5.1.

## Scenario

The security review of the inventory admin tools asks for evidence that the API tells missing, invalid and insufficient credentials apart. You will exercise the protected resources with the published practice credentials and explain every 401 and 403 from the response itself.

## Instructions

Run the validation commands in order and fill access.md with one row per request: the credential sent (none, reader token, unknown token, admin token or API key), the status, the WWW-Authenticate header if any, and the problem detail.

For each 401, say whether the client should send credentials or replace them. For each 403, name the missing scope and say why retrying with the same credential cannot work.

Describe how a real client would keep a token out of logs, shell history and screenshots, and how it would react to error="invalid_token".

## Expected results

Two 401s, two 403s and two successes:

```text
Step   Status   Media type
1      401      application/problem+json
2      200      application/json
3      401      application/problem+json
4      403      application/problem+json
5      200      application/json
6      403      application/problem+json
```

The reader token is accepted at /lab/whoami with `{"scheme":"Bearer","scopes":["read"],"subject":"reader"}` but refused at /lab/admin with `{"detail":"This credential does not have the admin scope.","status":403,"title":"Forbidden","type":"about:blank"}` and WWW-Authenticate: Bearer realm="practice-api", error="insufficient_scope", scope="admin". The admin token returns `{"scheme":"Bearer","scopes":["read","admin"],"subject":"admin"}`.

## Validation

Run these commands and compare each status and media type with the table in Expected results. Any difference means your notes or your environment need a second look; restart the server and run them again from the top.

```bash
curl -i http://127.0.0.1:8080/lab/whoami
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/whoami
curl -i -H 'Authorization: Bearer practice-token-unknown' http://127.0.0.1:8080/lab/whoami
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/admin
curl -i -H 'Authorization: Bearer practice-token-admin' http://127.0.0.1:8080/lab/admin
curl -i -H 'X-API-Key: practice-key-0001' http://127.0.0.1:8080/lab/admin
```

When you finish, compare your work with the [reference solution](solution/README.md).

## Rubric

Score each criterion as 0 (missing), 1 (partial) or 2 (complete); 8 or more out of 10 passes.

- Each request is recorded with credential, status, WWW-Authenticate and detail.
- Every 401 is explained as missing or invalid authentication, with the right client reaction.
- Every 403 is explained as an authorization decision with the missing scope named.
- Token handling advice covers logs, history and screenshots.
- Only the published practice credentials appear in the work.

## Safety

Work only against the local Practice API on 127.0.0.1 with its fictional data. Do not point these commands at real services, and do not paste real credentials into your notes.

The tokens and the API key here are published, fictional practice values that only the local server accepts. Never reuse their pattern for real secrets.

## Navigation

[Guide](../../README.md) · [Previous: Paginated Sync Client](../paginated-sync-client/README.md) · [Next: Resilient Integration](../resilient-integration/README.md)
