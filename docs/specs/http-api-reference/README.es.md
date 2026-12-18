# Sprint 11 · Referencia de HTTP y APIs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: las doce categorías de referencia del M09 (36 documentos Markdown) con 100 entradas: Métodos (9), Status codes (12), Cabeceras de solicitud (10), Cabeceras de respuesta (10), Media types (6), Esquemas de autenticación (8), Directivas de caché (8), Cabeceras CORS (6), Opciones de curl (12), URLs y parámetros de query (6), Formatos de error y problem details (5) y Elementos de OpenAPI (8). Cada entrada indica su intención, su sintaxis, su efecto y las diferencias entre clientes (curl, PowerShell, urllib de Python y navegadores), y la mayoría añade un ejemplo en la Practice API con su estado. `reference/catalog.json` es la fuente única; `scripts/reference.py` genera las páginas, y el validador del currículo exige que cada página publicada sea igual a su generación. La Inventory Practice API sigue en la 0.8.0 y ninguna lección ni proyecto publicado cambia. Productos, dataset, IDs estables, prerrequisitos, el inventario Standard y las 8 entradas planificadas restantes no cambian.

## Alcance de la evidencia

El comprobador del catálogo exige las categorías y los recuentos de entradas del manifiesto, nombres de entrada únicos, sintaxis en una línea, prosa simple en los tres idiomas (sin marcado Markdown ni HTML y sin referencias de carácter) y ejemplos que son un único comando curl que solo alcanza `http://127.0.0.1:8080/`; un archivo que sube un ejemplo se declara en el catálogo y la página muestra cómo crearlo. El smoke del M09 exige que cada ejemplo sea un comando que las lecciones o proyectos ya comprueban, con el mismo estado, y lo ejecuta con `urllib` y curl en un servidor nuevo solo para él, contra la respuesta esperada de esa lección. Las pruebas rechazan una página editada, un catálogo ausente, claves duplicadas, prosa insegura, URL externas y ejemplos que no son casos comprobados. Los textos de intención, efecto y diferencias entre clientes los revisan personas, no se ejecutan; el comportamiento de PowerShell, navegadores y otros clientes descrito ahí sigue sin verificarse. TRACE y CONNECT no tienen ejemplo: la Practice API les responde con la página HTML 501 de la biblioteca estándar, no con problem+json.

## Criterios de aceptación

- [ ] AC-11.01 · Estado de la Sprint 10 registrado y gobernanza sin cambios
- [ ] AC-11.02 · Especificación trilingüe y alcance de la evidencia
- [ ] AC-11.03 · Catálogo como fuente única con páginas generadas, aplicado por el validador del currículo
- [ ] AC-11.04 · Exactamente doce categorías del M09, 36 archivos localizados, 100 entradas según los objetivos
- [ ] AC-11.05 · Intención, sintaxis, efecto y diferencias entre clientes en cada entrada e idioma
- [ ] AC-11.06 · 93 IDs, rutas y dependencias preservados; 8 entradas planificadas
- [ ] AC-11.07 · Todo ejemplo es un comando comprobado de una lección con el mismo estado y pasa en un servidor nuevo
- [ ] AC-11.08 · Ejemplos solo en loopback, con datos ficticios y credenciales de práctica publicadas
- [ ] AC-11.09 · Pruebas de regresión del comprobador del catálogo, el generador y el smoke del M09
- [ ] AC-11.10 · Tres runners pasan con logs reales
- [ ] AC-11.11 · Codex Review en el HEAD exacto y auditoría independiente
- [ ] AC-11.12 · Squash autorizado y cierre posterior al merge
