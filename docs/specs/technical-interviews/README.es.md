# Sprint 13 · Entrevistas técnicas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: una entrada del M10 en inglés, portugués y español (3 documentos Markdown): Preguntas de entrevista técnica, 24 preguntas (ocho Junior, ocho Semisénior, ocho Sénior), cada una con tres puntos clave, una respuesta modelo, un error común, una pregunta de seguimiento y las lecciones en que se basa, puntuadas con una rúbrica común de 0 a 3. Los 24 registros se suman a `curriculum/assessments.json` con IDs estables (question-junior-01 a question-senior-08); `scripts/assessments.py` genera la página, y el validador del currículo exige que sea igual a su generación. Los simulacros de entrevista siguen planificados para la Sprint 14. La Inventory Practice API sigue en la 0.8.0 y ninguna lección, proyecto, página de referencia, cuestionario o desafío publicado cambia. Productos, dataset, IDs estables, prerrequisitos, el inventario Standard y las 3 entradas planificadas restantes no cambian.

## Alcance de las evidencias

El verificador de registros exige los conteos del inventario Standard (ocho preguntas por nivel), IDs secuenciales, tres puntos clave distintos por pregunta, prosa simple en los tres idiomas y lecciones publicadas del nivel de la pregunta o inferior. Cada estado que forma parte de una respuesta modelo viene de un comando curl de una línea en loopback, y la respuesta modelo debe citar ese estado en todos los idiomas. El smoke del M10 exige que cada uno de los 53 comandos de los registros (24 comprobaciones de cuestionario, 12 soluciones y 17 comprobaciones de preguntas) sea un comando que las lecciones o proyectos ya comprueban, con el mismo estado, y lo ejecuta con `urllib` y curl en un servidor nuevo solo para él. Las pruebas rechazan una página editada, registros ausentes, un campo ausente, puntos clave repetidos, una lección por encima del nivel, prosa insegura y una respuesta modelo que no cita su estado. Las respuestas modelo, los errores comunes y las preguntas de seguimiento los revisan personas, no se ejecutan; la puntuación con la rúbrica la hace quien estudia.

## Criterios de aceptación

- [ ] AC-13.01 · Estado de la Sprint 12 registrado y gobernanza sin cambios
- [ ] AC-13.02 · Especificación trilingüe y alcance de las evidencias
- [ ] AC-13.03 · Los registros de las preguntas se suman a la fuente única de evaluaciones, con la página exigida por el validador del currículo
- [ ] AC-13.04 · 24 preguntas, ocho por nivel, 1 entrada y 3 archivos localizados
- [ ] AC-13.05 · Tres puntos clave, respuesta modelo, error común, pregunta de seguimiento y enlaces a lecciones en cada pregunta, con una rúbrica común de 0 a 3
- [ ] AC-13.06 · 93 IDs, rutas y dependencias preservados; 3 entradas planificadas
- [ ] AC-13.07 · Cada estado en una respuesta modelo viene de un comando comprobado de una lección y pasa en un servidor nuevo
- [ ] AC-13.08 · Comandos solo en loopback, con datos ficticios y credenciales de práctica publicadas
- [ ] AC-13.09 · Pruebas de regresión para el verificador de preguntas, el generador y el smoke del M10
- [ ] AC-13.10 · Tres runners pasan con logs reales
- [ ] AC-13.11 · Codex Review en el HEAD exacto y auditoría independiente
- [ ] AC-13.12 · Squash autorizado y cierre posterior al merge
