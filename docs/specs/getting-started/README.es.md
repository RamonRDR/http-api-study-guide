# Sprint 02 · Primeros pasos y fundamentos de la web

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: las ocho lecciones del M00 (24 documentos Markdown) publicadas bajo el contrato de currículo 0.1.0, que ya define el estado de publicación y la estructura controlada de lección; la Inventory Practice API 0.1.0 y su dataset no cambian. Los IDs estables, los prerrequisitos, el inventario Standard y las 85 entradas planificadas restantes no cambian. El inglés es canónico; PT-BR y ES comparten objetivos, secuencia, comandos y resultados esperados. El estado de la guía es in-progress mientras solo algunas entradas estén publicadas. Ningún cambio en release, catálogo de referencia, banco de evaluaciones ni integración.

Secuencia: especificación → contenido → comprobaciones fijas → CI/Codex → auditoría → squash autorizado → cierre posterior al merge. Este pull request está apilado sobre la Sprint 01D y solo apunta a `main` después del squash de la 01D. Ningún gate se declara antes de su evidencia.

## Alcance de la evidencia

El smoke del M00 inicia la Practice API en el propio proceso, en un puerto efímero de loopback, y ejecuta solo los comandos curl publicados en el M00 (reescritos desde el puerto 8080), con `urllib` y con curl, comparando estado, media type, cabeceras seleccionadas (`Server`, `Cache-Control`, `Content-Length`) y cuerpos JSON exactos; también comprueba la descomposición de la URL, el mensaje de inicio del servidor y la línea de versión de curl. Las pruebas exigen que toda solicitud curl dentro de bloques de código del M00, en los tres idiomas, sea uno de esos casos, y que todo cuerpo y todo `Content-Length` mostrados en las lecciones coincidan con ellos. El Markdown de las lecciones nunca se ejecuta. Los instaladores, el comportamiento de Windows PowerShell más allá de la regla documentada de `curl.exe`, otros clientes, el formato de las transcripciones detalladas y los tiempos siguen sin verificar. Las comprobaciones de estructura son estructurales, no una evaluación de calidad semántica.

## Criterios de aceptación

- [ ] AC-02.01 · Cierre de la Sprint 01 registrado y gobernanza sin cambios
- [ ] AC-02.02 · Especificación trilingüe y alcance de la evidencia
- [ ] AC-02.03 · Exactamente ocho lecciones del M00, 24 archivos localizados
- [ ] AC-02.04 · Estructura controlada de lección y navegación validadas
- [ ] AC-02.05 · 93 IDs, rutas y dependencias preservados; 85 entradas planificadas
- [ ] AC-02.06 · Comandos y resultados publicados coinciden con las comprobaciones fijas de la Practice API
- [ ] AC-02.07 · Práctica solo en loopback, con datos ficticios y sin credenciales
- [ ] AC-02.08 · Pruebas negativas de publicación y de estructura de lección
- [ ] AC-02.09 · Tres runners aprobados con logs reales
- [ ] AC-02.10 · Codex Review en el HEAD exacto y auditoría independiente
- [ ] AC-02.11 · Squash autorizado y cierre posterior al merge
