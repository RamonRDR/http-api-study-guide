# Sprint 04 · Status codes y errores

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: las siete lecciones del M02 (21 documentos Markdown) y la Inventory Practice API 0.3.0. La API añade el recurso de práctica `/lab/status/{code}` (`GET` y `HEAD`), que responde con uno de 20 códigos de estado fijos y no cambia el estado: códigos de éxito con un pequeño cuerpo JSON, redirecciones con `Location` y sin cuerpo, errores con problem details, `WWW-Authenticate` en el 401 y `Retry-After` en el 429 y el 503. Las frases de estado son fijas, así que toda versión de Python envía las mismas líneas de estado. Los clientes del contrato solo siguen redirecciones cuando un caso lo pide. Las lecciones del M00 y del M01 se actualizan a la nueva versión. Los productos, el dataset, los IDs estables, los prerrequisitos, el inventario Standard y las 69 entradas planificadas restantes no cambian. Este pull request está apilado sobre la Sprint 03.

## Alcance de la evidencia

Los casos de contrato 0.3.0 (42 casos, ejecutados en orden en un servidor nuevo) cubren todos los estados que devuelve la API, incluidos todos los códigos simulados, redirecciones seguidas y no seguidas y `HEAD` en una redirección, con `urllib` y curl. El smoke del M02 ejecuta en orden los comandos curl publicados en cada lección, en un servidor recién iniciado, con `urllib` y curl; `-L` es la única opción añadida al subconjunto revisado. Las pruebas exigen que toda solicitud curl en los bloques de código del M02, en los tres idiomas, sea una de esas solicitudes, y que todo cuerpo JSON, `Content-Length`, `Location`, `Retry-After` y `WWW-Authenticate` mostrados coincidan. El Markdown de las lecciones nunca se ejecuta. El ejemplo de conexión rechazada se describe, no se ejecuta. Las comillas de Windows PowerShell se documentan, no se ejecutan; otros shells y clientes siguen sin verificar.

## Criterios de aceptación

- [ ] AC-04.01 · Estado de la Sprint 03 registrado y gobernanza sin cambios
- [ ] AC-04.02 · Especificación trilingüe y alcance de la evidencia
- [ ] AC-04.03 · Lab de estados, frases fijas y casos de contrato de la Practice API 0.3.0
- [ ] AC-04.04 · Exactamente siete lecciones del M02, 21 archivos localizados
- [ ] AC-04.05 · Estructura controlada de lección y navegación validadas
- [ ] AC-04.06 · 93 IDs, rutas y dependencias preservados; 69 entradas planificadas
- [ ] AC-04.07 · Comandos, resultados y cabeceras publicados coinciden con las comprobaciones fijas por lección
- [ ] AC-04.08 · Práctica solo en loopback, con datos ficticios y sin credenciales
- [ ] AC-04.09 · Pruebas de regresión del recurso lab y del manejo de redirecciones
- [ ] AC-04.10 · Tres runners aprobados con logs reales
- [ ] AC-04.11 · Codex Review en el HEAD exacto y auditoría independiente
- [ ] AC-04.12 · Squash autorizado y cierre posterior al merge
