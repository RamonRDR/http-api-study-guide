# Sprint 03 · Mensajes y métodos HTTP

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: las nueve lecciones del M01 (27 documentos Markdown) y la Inventory Practice API 0.2.0. La API añade `POST /products` (201 con `Location`), `PUT`, `PATCH` (JSON Merge Patch o JSON) y `DELETE` en `/products/{id}`, `OPTIONS` con `Allow` en todos los recursos y los parámetros de query `category` y `q`; valida los documentos de producto (422) y rechaza SKUs duplicados (409), media types no admitidos (415), JSON inválido incluso con claves duplicadas (400) y cuerpos mal delimitados (400, 411, 413 con la conexión cerrada). El estado vive en memoria y se reinicia en cada inicio; el dataset no cambia. Las lecciones del M00 se actualizan a la nueva versión. Los IDs estables, los prerrequisitos, el inventario Standard y las 76 entradas planificadas restantes no cambian. Este pull request está apilado sobre la Sprint 02.

## Alcance de la evidencia

Los casos de contrato 0.2.0 (25 casos, ejecutados en orden en un servidor nuevo) cubren todos los estados que devuelve la API, con `urllib` y curl. El smoke del M01 ejecuta en orden los comandos curl publicados en cada lección, en un servidor recién iniciado, como indican las lecciones, con `urllib` y curl. Los comandos se interpretan con un subconjunto revisado de opciones de curl (`-i`, `-v`, `-s`, `-I`, `-G`, `-X`, `-H`, `-d`, `--data-binary` con un archivo documentado, `--data-urlencode`); cualquier otra cosa falla. Las pruebas exigen que toda solicitud curl en los bloques de código del M01, en los tres idiomas, sea una de esas solicitudes, incluida la variante de archivo de Windows, y que todo cuerpo JSON y todo `Content-Length` mostrados coincidan. El Markdown de las lecciones nunca se ejecuta. Las comillas de Windows PowerShell se documentan, no se ejecutan; otros shells y clientes siguen sin verificar.

## Criterios de aceptación

- [ ] AC-03.01 · Estado de la Sprint 02 registrado y gobernanza sin cambios
- [ ] AC-03.02 · Especificación trilingüe y alcance de la evidencia
- [ ] AC-03.03 · Métodos de escritura, parámetros de query y casos de contrato de la Practice API 0.2.0
- [ ] AC-03.04 · Exactamente nueve lecciones del M01, 27 archivos localizados
- [ ] AC-03.05 · Estructura controlada de lección y navegación validadas
- [ ] AC-03.06 · 93 IDs, rutas y dependencias preservados; 76 entradas planificadas
- [ ] AC-03.07 · Comandos y resultados publicados coinciden con las comprobaciones fijas por lección
- [ ] AC-03.08 · Práctica solo en loopback, con datos ficticios y sin credenciales
- [ ] AC-03.09 · Pruebas de regresión de validación, delimitación del cuerpo y límites del parser
- [ ] AC-03.10 · Tres runners aprobados con logs reales
- [ ] AC-03.11 · Codex Review en el HEAD exacto y auditoría independiente
- [ ] AC-03.12 · Squash autorizado y cierre posterior al merge
