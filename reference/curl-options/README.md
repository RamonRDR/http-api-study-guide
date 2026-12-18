# curl Options

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Look up the entries of the curl Options category by intent, syntax, effect and client differences

## How to read this page

Each entry gives its intent, its syntax, its effect and how clients differ (curl, PowerShell, Python urllib and browsers). Examples run against the local Inventory Practice API on 127.0.0.1 with its fictional data; start a fresh server before trying them, and type curl.exe on Windows.

## Entries

### -i

Intent: Show the status line and response headers before the body.

Syntax: `curl -i URL`

Effect: The quickest way to see status, Content-Type and caching headers. Use -I to send HEAD and get headers only.

Client differences: PowerShell shows headers with Invoke-WebRequest; urllib exposes response.status and response.headers.

Example on the Practice API, status 200:

```bash
curl -i http://127.0.0.1:8080/products/4
```

### -v

Intent: Show the connection, the request sent and the response received.

Syntax: `curl -v URL`

Effect: Lines marked with a greater-than sign were sent, a less-than sign were received, and an asterisk are curl notes. It prints Authorization headers, so redact before sharing.

Client differences: PowerShell has -Verbose with less detail; urllib can print the exchange with http.client debug level.

Example on the Practice API, status 200:

```bash
curl -v http://127.0.0.1:8080/health
```

### -X

Intent: Set the request method.

Syntax: `curl -X DELETE URL`

Effect: Only changes the method word; it does not add a body. -d already implies POST, so -X POST with -d is redundant.

Client differences: PowerShell uses -Method; urllib uses Request(method=...).

Example on the Practice API, status 204:

```bash
curl -i -X DELETE http://127.0.0.1:8080/products/6
```

### -H

Intent: Add or replace a request header.

Syntax: `curl -H 'Name: value' URL`

Effect: Repeat it for several headers. Quote the whole header so the shell keeps spaces and quotes inside the value.

Client differences: PowerShell uses a -Headers hashtable; urllib uses Request(headers=...).

Example on the Practice API, status 200:

```bash
curl -i -H 'Accept: application/json' http://127.0.0.1:8080/products/1
```

### -d

Intent: Send a request body; the method becomes POST.

Syntax: `curl -d 'name=value' URL`

Effect: Sends form encoding unless you set Content-Type. -d strips newlines from files read with @; use --data-binary to keep bytes exact.

Client differences: PowerShell uses -Body; urllib uses data= with bytes.

Example on the Practice API, status 415:

```bash
curl -i -d sku=TOL-003 http://127.0.0.1:8080/products
```

### --json

Intent: Send a JSON body with the JSON Content-Type and Accept headers.

Syntax: `curl --json '{...}' URL`

Effect: A shortcut for -d with two -H options; available since curl 7.82. Combine with -X PATCH or -X PUT for other methods.

Client differences: PowerShell needs -ContentType 'application/json'; urllib needs both headers by hand.

Example on the Practice API, status 200:

```bash
curl -s -X PATCH --json '{"quantity":30}' http://127.0.0.1:8080/products/1
```

### -G

Intent: Move -d and --data-urlencode values into the query string of a GET.

Syntax: `curl -G --data-urlencode 'q=box large' URL`

Effect: --data-urlencode percent-encodes the value for you, so spaces and accents are safe.

Client differences: PowerShell encodes a -Body hashtable into the query on GET; urllib uses urllib.parse.urlencode.

Example on the Practice API, status 200:

```bash
curl -G --data-urlencode 'q=box large' http://127.0.0.1:8080/products
```

### -F

Intent: Send a multipart/form-data body with fields and files.

Syntax: `curl -F 'field=value' -F 'file=@notes.txt;type=text/plain' URL`

Effect: @ reads a file into a part and ;type sets its media type. Use --form-string for values that may start with @ or a less-than sign.

Client differences: PowerShell 7 uses -Form; urllib has no multipart builder.

Example on the Practice API, status 200:

Create notes.txt in the current folder with this content:

```text
Cable test notes
```

```bash
curl -i -F sku=CAB-010 -F 'upload=@notes.txt;type=text/plain' http://127.0.0.1:8080/lab/echo
```

### -u

Intent: Send Basic credentials.

Syntax: `curl -u user:password URL`

Effect: Leave out :password and curl asks for it, which keeps it out of shell history. The value is only base64, so use HTTPS outside loopback.

Client differences: PowerShell 7 uses -Authentication Basic with -Credential, plus -AllowUnencryptedAuthentication over plain HTTP; urllib uses HTTPBasicAuthHandler.

Example on the Practice API, status 200:

```bash
curl -i -u learner:practice-only http://127.0.0.1:8080/lab/whoami
```

### -L

Intent: Follow redirects.

Syntax: `curl -L URL`

Effect: Without -L, curl prints the 3xx and stops. curl switches POST to GET after 301, 302 and 303 like browsers do, and keeps the method after 307 and 308.

Client differences: PowerShell follows by default, and -MaximumRedirection 0 turns it off; urllib follows by default only for GET and HEAD, turns a POST into GET on 301 to 303 and raises HTTPError for other redirected writes.

Example on the Practice API, status 200:

```bash
curl -L http://127.0.0.1:8080/lab/status/301
```

### --max-time

Intent: Stop the whole transfer after some seconds.

Syntax: `curl --max-time 5 URL`

Effect: When the limit is hit curl exits with code 28 and no HTTP status. --connect-timeout limits only the connection phase.

Client differences: PowerShell uses -TimeoutSec; urllib uses urlopen(timeout=...), which applies per socket operation, not to the whole transfer.

Example on the Practice API, status 200:

```bash
curl -i --max-time 5 'http://127.0.0.1:8080/lab/slow?delayMs=2500'
```

### -o and -w

Intent: Save the body to a file and print chosen details, such as the status code.

Syntax: `curl -sS -o file -w '%{http_code}' URL`

Effect: Good for scripts: -s hides progress, -S still shows errors, and --fail makes 4xx and 5xx exit with code 22.

Client differences: PowerShell uses -OutFile and the StatusCode of Invoke-WebRequest; urllib writes response.read() to a file.

Example on the Practice API, status 200:

```bash
curl -sS -o product.json -w '%{http_code} %{content_type}\n' http://127.0.0.1:8080/products/1
```

## Navigation

[Guide](../../README.md) · [Previous: CORS Headers](../cors/README.md) · [Next: URLs and Query Parameters](../urls-and-queries/README.md)
