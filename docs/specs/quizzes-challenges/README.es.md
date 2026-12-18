# Sprint 12 · Cuestionarios y desafíos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: cuatro entradas del M10 en inglés, portugués y español (12 documentos Markdown): los cuestionarios Junior, Semisénior y Sénior, con 12 preguntas de opción múltiple cada uno y sus respuestas, y Desafíos, 12 tareas (cuatro por nivel) con una pista, las lecciones en que se basan y una solución. `curriculum/assessments.json` guarda los 48 registros con IDs estables (quiz-junior-01 a challenge-senior-04); `scripts/assessments.py` genera las páginas, y el validador del currículo exige que cada página de evaluación publicada sea igual a su generación. Las preguntas de entrevista técnica y las entrevistas simuladas siguen planificadas para las Sprints 13 y 14. La Inventory Practice API sigue en la 0.8.0 y ninguna lección, proyecto ni página de referencia publicada cambia. Productos, dataset, IDs estables, prerrequisitos, el inventario Standard y las 4 entradas planificadas restantes no cambian.

## Alcance de la evidencia

El comprobador de registros exige los recuentos del inventario Standard (12 preguntas por cuestionario, cuatro desafíos por nivel), IDs secuenciales, cuatro opciones distintas por pregunta con cada letra de A a D como respuesta tres veces por cuestionario, prosa simple en los tres idiomas y lecciones publicadas del mismo nivel del registro o inferior. Cada estado que forma parte de una respuesta o solución viene de un comando curl de una línea en loopback; la explicación debe citar ese estado en todos los idiomas. El smoke del M10 exige que cada uno de esos 36 comandos (24 comprobaciones de cuestionario y 12 soluciones) sea un comando que las lecciones o proyectos ya comprueban, con el mismo estado, y lo ejecuta con `urllib` y curl en un servidor nuevo solo para él. Las pruebas rechazan una página editada, registros ausentes, respuestas desequilibradas, una lección por encima del nivel, prosa insegura y comandos que no son casos comprobados. Las respuestas conceptuales sin estado las revisan personas, no se ejecutan; la puntuación del cuestionario y las partes escritas de los desafíos quedan a cargo del estudiante.

## Criterios de aceptación

- [ ] AC-12.01 · Estado de la Sprint 11 registrado y gobernanza sin cambios
- [ ] AC-12.02 · Especificación trilingüe y alcance de la evidencia
- [ ] AC-12.03 · Registros como fuente única con páginas generadas, aplicado por el validador del currículo
- [ ] AC-12.04 · Tres cuestionarios de 12 preguntas y 12 desafíos, 4 entradas y 12 archivos localizados
- [ ] AC-12.05 · Respuesta, enlace a la lección y explicación en cada pregunta; tarea, pista y solución en cada desafío
- [ ] AC-12.06 · 93 IDs, rutas y dependencias preservados; 4 entradas planificadas
- [ ] AC-12.07 · Cada estado en una respuesta o solución viene de un comando comprobado de una lección y pasa en un servidor nuevo
- [ ] AC-12.08 · Comandos solo en loopback, con datos ficticios y credenciales de práctica publicadas
- [ ] AC-12.09 · Pruebas de regresión del comprobador de registros, el generador y el smoke del M10
- [ ] AC-12.10 · Tres runners pasan con logs reales
- [ ] AC-12.11 · Codex Review en el HEAD exacto y auditoría independiente
- [ ] AC-12.12 · Squash autorizado y cierre posterior al merge
