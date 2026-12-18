# HTTP standards & client compatibility

[English](0003-http-client-compatibility.md) · [Português](0003-http-client-compatibility.pt-BR.md) · [Español](0003-http-client-compatibility.es.md)

Status: proposed in the bootstrap PR; accepted only after its authorized squash. Implementation claims remain limited to verified evidence.

Content follows the current IETF specifications (RFC 9110 semantics, RFC 9111 caching, RFC 9112 HTTP/1.1, RFC 8259 JSON, RFC 9457 problem details) and OpenAPI 3.1 for contracts. curl is the primary client; on Windows lessons call `curl.exe` explicitly, because in Windows PowerShell 5.1 `curl` is an alias of `Invoke-WebRequest`. PowerShell `Invoke-RestMethod` and Python `urllib` are documented variants; quoting differences between Bash, Zsh, PowerShell and CMD are explicit. Results are compared by status, headers and body, not by screen formatting. HTTP/2 and HTTP/3 are conceptual. A client, version or OS is supported only with CI evidence; anything else is marked unverified.

Revisit through a reviewed ADR; preserve prior revisions.
