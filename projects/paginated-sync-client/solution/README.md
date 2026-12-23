# Paginated Sync Client: reference solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## How to use this page

Finish your own sync.py first. This is one complete answer, not the only one: compare the facts and the reasons, not the wording.

## The pages by hand

| Request | Products | Next |
| --- | --- | --- |
| /products?limit=2 | 1, 2 | next has a URL with a cursor |
| the URL in next | 3, 4 | next has another URL |
| the URL in next | 5, 6 | next is null: stop |

The cursor belongs to the server. It looks like encoded text today, but its format can change at any time, so the client copies the URL and never builds one.

## Why the second catalog answer has no body

The first answer carries the catalog and ETag: "catalog-v1". The client keeps both. The second request sends that value in If-None-Match. The server sees that nothing changed and answers 304 without a body, and the client goes on using the copy it kept.

## The script

The same code is in [sync.py](sync.py):

```python
"""Reference solution: follow the product pages, then revalidate the catalog."""
import json
import sys
from urllib.error import HTTPError, URLError
from urllib.request import ProxyHandler, Request, build_opener

BASE = "http://127.0.0.1:8080"
TIMEOUT = 5  # seconds, for every request
# The server is local, so any proxy configured on this computer is ignored.
opener = build_opener(ProxyHandler({}))


def get(path, etag=None):
    """Return (status, headers, body); stop on anything but 200 or an expected 304."""
    headers = {"If-None-Match": etag} if etag else {}
    try:
        with opener.open(Request(BASE + path, headers=headers), timeout=TIMEOUT) as response:
            status, received, body = response.status, response.headers, response.read()
    except HTTPError as error:
        # urllib raises an error for 304 too, although here it is good news.
        with error:
            status, received, body = error.code, error.headers, b""
    except (URLError, TimeoutError) as error:
        sys.exit("no answer for %s: %s" % (path, error))
    if status != 200 and not (status == 304 and etag):
        sys.exit("unexpected status %d for %s" % (status, path))
    return status, received, body


def product_ids():
    """Follow next until it is null; return (number of pages, ids)."""
    pages, ids, path = 0, [], "/products?limit=2"
    while path:
        page = json.loads(get(path)[2])
        pages += 1
        ids += [item["id"] for item in page["items"]]
        path = page["next"]
    return pages, ids


def main():
    pages, ids = product_ids()
    catalog = "/lab/cache/catalog"
    _, headers, stored = get(catalog)
    status, _, body = get(catalog, headers["ETag"])
    if status == 200:
        stored = body  # it changed: replace the copy; after a 304, keep it
    print("pages: %d" % pages)
    print("products: " + ", ".join(str(number) for number in ids))
    print("catalog: " + ("not modified (304)" if status == 304 else "changed (200)"))


if __name__ == "__main__":
    main()
```

Run it from the repository folder with a fresh server running:

```bash
python projects/paginated-sync-client/solution/sync.py
```

```text
pages: 3
products: 1, 2, 3, 4, 5, 6
catalog: not modified (304)
```

## Decisions in the code

- The loop ends when next is null, so it works with any number of pages.
- A 304 is accepted only when the request sent an ETag. In any other place it is unexpected and stops the run.
- Every error ends with a short message and an exit code different from zero, so another program can notice it.
- Nothing is printed until all requests have worked, so a failure never leaves a report that looks complete.

## Other good answers

Reading the Link header instead of next is just as good. So is a script without functions, if it still follows the links, uses a timeout on every request and stops on unexpected statuses.

## Navigation

[Back to the project](../README.md)
