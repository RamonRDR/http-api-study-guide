# Python urllib as an HTTP Client

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Send requests and handle error responses with Python urllib

## Prerequisites

[PowerShell HTTP Clients](../powershell-clients/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data and unused counters. Quote URLs that contain ? or & so the shell passes them unchanged.

## Concepts

Python's standard library can call HTTP APIs without installing anything: urllib.request builds and sends requests, json converts bodies, and urllib.error.HTTPError carries 4xx and 5xx answers. Popular third-party libraries are friendlier, but urllib is always available, which is why this guide's own checks use it.

Three habits make a client reliable: always pass a timeout, send Accept and Content-Type explicitly, and handle HTTPError, which is raised for every 4xx and 5xx but still has the status, the headers and the problem details body. The opener below also ignores proxy settings, because a proxy cannot reach your 127.0.0.1.

## Examples

Save this program as client.py and run it while a fresh Practice API is running. It reads a product, reads a missing one, creates one and deletes it again. Run the Python commands from the repository root; on Windows, type py if python is not found.

```python
import json
from urllib.error import HTTPError
from urllib.request import ProxyHandler, Request, build_opener

BASE = "http://127.0.0.1:8080"
opener = build_opener(ProxyHandler({}))  # local practice: ignore proxy settings


def call(method, path, body=None):
    data = None if body is None else json.dumps(body).encode("utf-8")
    headers = {"Accept": "application/json"}
    if data is not None:
        headers["Content-Type"] = "application/json"
    request = Request(BASE + path, data=data, method=method, headers=headers)
    try:
        with opener.open(request, timeout=5) as response:
            raw = response.read()
            return response.status, json.loads(raw) if raw else None
    except HTTPError as error:  # 4xx and 5xx arrive as exceptions
        with error:
            return error.code, json.loads(error.read())


status, product = call("GET", "/products/1")
print(status, product["name"], product["quantity"])
status, problem = call("GET", "/products/99")
print(status, problem["detail"])
status, created = call("POST", "/products", {"sku": "TOL-003", "name": "Cable crimper",
                                             "category": "tools", "priceCents": 2990, "quantity": 25})
print(status, created["id"], created["name"])
status, _ = call("DELETE", "/products/%d" % created["id"])
print(status)
```

```bash
python client.py
```

## Expected results

Each line shows the status and a few fields:

```text
200 USB-C cable 1 m 120
404 No product has this id.
201 7 Cable crimper
204
```

The 404 did not stop the program: HTTPError was caught and its body read as problem details. The DELETE answers 204 with no body, so call returns None for it.

## Common errors

Forgetting the timeout, so a stuck server blocks the program forever. Treating HTTPError as fatal instead of reading its status and body. Reading the body twice. Encoding the body as a str instead of bytes. Letting a system proxy intercept requests meant for 127.0.0.1.

## Safety

Keep tokens out of source code: read them from environment variables and never print the Authorization header. When you move from this local API to real services, verify HTTPS certificates; never disable verification to make an error go away.

## Guided activity

Extend client.py with a function that lists products with limit=2 and follows next until it is null, printing each id; then make call retry once after one second when it gets 503. Test the retry against /lab/flaky.

## Summary

urllib.request, json and HTTPError are enough for a complete JSON client: set a timeout, send explicit headers, catch HTTPError for 4xx and 5xx, and handle empty bodies such as 204.

## Navigation

[Guide](../../../README.md) · [Previous: PowerShell HTTP Clients](../powershell-clients/README.md) · [Next: Inspecting Traffic in Browser DevTools](../browser-devtools/README.md)
