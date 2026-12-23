# Contrato de integración con el Learning Hub 1.0.0

[English](integration-contract.md) · [Português](integration-contract.pt-BR.md) · [Español](integration-contract.es.md)

Estado: integrado. El registry del Learning Hub lista esta guía con un lock en v1.0.0 (PR 18 de ese repositorio), y el README enlaza las otras guías y el [registro de guías relacionadas](related-guides.es.md). El sitio no cambia.

## 1. Qué proporciona la guía

Un commit de este repositorio público, identificado por su SHA-1 completo de 40 caracteres y su tree. Los datos canónicos son `curriculum/manifest.json` (IDs estables de las entradas, orden, títulos, objetivos, prerrequisitos, seniority y las tres rutas localizadas de cada entrada), `curriculum/assessments.json` (cuestionarios, desafíos, preguntas de entrevista y simulacros por ID estable de registro), `reference/catalog.json` (12 categorías, 100 entradas) y `practice-api/openapi.json` (Practice API 0.8.0). Toda ruta de página localizada viene del manifest; la navegación sigue el orden del manifest. Los consumidores usan ID de la guía, tipo de entidad e ID estable como clave y nunca deducen IDs de títulos o rutas.

## 2. El lock de revisión

Un lock es JSON UTF-8 estricto conforme a `schemas/revision-lock.schema.json`: `lockVersion` 1.0.0, `guideId` http-api-study-guide, `revision` y `tree` completos en minúsculas, `versions` con `manifest` 0.1.0 y `practiceApi` 0.8.0, y `blobs` con exactamente los IDs de blob Git de los cinco archivos de datos anteriores. Se rechazan claves duplicadas, campos extra o ausentes, otras versiones, revisiones abreviadas o simbólicas y constantes ajenas a JSON. Un lock solo es de confianza cuando el mantenedor aprobó su revisión exacta; un lock coherente de una fuente no confiable no es una autorización.

## 3. Cómo se acepta un snapshot

El consumidor se ejecuta desde herramientas de confianza, nunca desde el snapshot. Lee objetos Git por ID completo de una base de objetos local, con objetos de reemplazo, fetch diferido y protocolos de red desactivados, comprueba que la revisión es un commit cuyo tree es el tree fijado, lista el tree completo y rechaza cualquier entrada que no sea un archivo regular (modo 100644), cualquier ruta insegura, reservada o en colisión y cualquier snapshot por encima de 1.024 archivos, 16 MiB en total, 2 MiB por archivo o de los límites de tiempo. El listado se lee por partes y Git se detiene en cuanto se supera un límite, y una entrada del tree no puede superar 4.096 bytes, de modo que un repositorio pequeño con subárboles compartidos no puede hacer que el consumidor guarde un listado enorme. Los blobs fijados deben coincidir. Cada blob se escribe, tras comprobar su hash, en una carpeta de staging nueva y privada; el inventario del staging debe ser exactamente igual al tree. Después los validadores de confianza se ejecutan sobre los bytes del staging: el schema del snapshot debe ser igual al de las herramientas, las versiones y el ID de la guía deben coincidir con el lock, y las comprobaciones de currículo, referencia y evaluaciones deben pasar. La carpeta se elimina antes de que termine el comando, y el repositorio de origen no se modifica.

## 4. Handoff

Comando, ejecutado desde un checkout de confianza de esta guía: `python -m scripts.learning_hub_consumer --repository RUTA --lock RUTA`. La salida 0 imprime una línea PASS con la revisión, el número de archivos, bytes, entradas y un digest del inventario; la salida 1 imprime un único motivo acotado. El lock de referencia en `tests/fixtures/learning-hub/reference-lock.json` fija la revisión publicada de v1.0.0 solo para pruebas y CI. Un consumidor futuro mantiene su último lock aceptado y solo cambia a uno nuevo después de que pase (`choose`, en el mismo módulo, muestra la regla). La revisión del release, su tag y la revisión revisada de las herramientas se registran aparte, tras sus propios gates. Fuera de alcance aquí: entradas de registry o catálogo, adaptadores, rutas de carrera, renderizado en el sitio, progreso de quien estudia, verificación de firmas y cualquier adquisición por red; cada punto requiere aprobación separada.
