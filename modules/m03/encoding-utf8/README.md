# Character Encoding and UTF-8

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Send and read non-ASCII text correctly as UTF-8

## Prerequisites

[Numbers, Dates and Null in JSON](../json-pitfalls/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data. The /lab/echo resource exists only for practice: it reports how the server parsed the body you sent and changes nothing.

## Concepts

JSON exchanged between systems must be UTF-8 (RFC 8259). UTF-8 stores ASCII characters in one byte and others in two to four, so Content-Length counts bytes, not characters: força has five characters and six bytes.

The application/json media type has no charset parameter; a charset=utf-8 parameter is tolerated, but this API refuses any other charset with 415. Bytes that are not valid UTF-8, such as text saved as Latin-1, make the body invalid JSON, and the API answers 400.

In a URL-encoded form, non-ASCII characters are sent as percent-encoded UTF-8 bytes: ç becomes %C3%A7.

## Examples

Echo a UTF-8 document and a form field, then send a file saved as Latin-1 with and without a charset. The file latin1.json holds the same document as the first command, saved in Latin-1. On Windows, type curl.exe and send JSON bodies from a file saved as UTF-8, as in the POST lesson; Windows PowerShell 5.1 can strip the inner quotes of -d arguments. Save that file as UTF-8 without a byte order mark: this API rejects a leading byte order mark as invalid JSON.

```bash
curl -i -H 'Content-Type: application/json' -d '{"name":"Cabo de força"}' http://127.0.0.1:8080/lab/echo
curl -i --data-urlencode 'name=Cabo de força' http://127.0.0.1:8080/lab/echo
curl -i -H 'Content-Type: application/json' --data-binary @latin1.json http://127.0.0.1:8080/lab/echo
curl -i -H 'Content-Type: application/json; charset=iso-8859-1' --data-binary @latin1.json http://127.0.0.1:8080/lab/echo
```

## Expected results

The JSON echo shows 24 characters sent as 25 bytes:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 77
Cache-Control: no-store

{"json":{"name":"Cabo de força"},"length":25,"mediaType":"application/json"}
```

The form echo returns `{"fields":{"name":["Cabo de força"]},"mediaType":"application/x-www-form-urlencoded"}`. The Latin-1 file returns HTTP/1.1 400 Bad Request with `{"detail":"Request body is not valid JSON.","status":400,"title":"Bad Request","type":"about:blank"}`, and with charset=iso-8859-1 it returns 415 with `{"detail":"Send text as UTF-8.","status":415,"title":"Unsupported Media Type","type":"about:blank"}`.

## Common errors

Computing Content-Length from the number of characters. Saving request files in the editor's legacy encoding. Adding a byte order mark. Declaring a charset that does not match the bytes. Percent-encoding text twice.

## Safety

Encoding bugs can corrupt names and addresses silently; test with non-ASCII fictional data, never with real records.

## Guided activity

Send a fictional product name with an accented letter to /lab/echo and predict the length before you look. Then save the same document in another encoding with your editor, send it with --data-binary and explain the status.

## Summary

Send JSON as UTF-8 without a byte order mark; Content-Length counts bytes, and other encodings make this API answer 400 or 415.

## Navigation

[Guide](../../../README.md) · [Previous: Numbers, Dates and Null in JSON](../json-pitfalls/README.md) · [Next: Content Types and Negotiation](../content-negotiation/README.md)
