# Estándares HTTP y compatibilidad de clientes

[English](0003-http-client-compatibility.md) · [Português](0003-http-client-compatibility.pt-BR.md) · [Español](0003-http-client-compatibility.es.md)

Estado: propuesto en el PR de bootstrap; aceptado solo después del squash autorizado. Las afirmaciones de implementación se limitan a la evidencia verificada.

El contenido sigue las especificaciones vigentes del IETF (RFC 9110 semántica, RFC 9111 caché, RFC 9112 HTTP/1.1, RFC 8259 JSON, RFC 9457 problem details) y OpenAPI 3.1 para contratos. curl es el cliente principal; en Windows las lecciones llaman `curl.exe` explícitamente, porque en Windows PowerShell 5.1 `curl` es un alias de `Invoke-WebRequest`. `Invoke-RestMethod` de PowerShell y `urllib` de Python son variantes documentadas; las diferencias de comillas entre Bash, Zsh, PowerShell y CMD son explícitas. Los resultados se comparan por status, cabeceras y cuerpo, no por el formato en pantalla. HTTP/2 y HTTP/3 son conceptuales. Un cliente, versión o sistema solo se soporta con evidencia de CI; lo demás queda marcado como no verificado.

Revisar mediante un ADR revisado; preservar las revisiones anteriores.
