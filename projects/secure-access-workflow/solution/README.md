# Secure Access Workflow: reference solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## How to use this page

Finish your own access.md first. This is one complete answer, not the only one: compare the facts and the reasons, not the wording.

## The six requests

| Step and path | Credential | Status | WWW-Authenticate | Detail or answer |
| --- | --- | --- | --- | --- |
| 1 /lab/whoami | None | 401 | `Basic realm="practice-api", Bearer realm="practice-api"` | Send credentials to use this resource. |
| 2 /lab/whoami | Reader token | 200 | Not sent | Subject reader, scope read |
| 3 /lab/whoami | Unknown token | 401 | `Bearer realm="practice-api", error="invalid_token"` | This token is not valid. |
| 4 /lab/admin | Reader token | 403 | `Bearer realm="practice-api", error="insufficient_scope", scope="admin"` | This credential does not have the admin scope. |
| 5 /lab/admin | Admin token | 200 | Not sent | Subject admin, scopes read and admin |
| 6 /lab/admin | API key | 403 | Not sent | This credential does not have the admin scope. |

## What to do with each 401

- Step 1: send credentials. There were none, and the header lists the accepted schemes, Basic and Bearer.
- Step 3: replace the credentials. A token was sent, but the server does not accept it: it may be wrong, expired or revoked. Sending the same token again gives the same answer.

## Why retrying a 403 cannot work

In steps 4 and 6 the server knows who is calling and has already decided: the admin scope is missing. The reader token has only read, and the API key does not have admin either. The same credential always has the same scopes, so the answer cannot change. The client must stop and ask the owner of the API for access, or use a credential that was given that scope.

## How to keep a token private

- Logs: never log the Authorization or X-API-Key header. Replace the value with a fixed word before writing the line, and never put a token in a URL.
- Shell history: do not type a real token in a command. Read it from a file that only you can open, or from the secret store of your system.
- Screenshots and tickets: hide the header before sharing. curl -v prints the token that you sent.
- If a token was exposed, revoke it and create another. Deleting the message is not enough.

## How a client reacts to invalid_token

1. Stop using the token and remove it from memory.
2. Get a new one once: with a refresh, a new login or the program that issues tokens.
3. Repeat the original request once with the new token.
4. If the answer is 401 again, stop and tell the person. A loop of attempts can block the account.

## Other good answers

Other ways to store a token are fine if they keep it out of the command line, the code, the logs and the URL. A good answer always separates the two cases: a 401 is about who you are, a 403 is about what you may do.

## Navigation

[Back to the project](../README.md)
