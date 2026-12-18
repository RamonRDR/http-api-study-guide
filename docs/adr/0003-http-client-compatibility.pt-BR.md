# Padrões HTTP e compatibilidade de clientes

[English](0003-http-client-compatibility.md) · [Português](0003-http-client-compatibility.pt-BR.md) · [Español](0003-http-client-compatibility.es.md)

Status: proposto no PR de bootstrap; aceito somente após o squash autorizado. Alegações de implementação ficam limitadas à evidência verificada.

O conteúdo segue as especificações vigentes do IETF (RFC 9110 semântica, RFC 9111 cache, RFC 9112 HTTP/1.1, RFC 8259 JSON, RFC 9457 problem details) e o OpenAPI 3.1 para contratos. O curl é o cliente principal; no Windows as lições chamam `curl.exe` explicitamente, porque no Windows PowerShell 5.1 `curl` é alias de `Invoke-WebRequest`. `Invoke-RestMethod` do PowerShell e `urllib` do Python são variantes documentadas; as diferenças de aspas entre Bash, Zsh, PowerShell e CMD são explícitas. Os resultados são comparados por status, cabeçalhos e corpo, não pela formatação na tela. HTTP/2 e HTTP/3 são conceituais. Um cliente, versão ou sistema só é suportado com evidência de CI; o resto fica marcado como não verificado.

Revisar por meio de um ADR revisado; preservar as revisões anteriores.
