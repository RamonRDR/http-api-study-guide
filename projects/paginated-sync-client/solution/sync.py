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
