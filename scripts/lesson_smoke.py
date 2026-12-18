"""Shared engine for module example smokes. Not a compatibility certification.

A module smoke lists, per lesson, the curl commands published in that lesson
with their expected results. Each lesson runs in order on a freshly started
Practice API (an ephemeral loopback port replaces 8080), once with urllib and
once with curl. Commands are parsed, never passed to a shell; only a small,
reviewed subset of curl options is accepted.
"""
import os
from pathlib import Path
import platform
import shlex
import shutil
from urllib.parse import quote

from scripts.http_smoke import TIMEOUT, curl_name, curl_version
from scripts.practice_api_smoke import check, curl_call, load_api, urllib_call

LESSON_BASE = "http://127.0.0.1:8080"
FLAGS = {"-i", "-v", "-s", "-I", "-G", "-L"}
VALUE_OPTIONS = {"-X", "-H", "-d", "--data-binary", "--data-urlencode"}


def parse_curl(command, files=None):
    """Return the request a published curl command sends.

    files maps names used with --data-binary @name to their documented content.
    """
    files = files or {}
    words = shlex.split(command)
    if not words or words[0] not in ("curl", "curl.exe"):
        raise ValueError("not a curl command: " + command)
    method, headers, body, query, get, head, url = None, {}, None, [], False, False, None
    follow = False
    index = 1
    while index < len(words):
        word = words[index]
        if word in FLAGS:
            head = head or word == "-I"
            get = get or word == "-G"
            follow = follow or word == "-L"
        elif word in VALUE_OPTIONS:
            index += 1
            if index == len(words):
                raise ValueError("missing value for " + word)
            value = words[index]
            if word == "-X":
                method = value
            elif word == "-H":
                name, _, field = value.partition(":")
                if not name or not field.strip():
                    raise ValueError("invalid header: " + value)
                headers[name.strip()] = field.strip()
            elif word == "--data-urlencode":
                name, _, field = value.partition("=")
                query.append(name + "=" + quote(field, safe=""))
            elif word == "--data-binary" and value.startswith("@"):
                if value[1:] not in files:
                    raise ValueError("undocumented body file: " + value)
                body = files[value[1:]]
            else:
                body = value
        elif word.startswith("-"):
            raise ValueError("unsupported curl option: " + word)
        elif url is None:
            url = word
        else:
            raise ValueError("more than one URL: " + command)
        index += 1
    if url is None or not url.startswith(LESSON_BASE + "/"):
        raise ValueError("examples must target " + LESSON_BASE + ": " + command)
    path = url[len(LESSON_BASE):]
    if get:
        if body is not None:
            raise ValueError("-G with a request body is not supported")
        path += ("&" if "?" in path else "?") + "&".join(query)
    elif query:
        raise ValueError("--data-urlencode is only supported with -G")
    if method is None:
        method = "HEAD" if head else "POST" if body is not None else "GET"
    if body is not None and "Content-Type" not in headers:
        # curl's default for -d and --data-binary.
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    request = {"method": method, "path": path, "requestHeaders": headers, "requestBody": body}
    if follow:
        request["follow"] = True
    return request


def normalized(command):
    words = shlex.split(command)
    return shlex.join(["curl"] + words[1:])


def run_module(label, lessons, files=None, require_curl=None):
    """lessons: sequence of (lesson id, sequence of (command, expected case))."""
    if require_curl is None:
        require_curl = os.environ.get("HTTP_SMOKE_REQUIRE_CURL") == "1"
    print(label + " OS: " + platform.platform())
    print(label + " Python: " + platform.python_version())
    found = shutil.which(curl_name())
    executable = str(Path(found).resolve()) if found else None
    clients = [("urllib", urllib_call)]
    if executable:
        print(label + " curl: " + curl_version(executable))
        clients.append(("curl", lambda url, case: curl_call(executable, url, case)))
    elif require_curl:
        raise RuntimeError(curl_name() + " not found but required")
    else:
        print(label + " curl: unverified (" + curl_name() + " not found)")
    api = load_api()
    failures = total = 0
    for name, call in clients:
        for lesson, steps in lessons:
            server, thread = api.start_in_thread()
            try:
                for command, expected in steps:
                    request = dict(expected, **parse_curl(command, files))
                    problems = check(request, *call(server.url, request))
                    total += 1
                    failures += bool(problems)
                    print(("FAIL " if problems else "PASS ") + "%s %s: %s -> %d" % (
                        name, lesson, command, expected["status"])
                        + ("; " + "; ".join(problems) if problems else ""))
            finally:
                server.shutdown()
                server.server_close()
                thread.join(TIMEOUT)
    print("%s examples: %d request checks, %d failures." % (label, total, failures))
    print("Only fixed %s commands tested; shells, installers and other clients remain unverified." % label)
    return failures
