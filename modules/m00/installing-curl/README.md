# Installing and Checking curl

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Install or locate curl on Windows, macOS or Linux and confirm its version

## Prerequisites

[DNS, TCP and TLS at a Glance](../dns-tcp-tls-overview/README.md).

## Concepts

curl is a command-line HTTP client available on every major operating system. It prints the response body by default, and options such as -i, -I and -v show more of the exchange.

Windows 10 (version 1803 or later) and Windows 11 include curl.exe. In Windows PowerShell 5.1, the word curl is an alias for Invoke-WebRequest, a different tool, so always type curl.exe there. macOS includes curl. On Linux, curl is usually installed; if not, install it with your distribution's package manager.

Checking the version first confirms that the command you type is the real curl and tells you which features it has.

## Examples

On macOS and Linux:

```bash
curl --version
```

On Windows, in PowerShell or Command Prompt:

```powershell
curl.exe --version
```

If Linux reports that the command is not found, install it, for example on Debian or Ubuntu:

```bash
sudo apt install curl
```

## Expected results

The first line starts with the word curl, a version number such as 8.5.0 and the platform, followed by lines that list protocols (http and https among them) and features. Any curl 7.68 or later is enough for this guide.

## Common errors

Typing curl in Windows PowerShell 5.1 and getting an Invoke-WebRequest error or a parameter prompt: use curl.exe. Command not found on Linux: install the package. An old curl from another program earlier in the PATH: check which one runs with which curl (macOS and Linux) or where.exe curl (Windows).

## Safety

Install curl only from your operating system or its official package manager. The version check sends no network request.

## Guided activity

Run the version command for your system and write down the version number and whether http and https appear in the Protocols line. On Windows, also run where.exe curl and note the path of curl.exe.

## Summary

curl is the guide's HTTP client: use curl on macOS and Linux and curl.exe on Windows, and confirm it with --version.

## Navigation

[Guide](../../../README.md) · [Previous: DNS, TCP and TLS at a Glance](../dns-tcp-tls-overview/README.md) · [Next: Running the Inventory Practice API](../practice-api-setup/README.md)
