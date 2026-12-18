# Sprint 05 · JSON y formatos de datos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: las siete lecciones del M03 (21 documentos Markdown) y la Inventory Practice API 0.4.0. La API añade negociación por `Accept` en las lecturas de productos y de health (406), una regla UTF-8 para el charset de las solicitudes (415), el JSON Schema de producto en `/schemas/product` servido como `application/schema+json` y el recurso de práctica `/lab/echo`, que informa cómo se interpretó un cuerpo JSON, URL-encoded o multipart y no cambia el estado. Las lecciones del M00, M01 y M02 se actualizan a la nueva versión. Los productos, el dataset, los IDs estables, los prerrequisitos, el inventario Standard y las 62 entradas planificadas restantes no cambian. Este pull request está apilado sobre la Sprint 04.

## Alcance de la evidencia

Los casos de contrato 0.4.0 (60 casos, ejecutados en orden en un servidor nuevo) cubren todos los estados que devuelve la API, la negociación, el schema, la regla de charset y todos los tipos de cuerpo del eco, con `urllib` y curl; en multipart, curl construye el cuerpo por sí mismo con `--form`, y `urllib` envía un cuerpo con boundary fija. El smoke del M03 ejecuta en orden los comandos curl publicados en cada lección, en un servidor recién iniciado, con `urllib` y curl; `-F` con archivos documentados y `type` explícito es la única opción añadida al subconjunto revisado, y los archivos documentados pueden estar en otra codificación. `--data-urlencode` lo traduce el parser, no lo ejecuta curl, y el eco no informa length para los formularios porque los clientes codifican los espacios de forma distinta. Las pruebas exigen que toda solicitud curl en los bloques de código del M03, en los tres idiomas, sea una de esas solicitudes, que todo cuerpo JSON, `Content-Length` y cabecera mostrados coincidan y que el schema mostrado sea igual al servido. El Markdown de las lecciones nunca se ejecuta. Las comillas de Windows PowerShell y el ejemplo de precisión en JavaScript se documentan, no se ejecutan; otros shells y clientes siguen sin verificar.

## Criterios de aceptación

- [ ] AC-05.01 · Estado de la Sprint 04 registrado y gobernanza sin cambios
- [ ] AC-05.02 · Especificación trilingüe y alcance de la evidencia
- [ ] AC-05.03 · Negociación, regla de charset, schema, eco y casos de contrato de la Practice API 0.4.0
- [ ] AC-05.04 · Exactamente siete lecciones del M03, 21 archivos localizados
- [ ] AC-05.05 · Estructura controlada de lección y navegación validadas
- [ ] AC-05.06 · 93 IDs, rutas y dependencias preservados; 62 entradas planificadas
- [ ] AC-05.07 · Comandos, resultados y schema publicados coinciden con las comprobaciones fijas por lección
- [ ] AC-05.08 · Práctica solo en loopback, con datos ficticios y sin credenciales
- [ ] AC-05.09 · Pruebas de regresión de negociación, codificaciones, formularios y multipart
- [ ] AC-05.10 · Tres runners aprobados con logs reales
- [ ] AC-05.11 · Codex Review en el HEAD exacto y auditoría independiente
- [ ] AC-05.12 · Squash autorizado y cierre posterior al merge
