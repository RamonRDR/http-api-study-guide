"""Shared engine for module example smokes. Not a compatibility certification.

A module smoke lists, per lesson, the curl commands published in that lesson
with their expected results. Each lesson runs in order on a freshly started
Practice API (an ephemeral loopback port replaces 8080), once with urllib and
once with curl. Commands are parsed, never passed to a shell; only a small,
reviewed subset of curl options is accepted.
"""
import base64
import os
from pathlib import Path
import platform
import re
import shlex
import shutil
from urllib.parse import quote

from scripts.http_smoke import TIMEOUT, curl_name, curl_version
from scripts.practice_api_smoke import check, curl_call, load_api, urllib_call

LESSON_BASE = "http://127.0.0.1:8080"
FLAGS = {"-i", "-v", "-s", "-S", "-sS", "-I", "-G", "-L", "--compressed", "--fail"}
VALUE_OPTIONS = {"-X", "-H", "-d", "--data-binary", "--data-urlencode", "-F", "-u", "--max-time", "--json",
                 "-o", "-w"}
# Output-only options: they change what curl prints, not the request it sends.
OUTPUT_FILE = re.compile(r"[A-Za-z0-9_-]+\.[a-z]+")
WRITE_OUT = {"%{http_code}\\n", "%{http_code} %{content_type}\\n"}
SECONDS = re.compile(r"[1-9][0-9]?")
FORM_FILE = re.compile(r"([^=@<;]+)=@([A-Za-z0-9._-]+);type=([a-z]+/[a-z0-9.+-]+)")


def parse_curl(command, files=None):
    """Return the request a published curl command sends.

    files maps names used with --data-binary @name or -F field=@name to their
    documented content: a string, or {"text": ..., "encoding": ...} for a file
    saved in another encoding.
    """
    files = files or {}
    words = shlex.split(command)
    if not words or words[0] not in ("curl", "curl.exe"):
        raise ValueError("not a curl command: " + command)
    method, headers, data, query, get, head, url = None, {}, [], [], False, False, None
    follow, form, encoding, compressed, max_time, fail, json_body = False, [], None, False, None, False, False
    index = 1
    while index < len(words):
        word = words[index]
        if word in FLAGS:
            head = head or word == "-I"
            get = get or word == "-G"
            follow = follow or word == "-L"
            compressed = compressed or word == "--compressed"
            fail = fail or word == "--fail"
        elif word in VALUE_OPTIONS:
            index += 1
            if index == len(words):
                raise ValueError("missing value for " + word)
            value = words[index]
            if word == "-X":
                method = value
            elif word == "-o":
                if not OUTPUT_FILE.fullmatch(value):
                    raise ValueError("-o needs a plain file name: " + value)
            elif word == "-w":
                if value not in WRITE_OUT:
                    raise ValueError("unsupported -w format: " + value)
            elif word == "--json":
                # curl --json sends the data as given, with JSON Content-Type and Accept headers.
                json_body = True
                data.append(value)
            elif word == "--max-time":
                if not SECONDS.fullmatch(value) or max_time is not None:
                    raise ValueError("--max-time needs one whole number of seconds: " + value)
                max_time = int(value)
            elif word == "-u":
                # curl sends user:password as Basic credentials; without a colon it would prompt.
                if ":" not in value or "Authorization" in headers:
                    raise ValueError("-u needs user:password and no other Authorization: " + value)
                headers["Authorization"] = "Basic " + base64.b64encode(value.encode("utf-8")).decode("ascii")
            elif word == "-H":
                name, _, field = value.partition(":")
                if not name or not field.strip():
                    raise ValueError("invalid header: " + value)
                if name.strip() in headers:
                    raise ValueError("header given twice: " + value)
                headers[name.strip()] = field.strip()
            elif word == "--data-urlencode":
                name, _, field = value.partition("=")
                query.append(name + "=" + quote(field, safe=""))
            elif word == "--data-binary" and value.startswith("@"):
                if value[1:] not in files:
                    raise ValueError("undocumented body file: " + value)
                content = files[value[1:]]
                if isinstance(content, dict):
                    content, encoding = content["text"], content["encoding"]
                data.append(content)
            elif word == "-F":
                upload = FORM_FILE.fullmatch(value)
                name, _, field = value.partition("=")
                if upload:
                    if upload[2] not in files or isinstance(files[upload[2]], dict):
                        raise ValueError("undocumented upload file: " + value)
                    form.append({"name": upload[1], "file": upload[2], "type": upload[3],
                                 "content": files[upload[2]]})
                elif name and field[:1] not in ("@", "<") and ";" not in field:
                    form.append({"name": name, "value": field})
                else:
                    raise ValueError("unsupported form field: " + value)
            elif value.startswith("@"):
                raise ValueError("files are only supported with --data-binary: " + value)
            else:
                data.append(value)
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
    if form and (data or query or get):
        raise ValueError("-F cannot be combined with other data options")
    if get:
        if data:
            raise ValueError("-G with a request body is not supported")
        path += ("&" if "?" in path else "?") + "&".join(query)
    else:
        # curl joins every -d, --data-binary and --data-urlencode value with &.
        data += query
    body = "&".join(data) if data else None
    if method is None:
        method = "HEAD" if head else "POST" if body is not None or form else "GET"
    if json_body:
        headers.setdefault("Content-Type", "application/json")
        headers.setdefault("Accept", "application/json")
    if body is not None and "Content-Type" not in headers:
        # curl's default for -d and --data-binary.
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if form and "Content-Type" in headers:
        raise ValueError("-F sets its own Content-Type")
    request = {"method": method, "path": path, "requestHeaders": headers, "requestBody": body}
    if form:
        request["form"] = form
    if encoding:
        request["requestEncoding"] = encoding
    if follow:
        request["follow"] = True
    if compressed:
        request["compressed"] = True
    if fail:
        request["fail"] = True
    if max_time is not None:
        request["maxTime"] = max_time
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
