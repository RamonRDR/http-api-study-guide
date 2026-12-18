"""Inventory Practice API: a local, deterministic HTTP API for learners.

Standard library only (Python 3.12+). It listens on 127.0.0.1 only, serves
fictional data from memory and resets every time it starts.

Run:  python practice-api/inventory_api.py --port 8080
Stop: press Ctrl+C in the same terminal.
"""
import argparse
import json
import re
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

API_VERSION = "0.1.0"
HOST = "127.0.0.1"
MAX_BODY = 1048576  # bytes; larger bodies close the connection unread
DATA_FILE = Path(__file__).resolve().parent / "data" / "inventory.json"
PRODUCT_PATH = re.compile(r"/products/([1-9][0-9]{0,8})")


def load_data(path=DATA_FILE):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def encode(payload):
    return json.dumps(payload, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode("utf-8")


def problem(status, title, detail):
    return {"type": "about:blank", "title": title, "status": status, "detail": detail}


class InventoryHandler(BaseHTTPRequestHandler):
    server_version = "InventoryPracticeAPI/" + API_VERSION
    sys_version = ""
    protocol_version = "HTTP/1.1"

    def route(self):
        """Return (allowed methods, resource payload or None) for the request path."""
        path = self.path.split("?", 1)[0]
        if path == "/health":
            return ("GET", "HEAD"), {"status": "ok", "apiVersion": API_VERSION}
        if path == "/products":
            products = self.server.data["products"]
            return ("GET", "HEAD"), {"items": products, "count": len(products)}
        match = PRODUCT_PATH.fullmatch(path)
        if match:
            product_id = int(match.group(1))
            for product in self.server.data["products"]:
                if product["id"] == product_id:
                    return ("GET", "HEAD"), product
            return ("GET", "HEAD"), None
        return None, None

    def send(self, status, payload, media_type="application/json", allow=None):
        body = encode(payload)
        self.send_response(status)
        self.send_header("Content-Type", media_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        if allow:
            self.send_header("Allow", ", ".join(allow))
        if self.close_connection:
            self.send_header("Connection", "close")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def version_string(self):
        return self.server_version

    def consume_body(self):
        """Read the whole framed request body; return False if the connection
        cannot safely be reused (chunked, invalid, oversized or short body)."""
        if self.headers.get("Transfer-Encoding") is not None:
            return False
        lengths = self.headers.get_all("Content-Length") or []
        if not lengths:
            return True
        if len(lengths) != 1 or not (lengths[0].isascii() and lengths[0].isdigit()):
            return False
        remaining = int(lengths[0])
        if remaining > MAX_BODY:
            return False
        while remaining:
            chunk = self.rfile.read(min(remaining, 65536))
            if not chunk:
                return False
            remaining -= len(chunk)
        return True

    def handle_method(self):
        # Request bodies are ignored, but must be consumed or the connection
        # closed, so leftover bytes are never parsed as the next request.
        if not self.consume_body():
            self.close_connection = True
        allowed, payload = self.route()
        if allowed is None:
            self.send(404, problem(404, "Not Found", "No resource matches this path."),
                      "application/problem+json")
        elif self.command not in allowed:
            self.send(405, problem(405, "Method Not Allowed",
                                   "This resource does not support " + self.command + "."),
                      "application/problem+json", allow=allowed)
        elif payload is None:
            self.send(404, problem(404, "Not Found", "No product has this id."),
                      "application/problem+json")
        else:
            self.send(200, payload)

    do_GET = do_HEAD = do_POST = do_PUT = do_PATCH = do_DELETE = do_OPTIONS = handle_method

    def log_message(self, format, *args):
        if self.server.verbose:
            sys.stderr.write("%s %s\n" % (self.log_date_time_string(), format % args))


class InventoryServer(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, port=0, data=None, verbose=False):
        super().__init__((HOST, port), InventoryHandler)
        # A fresh copy on every start: nothing persists between runs.
        self.data = json.loads(json.dumps(load_data() if data is None else data))
        self.verbose = verbose

    @property
    def url(self):
        return "http://%s:%d" % (HOST, self.server_address[1])


def start_in_thread(port=0):
    server = InventoryServer(port)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, thread


def main(argv=None):
    parser = argparse.ArgumentParser(description="Inventory Practice API (local, fictional data).")
    parser.add_argument("--port", type=int, default=8080, help="port on 127.0.0.1 (default 8080)")
    parser.add_argument("--quiet", action="store_true", help="do not log requests")
    args = parser.parse_args(argv)
    if not 0 <= args.port <= 65535:
        parser.error("port must be between 0 and 65535")
    try:
        server = InventoryServer(args.port, verbose=not args.quiet)
    except OSError as error:
        print("Could not listen on %s:%d: %s" % (HOST, args.port, error), file=sys.stderr)
        return 1
    print("Inventory Practice API %s listening on %s (Ctrl+C to stop)" % (API_VERSION, server.url), flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Stopped.")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
