# Sprint 16 · Curriculum Final QA

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: una revisión final de calidad de la guía publicada antes de las sprints de identidad visual, presentación y release. Añade `scripts/curriculum_qa.py`, una comprobación de solo lectura que mantiene alineados los tres idiomas y las URL dentro de la política de la guía, la ejecuta en CI, registra la revisión de abajo y corrige lo que la revisión encontró. No cambia ninguna entrada, ID, ruta, registro de evaluación, entrada de referencia ni comportamiento de la Practice API; la Practice API sigue en 0.8.0 y el lock de referencia de la Sprint 15 sigue fijado al mismo commit.

## Método

Las comprobaciones mecánicas cubren todo documento Markdown rastreado: 406 documentos en 135 tríos de idiomas más la plantilla de pull request en inglés, incluidas las 93 entradas del currículo. En cada trío deben coincidir el número de líneas, los niveles de título y los bloques de código (cercados con cualquier sangría, también dentro de citas y elementos de lista, o sangrados con cuatro espacios); los bloques marcados `text` contienen prosa o salida y pueden traducirse, todo otro bloque (bash, powershell, http, json, python) debe ser idéntico byte a byte, y en las páginas del currículo los fragmentos de código inline deben ser los mismos en los tres idiomas. Todo trío tiene las mismas URL, incluidos los bloques text. Toda página debe quedarse dentro de un subconjunto de Markdown que la comprobación puede comparar: sin HTML en bruto, títulos en formato ATX en la columna 0, finales de línea LF, sin subrayados Setext ni saltos temáticos, y código inline como fragmentos de una comilla invertida cerrados en la misma línea. La única excepción es la presentación de los README: el encabezado y la tabla de la hoja de ruta exactos que genera `scripts/presentation.py` pueden contener HTML, y el gate de presentación los compara byte a byte. Las 1.368 URL, sea cual sea la caja de su esquema, deben ser loopback, un nombre de ejemplo reservado, el host de ejemplo de una ilustración de sintaxis o un host de documentación permitido con https (json-schema.org), y ninguna página puede conservar `TODO`, `TBD`, `FIXME`, `XXX` ni `lorem ipsum`. Los gates existentes siguen ejecutándose sin cambios: los validadores de bootstrap y de currículo, los generadores de la referencia y de las evaluaciones, los casos de contrato de la Practice API, el lock de referencia del Learning Hub y los comandos de cada módulo con urllib y curl en servidores nuevos.

Revisión humana, por riesgo: se leyeron en busca de corrección técnica las secciones Conceptos de las 65 lecciones en inglés, las 100 entradas de la referencia (intención y efecto), las 36 preguntas de quiz con sus respuestas y toda cita de RFC. Portugués y español se compararon con las comprobaciones mecánicas de paridad y leyendo los pasajes que cambiaron. Los comandos y estados no se volvieron a juzgar a mano, porque el smoke de cada módulo los ejecuta todos.

## Hallazgos

| ID | Severidad | Dónde | Observado | Resolución |
| --- | --- | --- | --- | --- |
| QA16-001 | Menor | Lección de CORS del M05, Conceptos, tres idiomas | "Para otros métodos" sugería que todo método salvo GET provoca un preflight; un POST de formulario es una solicitud simple y no lo provoca | Reescrito para nombrar lo que no es simple: PUT o DELETE, un POST con cuerpo JSON o una cabecera como Authorization; el diagrama dice non-simple |
| QA16-002 | Menor | Lección de cuerpo del mensaje del M01, Conceptos, tres idiomas | "Algunos mensajes nunca tienen cuerpo" listaba la mayoría de las solicitudes GET y DELETE junto a respuestas que nunca tienen cuerpo | Separado en respuestas que nunca tienen cuerpo y solicitudes que normalmente no lo llevan |

Ningún hallazgo bloqueante ni mayor. Las ocho RFC citadas (3339, 6750, 7396, 7519, 8259, 8594, 9457 y 9745) apuntan a los documentos correctos.

## Limitaciones

La revisión es por riesgo: leyó las partes que hacen afirmaciones técnicas, no cada frase de los 279 archivos del currículo en los tres idiomas. La calidad de la traducción más allá de la estructura y el código se apoya en las revisiones anteriores de cada sprint. Los enlaces de documentación externa se comprueban por la política, no por su disponibilidad. Un host escrito sin esquema no es una URL para esta comprobación; los smokes de los módulos rechazan cualquier comando curl que no apunte a http://127.0.0.1:8080.

## Criterios de aceptación

- [ ] AC-16.01 · Estado de la Sprint 15 registrado y gobernanza sin cambios
- [ ] AC-16.02 · Especificación trilingüe con método, hallazgos y limitaciones
- [ ] AC-16.03 · La comprobación de QA del currículo cubre todo documento Markdown rastreado y se ejecuta en CI
- [ ] AC-16.04 · Los tres idiomas mantienen las mismas líneas, títulos, bloques de código y código inline del currículo
- [ ] AC-16.05 · Toda URL es loopback, un ejemplo reservado o un host de documentación permitido; ningún marcador de texto sin terminar
- [ ] AC-16.06 · Revisión humana por riesgo registrada con cobertura e IDs de hallazgos
- [ ] AC-16.07 · Todo hallazgo corregido en los tres idiomas, o registrado como aceptado con un motivo
- [ ] AC-16.08 · 93 IDs, rutas, registros, entradas de referencia, Practice API 0.8.0 y el lock de referencia sin cambios
- [ ] AC-16.09 · El roadmap muestra las sprints integradas y esta sprint en curso
- [ ] AC-16.10 · Pruebas de regresión para la comprobación de QA; tres runners pasan con logs reales
- [ ] AC-16.11 · Codex Review en el HEAD exacto y auditoría independiente
- [ ] AC-16.12 · Squash autorizado y cierre posterior al merge
