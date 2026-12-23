# Sprint 14 · Simulacros de entrevista

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: tres entradas del M10 en inglés, portugués y español (9 documentos Markdown): los simulacros de entrevista Junior (30 minutos), Semisénior (45 minutos) y Sénior (60 minutos). Cada uno tiene escenario, partes cronometradas con consigna y notas de qué observar, preguntas tomadas del banco de preguntas de la Sprint 13, una parte práctica con un comando curl comprobado, una rúbrica de cuatro criterios puntuada de 0 a 3, una reflexión final y lecciones para repasar. Los 3 registros se suman a `curriculum/assessments.json` con IDs estables (mock-junior-01 a mock-senior-01); `scripts/assessments.py` genera las páginas, y el validador del currículo exige que sean iguales a su generación. Con esta sprint las 93 entradas del currículo quedan publicadas, así que el estado del manifest pasa a published, como exige la regla existente del validador; esto no es un release, que sigue en la Sprint 19. La Inventory Practice API sigue en la 0.8.0 y ninguna otra página publicada cambia salvo los enlaces de navegación.

## Alcance de las evidencias

El verificador de registros exige un simulacro por nivel, partes que suman la duración del inventario (30, 45 y 60 minutos), de tres a seis partes con títulos distintos, prosa simple en los tres idiomas, preguntas que existen en el banco de preguntas en el nivel del simulacro o inferior, lecciones publicadas del mismo nivel o inferior, cuatro criterios de rúbrica distintos y, cuando todos los tipos de evaluación están publicados, un total de registros igual al inventario (75). Cada estado de la parte práctica viene de un comando curl de una línea en loopback, y la nota de qué observar debe citar ese estado en todos los idiomas. El smoke del M10 exige que cada uno de los 56 comandos de los registros sea un comando que las lecciones o proyectos ya comprueban, con el mismo estado, y lo ejecuta con `urllib` y curl en un servidor nuevo solo para él. Una prueba exige una respuesta modelo en cada parte que el banco de preguntas no responde, y el estado comprobado en la respuesta de la parte práctica, en los tres idiomas; el verificador de registros mantiene el campo opcional, porque el contenido bloqueado de la 1.0.0 no lo tiene. Las pruebas rechazan una respuesta modelo vacía o sin traducir, una duración incorrecta, una pregunta por encima del nivel o ausente del banco, un estado alterado, una rúbrica incompleta, títulos o criterios repetidos y prosa insegura. Hacer el simulacro y puntuarlo corresponde a las personas; consignas, notas de qué observar, respuestas modelo y rúbricas se revisan, no se ejecutan. Las cifras de las respuestas de experiencia y de diseño son ejemplos, no mediciones.

## Criterios de aceptación

- [ ] AC-14.01 · Estado de la Sprint 13 registrado y gobernanza sin cambios
- [ ] AC-14.02 · Especificación trilingüe y alcance de las evidencias
- [ ] AC-14.03 · Los registros de los simulacros se suman a la fuente única de evaluaciones, con las páginas exigidas por el validador del currículo
- [ ] AC-14.04 · Tres simulacros de 30, 45 y 60 minutos, 3 entradas y 9 archivos localizados
- [ ] AC-14.05 · Escenario, partes cronometradas con consigna y notas de qué observar, rúbrica de cuatro criterios, reflexión final y lecciones en cada simulacro
- [ ] AC-14.06 · 93 IDs, rutas y dependencias preservados; cada entrada publicada y el total de registros igual al inventario
- [ ] AC-14.07 · Cada estado de la parte práctica viene de un comando comprobado de una lección y pasa en un servidor nuevo
- [ ] AC-14.08 · Comandos solo en loopback, con datos ficticios y credenciales de práctica publicadas
- [ ] AC-14.09 · Pruebas de regresión para el verificador de simulacros, el generador y el smoke del M10
- [ ] AC-14.10 · Tres runners pasan con logs reales
- [ ] AC-14.11 · Codex Review en el HEAD exacto y auditoría independiente
- [ ] AC-14.12 · Squash autorizado y cierre posterior al merge
