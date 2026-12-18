# Sprint 07 · Autenticación, autorización y seguridad

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: las nueve lecciones del M05 (27 documentos Markdown) y la Inventory Practice API 0.6.0. La API añade recursos de práctica de seguridad en `/lab`: `/lab/whoami` (Basic, clave de API o bearer token), `/lab/admin` (401 frente a 403 y alcances), `/lab/jwt` (verificación de JWT HS256 fijos de práctica), `/lab/cors` (un origen permitido y preflight) y `/lab/limited` (tres solicitudes y luego 429 con `Retry-After`). Toda credencial es un ejemplo ficticio publicado que solo funciona en el servidor local. Los productos y todos los recursos anteriores siguen abiertos, así que las lecciones del M00 al M04 solo cambian la versión. Los productos, el dataset, los IDs estables, los prerrequisitos, el inventario Standard y las 44 entradas planificadas restantes no cambian.

## Alcance de la evidencia

Los casos de contrato 0.6.0 (101 casos, ejecutados en orden en un servidor nuevo) cubren todo estado y desafío nuevos, los cuatro JWT de práctica, las respuestas CORS para el origen permitido, otros orígenes y preflights, y el límite de solicitudes, con `urllib` y curl. El smoke del M05 ejecuta en orden los comandos curl publicados en cada lección, en un servidor recién iniciado, con `urllib` y curl; `-u usuario:contraseña` es la única opción añadida al subconjunto revisado, traducida a la misma cabecera Basic que envía curl. Las pruebas exigen que toda solicitud curl en los bloques de código del M05, en los tres idiomas, sea una de esas solicitudes, que todo cuerpo JSON, `Content-Length` y cabecera de seguridad mostrados coincidan, que los JWT mostrados sean los que firma el servidor y que toda credencial mostrada sea un ejemplo publicado o uno inválido a propósito. Pruebas unitarias cubren la lectura de Basic, credenciales repetidas, las comprobaciones de claims y tokens malformados, CORS con otros orígenes y preflights rechazados, y la ventana del límite con un reloj controlado. El Markdown de las lecciones nunca se ejecuta. HTTPS, OAuth 2.0 y OpenID Connect se explican, no se ejecutan: no se llama a ningún proveedor, certificado ni API de terceros real, y otros shells y clientes siguen sin verificar.

## Criterios de aceptación

- [ ] AC-07.01 · Estado de la Sprint 06 registrado y gobernanza sin cambios
- [ ] AC-07.02 · Especificación trilingüe y alcance de la evidencia
- [ ] AC-07.03 · Recursos de seguridad y casos de contrato de la Practice API 0.6.0
- [ ] AC-07.04 · Exactamente nueve lecciones del M05, 27 archivos localizados
- [ ] AC-07.05 · Estructura controlada de lección y navegación validadas
- [ ] AC-07.06 · 93 IDs, rutas y dependencias preservados; 44 entradas planificadas
- [ ] AC-07.07 · Comandos, resultados, JWT y cabeceras de seguridad publicados coinciden con las comprobaciones fijas por lección
- [ ] AC-07.08 · Práctica solo en loopback, con credenciales ficticias publicadas y sin secretos reales
- [ ] AC-07.09 · Pruebas de regresión de lectura de credenciales, reglas de JWT, CORS y límite de solicitudes
- [ ] AC-07.10 · Tres runners aprobados con logs reales
- [ ] AC-07.11 · Codex Review en el HEAD exacto y auditoría independiente
- [ ] AC-07.12 · Squash autorizado y cierre posterior al merge
