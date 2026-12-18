# Running the Inventory Practice API

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Start, check and stop the local Inventory Practice API on the loopback address

## Prerequisites

[Installing and Checking curl](../installing-curl/README.md), Python 3.12 or later, and a copy of this repository on your computer.

## Concepts

The Inventory Practice API is a small server that ships with this guide. It uses only the Python standard library, listens on 127.0.0.1 port 8080 and serves fictional products. It reloads its data every time it starts, so nothing you do is permanent.

The server runs in the foreground of one terminal and prints one log line per request. Keep that terminal open and send requests from a second terminal. Stop it with Ctrl+C.

If port 8080 is busy, start the server with --port and a free number such as 8081, and use that port in every URL.

## Examples

Start the server from the repository folder on macOS or Linux:

```bash
cd http-api-study-guide
python3 practice-api/inventory_api.py
```

On Windows, the Python launcher is usually python:

```powershell
cd http-api-study-guide
python practice-api/inventory_api.py
```

Then, in a second terminal, check that it answers (curl.exe on Windows):

```bash
curl http://127.0.0.1:8080/health
```

## Expected results

The first terminal prints the line below and keeps running:

```text
Inventory Practice API 0.5.0 listening on http://127.0.0.1:8080 (Ctrl+C to stop)
```

The health check prints `{"apiVersion":"0.5.0","status":"ok"}` and the first terminal logs a line with GET /health and the status 200. After Ctrl+C, the server prints Stopped. and the same curl command fails to connect.

## Common errors

Could not listen on 127.0.0.1:8080 with an address already in use message: another program uses the port, so add --port 8081. Command not found for python3 or python: install Python 3.12 or use the launcher of your system (py on some Windows setups). Running curl in the same terminal as the server: the server is busy in the foreground, so open a second terminal. A proxy configured in your environment can intercept loopback requests: add --noproxy '*' to curl.

## Safety

The server accepts connections only from your own computer and holds fictional data that is restored on every start. Stop it when you finish a session.

## Guided activity

Start the server, run the health check, stop it with Ctrl+C and run the health check again to see the connection error. Then start it with --port 8081 and repeat the check with the new port.

## Summary

Start the Practice API with Python in one terminal, check /health with curl in another, and stop it with Ctrl+C.

## Navigation

[Guide](../../../README.md) · [Previous: Installing and Checking curl](../installing-curl/README.md) · [Next: Your First Requests with curl](../first-requests/README.md)
