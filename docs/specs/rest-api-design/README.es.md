# Sprint 06 · REST y diseño de APIs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: las nueve lecciones del M04 (27 documentos Markdown) y la Inventory Practice API 0.5.0. La API añade ordenación y filtros inclusivos por rango de precio en `/products`, paginación por offset y por cursor con un enlace `next` y una cabecera `Link`, y un `Idempotency-Key` opcional en `POST /products` que devuelve de nuevo el resultado de una creación exitosa en lugar de crear otra vez. Las lecciones del M00 al M03 se actualizan a la nueva versión. Los productos, el dataset, los IDs estables, los prerrequisitos, el inventario Standard y las 53 entradas planificadas restantes no cambian. Este pull request está apilado sobre la Sprint 05.

## Alcance de la evidencia

Los casos de contrato 0.5.0 (76 casos, ejecutados en orden en un servidor nuevo) cubren ordenación, filtros, los dos estilos de paginación, parámetros y cursores inválidos y creación, replay y discrepancia idempotentes, con `urllib` y curl. El smoke del M04 ejecuta en orden los comandos curl publicados en cada lección, en un servidor recién iniciado, con `urllib` y curl, incluido el cursor impreso en las lecciones. Las pruebas exigen que toda solicitud curl en los bloques de código del M04, en los tres idiomas, sea una de esas solicitudes, y que todo cuerpo JSON, `Content-Length` y cabecera `Link`, `Location` e `Idempotent-Replayed` mostrados coincidan. Pruebas unitarias recorren página a página todas las ordenaciones en ambos estilos y comprueban que un cursor sigue bien tras un borrado, mientras que un offset puede saltarse un elemento. El Markdown de las lecciones nunca se ejecuta. Las orientaciones de diseño sobre versionado, nombres y errores son explicativas y no se comprueban contra otras APIs; las claves de idempotencia solo viven en la memoria del servidor, y otros shells y clientes siguen sin verificar.

## Criterios de aceptación

- [ ] AC-06.01 · Estado de la Sprint 05 registrado y gobernanza sin cambios
- [ ] AC-06.02 · Especificación trilingüe y alcance de la evidencia
- [ ] AC-06.03 · Ordenación, filtros, paginación, claves de idempotencia y casos de contrato de la Practice API 0.5.0
- [ ] AC-06.04 · Exactamente nueve lecciones del M04, 27 archivos localizados
- [ ] AC-06.05 · Estructura controlada de lección y navegación validadas
- [ ] AC-06.06 · 93 IDs, rutas y dependencias preservados; 53 entradas planificadas
- [ ] AC-06.07 · Comandos, resultados, cursores y cabeceras publicados coinciden con las comprobaciones fijas por lección
- [ ] AC-06.08 · Práctica solo en loopback, con datos ficticios y sin credenciales
- [ ] AC-06.09 · Pruebas de regresión de recorrido, estabilidad del cursor, validación de parámetros y replay
- [ ] AC-06.10 · Tres runners aprobados con logs reales
- [ ] AC-06.11 · Codex Review en el HEAD exacto y auditoría independiente
- [ ] AC-06.12 · Squash autorizado y cierre posterior al merge
