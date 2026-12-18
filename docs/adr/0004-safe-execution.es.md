# Ejecución segura y mínimo privilegio

[English](0004-safe-execution.md) · [Português](0004-safe-execution.pt-BR.md) · [Español](0004-safe-execution.es.md)

Estado: propuesto en el PR de bootstrap; aceptado solo después del squash autorizado. Las afirmaciones de implementación se limitan a la evidencia verificada.

Los servidores de práctica escuchan solo en `127.0.0.1`, en puertos efímeros o documentados, sin derechos de administrador. Los datos son ficticios y los tokens son ejemplos claramente marcados; no se usan credenciales, cuentas ni APIs de terceros reales en lecciones, ejercicios o CI, y los proxies se omiten en loopback. Los smoke tests ejecutan solo casos fijos; el código del estudiante nunca se ejecuta en el CI ni en un servidor. Las solicitudes destructivas o que cambian estado se explican con su efecto y una forma de reiniciar.

Revisar mediante un ADR revisado; preservar las revisiones anteriores.
