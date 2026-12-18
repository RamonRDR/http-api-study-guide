# Sprint 09 · Clientes y contratos de API

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: las ocho lecciones del M07 (24 documentos Markdown) y la Inventory Practice API 0.8.0. La API sirve su documento OpenAPI 3.1 en `/openapi.json` (el archivo `practice-api/openapi.json`, que describe `/health`, `/products` y `/products/{id}`), y `practice-api/contract_check.py` es un comprobador de contratos de la biblioteca estándar: envía nueve solicitudes fijas de solo lectura a un servidor local y comprueba cada estado, media type y cuerpo JSON frente a un documento OpenAPI, informando PASS, FAIL o SKIP. Todos los recursos anteriores siguen iguales, así que las lecciones del M00 al M06 solo cambian la versión. Los productos, el dataset, los IDs estables, los prerrequisitos, el inventario Standard y las 28 entradas planificadas restantes no cambian.

## Alcance de la evidencia

Los casos de contrato 0.8.0 (153 casos, ejecutados en orden en un servidor nuevo) añaden `/openapi.json` con `GET`, `HEAD`, `OPTIONS`, 405 y 406, con `urllib` y curl. El smoke del M07 ejecuta en orden los comandos curl publicados en cada lección, en un servidor recién iniciado, con `urllib` y curl; `-S`, `--fail`, `--json`, `-o` y `-w` son las opciones añadidas al subconjunto revisado (con `--fail`, un estado de error debe terminar con el código de salida 22 de curl y sin cuerpo). El smoke también ejecuta, cada uno en un servidor nuevo, el cliente `urllib` completo que muestra la lección de Python y el comprobador de contratos con el documento real, con el contrato de configuración que muestra la lección de escritura y con una copia con deriva, y exige que los códigos de salida y la salida sean iguales al texto que muestran las lecciones. Las pruebas exigen que toda solicitud curl en los bloques de código del M07, en los tres idiomas, sea una de esas solicitudes, que todo cuerpo JSON y `Content-Length` mostrados coincidan, que los bloques Python y JSON y la salida del comprobador mostrados sean los ejecutados, que las URL de PowerShell sean rutas comprobadas, que el documento mantenga las versiones, el esquema de producto y los métodos del servidor y que todo estado que producen los casos de contrato en sus rutas esté documentado. Pruebas unitarias cubren el subconjunto de esquema del comprobador, las referencias, la búsqueda de operaciones y respuestas, la base solo loopback, la detección de deriva, los contratos ilegibles y los servidores inaccesibles. El Markdown de las lecciones nunca se ejecuta. Los comandos de PowerShell, las DevTools del navegador, GraphQL, gRPC, WebSockets, los servidores de mocks y las herramientas de contratos guiados por el consumidor se explican, no se ejecutan; otros shells y clientes siguen sin verificar.

## Criterios de aceptación

- [ ] AC-09.01 · Estado de la Sprint 08 registrado y gobernanza sin cambios
- [ ] AC-09.02 · Especificación trilingüe y alcance de la evidencia
- [ ] AC-09.03 · Documento OpenAPI, comprobador de contratos y casos de contrato de la Practice API 0.8.0
- [ ] AC-09.04 · Exactamente ocho lecciones del M07, 24 archivos localizados
- [ ] AC-09.05 · Estructura controlada de lección y navegación validadas
- [ ] AC-09.06 · 93 IDs, rutas y dependencias preservados; 28 entradas planificadas
- [ ] AC-09.07 · Comandos, código de cliente, contratos y salida del comprobador publicados coinciden con comprobaciones fijas y ejecutadas
- [ ] AC-09.08 · Práctica solo en loopback, con datos ficticios; el comprobador rechaza servidores no locales
- [ ] AC-09.09 · Pruebas de regresión del subconjunto de esquema, la deriva del documento, la búsqueda de respuestas y los errores del comprobador
- [ ] AC-09.10 · Tres runners aprobados con logs reales
- [ ] AC-09.11 · Codex Review en el HEAD exacto y auditoría independiente
- [ ] AC-09.12 · Squash autorizado y cierre posterior al merge
