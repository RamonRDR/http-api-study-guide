# Contratos preliminares de la fundación

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Estado: 0.1.0 propuesto en la Sprint 01D; aceptado solo después del squash autorizado. Ninguna integración activa.

## 1. Manifest del currículo
Inventario planificado canónico: [manifest](../../../../curriculum/manifest.json) y [schema](../../../../schemas/curriculum-manifest.schema.json). IDs de módulo M00–M10, IDs estables de entrada `mNN.semantic-slug`, órdenes explícitos desde 1. Los IDs son independientes de los títulos traducidos; cambiar un ID requiere una migración revisada. El orden de las entradas es el orden de navegación; dentro de un módulo de lecciones cada lección depende de la anterior, y la primera lección del módulo indica su prerrequisito de otro módulo. Los prerrequisitos de módulo solo apuntan a módulos anteriores; los prerrequisitos de entrada solo apuntan a entradas anteriores, por lo que los ciclos son imposibles. Títulos y objetivos requieren en, pt-BR y es con la misma cantidad de objetivos. La dificultad (foundational, intermediate, advanced, mixed) y la senioridad recomendada (junior, mid-level, senior, all) son campos independientes. 11 módulos, 93 entradas: 65 lecciones (M00–M07), 8 proyectos (M08), 12 categorías de referencia (M09), 8 entradas de evaluación (M10). El estado de la guía es planned con cero entradas publicadas, in-progress con algunas y published con todas; el estado de la entrada es planned o published. Las rutas planificadas quedan reservadas y deben seguir ausentes; una entrada publicada requiere sus tres archivos versionados y no vacíos, y una lección publicada la estructura controlada (título, fila de idiomas, diez secciones localizadas, objetivos iguales al manifest y una fila de navegación) que el validador ya aplica.

## 2. Localización
Una entrada semántica, tres rutas reservadas; los idiomas y las variantes de cliente no multiplican el conteo. El inglés es canónico para los identificadores, no sustituye el contenido traducido. Las rutas son relativas, canónicas y POSIX; se rechazan colisiones sin distinguir mayúsculas, conflictos archivo/directorio y nombres reservados de Windows. Sin enlaces privados de Drive en archivos públicos.

## 3. Referencia de HTTP y APIs
12 categorías de referencia con un presupuesto de planificación de 100 entradas lógicas (métodos 9, status codes 12, cabeceras de solicitud 10, cabeceras de respuesta 10, media types 6, autenticación 8, caché 8, CORS 6, opciones de curl 12, URLs y queries 6, problem details 5, OpenAPI 8). Los IDs, campos y variantes de cliente concretos quedan para la Sprint 11.

## 4. Evaluación
Inventario Standard: quizzes 12/12/12, desafíos 4/4/4, preguntas técnicas 8/8/8, proyectos 3/3/2, simulacros 1/1/1 de 30/45/60 minutos, en el orden Junior/Mid-level/Senior. 75 registros de evaluación más ocho proyectos, distintos de las ocho entradas de navegación de evaluación. Los desafíos se comprobarán por comparación determinista de status, cabeceras seleccionadas y cuerpos JSON contra la Practice API. Los bancos y las rúbricas son entregas futuras.

## 5. Inventory Practice API
[Servidor](../../../../practice-api/inventory_api.py) 0.1.0 con el [dataset ficticio](../../../../practice-api/data/inventory.json) 0.1.0: biblioteca estándar de Python 3.12, escucha solo en `127.0.0.1` (puerto predeterminado 8080, `--port` para cambiarlo) y copia los datos en cada inicio, así que nada persiste. Recursos: `GET`/`HEAD` `/health`, `/products` y `/products/{id}`; las rutas e ids desconocidos devuelven `404` con `application/problem+json`; los demás métodos devuelven `405` con `Allow`. Toda respuesta tiene `Content-Type`, `Content-Length` y `Cache-Control: no-store`. Los cuerpos de solicitud se ignoran: un cuerpo delimitado por un único `Content-Length` válido de hasta 1 MiB se lee y se descarta; los cuerpos chunked, inválidos, demasiado grandes o incompletos cierran la conexión con `Connection: close`. Los [casos fijos de contrato](../../../../tests/fixtures/practice-api/contract-cases.json) se comprueban con `urllib` y curl. Las sprints siguientes amplían el contrato (escritura, validación, paginación, autenticación, caché) mediante incrementos de versión revisados.

## 6. Compatibilidad
curl es el cliente principal (`curl.exe` en Windows); la evidencia del smoke registra sistema operativo, Python y versión de curl. El CI se ejecuta en Ubuntu, Windows y macOS; otros clientes, versiones y plataformas quedan sin verificar hasta que haya evidencia.

## 7. Límites de runtime
Práctica local solo con datos ficticios y tokens de ejemplo; sin APIs de terceros, credenciales reales, derechos de administrador, servicio pago, Docker, framework, código del estudiante en el servidor, simulador, corrector ni entrevistador por IA. Los validadores de mantenedor usan solo la biblioteca estándar de Python; el evaluador de schema implementa un subconjunto documentado de palabras clave y falla de forma cerrada ante palabras desconocidas.

## 8. Integración con el Learning Hub
Consumidor confiable e independiente, contrato versionado y pin y lock exactos aprobados; rechazar IDs inválidos, claves JSON duplicadas, rutas inseguras, symlinks/submódulos, contenido ausente/extra/modificado, versiones no soportadas y referencias rotas. Nunca ejecutar código del snapshot; conservar el último pin aceptado y probar el rollback. Se finaliza en la Sprint 15; ningún cambio en el registry, otras guías, el sitio o las releases aquí.

## Verificación
El CI añade el contrato del currículo y los casos de contrato de la Practice API en los tres runners. Las fixtures negativas son mutaciones sintéticas, no currículo. Revisión en el HEAD exacto, auditoría separada, autorización explícita de squash y verificación posterior al merge.
