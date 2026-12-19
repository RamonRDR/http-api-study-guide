# HTTP & API Study Guide

[English](../../README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![Banner de HTTP & API Study Guide con flechas violetas de solicitud y respuesta](../assets/learning-hub/banner.png)

[![English](../assets/language-badges/language-en-v2.svg)](../../README.md) [![Português](../assets/language-badges/language-pt-br-v2.svg)](README.pt-BR.md) [![Español](../assets/language-badges/language-es-v2.svg)](README.es.md)

## Ramon Rodriguez Learning Hub

[![Explora Learning Hub](../assets/learning-hub/badge-es.svg)](https://github.com/RamonRDR/learning-hub/blob/main/docs/localized/README.es.md) [![Estudia Python](../assets/learning-hub/study-python-es.svg)](https://github.com/RamonRDR/python-study-guide/blob/main/docs/localized/README.es.md) [![Estudia Git](../assets/learning-hub/study-git-es.svg)](https://github.com/RamonRDR/git-study-guide/blob/main/docs/localized/README.es.md) [![Estudia SQL](../assets/learning-hub/study-sql-es.svg)](https://github.com/RamonRDR/sql-study-guide/blob/main/docs/localized/README.es.md) [![Estudia Terminal](../assets/learning-hub/study-terminal-es.svg)](https://github.com/RamonRDR/terminal-cli-study-guide/blob/main/docs/localized/README.es.md) [![Estudia HTTP & API](../assets/learning-hub/study-http-api-es.svg)](README.es.md)

Creado y mantenido por Ramon Rodriguez

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2)](https://www.linkedin.com/in/ramon-e-rodriguez/) [![Portfolio](https://img.shields.io/badge/Portfolio-334155)](https://ramonrodriguez.com.br/) [![RDR Labs](https://img.shields.io/badge/RDR%20Labs-0F766E)](https://rdrlabs.com.br/) [![GitHub](https://img.shields.io/badge/GitHub-24292F)](https://github.com/RamonRDR)

**Tecnología y plataformas**
[![HTTP and REST](https://img.shields.io/badge/HTTP-REST-5B21B6)](../../curriculum/manifest.json) [![OpenAPI 3.1](https://img.shields.io/badge/OpenAPI-3.1-176B87)](../../practice-api/openapi.json) [![Ubuntu, Windows, macOS](https://img.shields.io/badge/CI-Ubuntu%2FWindows%2FmacOS-334155)](https://github.com/RamonRDR/http-api-study-guide/actions/workflows/quality.yml)

**Integración continua**
[![Repository Quality](https://github.com/RamonRDR/http-api-study-guide/actions/workflows/quality.yml/badge.svg?branch=main)](https://github.com/RamonRDR/http-api-study-guide/actions/workflows/quality.yml) [![Python 3.12 stdlib QA](https://img.shields.io/badge/Python-3.12%20stdlib%20QA-3776AB)](../../.github/workflows/quality.yml) [![curl loopback](https://img.shields.io/badge/curl-loopback-176B87)](../../scripts/practice_api_smoke.py)

**Documentación y licencia**
[![EN, PT-BR, ES](https://img.shields.io/badge/Docs-EN%20%2F%20PT--BR%20%2F%20ES-176B87)](../../scripts/curriculum_qa.py) [![MIT](https://img.shields.io/badge/License-MIT-2E7D32)](../../LICENSE)

Resumen de calidad · [GitHub Actions 50500183213](https://github.com/RamonRDR/http-api-study-guide/actions/runs/50500183213) · tree `1f861f787b57fe15b0a116e90ceeaef1fe0c4409` · mismas 287 pruebas por sistema, Ubuntu, Windows y macOS.

Guía gratuita e independiente de HTTP y APIs en inglés, portugués brasileño y español. Estudia métodos y códigos de estado HTTP, JSON, REST, autenticación, caché y OpenAPI, y practica con proyectos y entrevistas técnicas.

## Cómo estudiar

Comienza por M00 y sigue el orden indicado. Lee los intercambios de los ejemplos antes de reproducirlos con datos ficticios en la Practice API de loopback. Usa M09 como referencia y M10 para quizzes, desafíos y entrevistas.

## Requisitos

Puedes leer la guía en un navegador. Para ejecutar los ejercicios, usa curl (`curl.exe` en Windows) y Python 3.12 para la Inventory Practice API local. Los ejercicios prescinden de servicios de pago, frameworks y APIs de terceros.

## Ruta de estudio

| ID | Módulo | Primera entrada | Entradas |
| --- | --- | --- | ---: |
| M00 | Primeros pasos y fundamentos de la web | [Qué son HTTP y las APIs](../../modules/m00/what-is-http-and-an-api/README.es.md) | 8 |
| M01 | Mensajes y métodos HTTP | [Estructura de un mensaje HTTP](../../modules/m01/message-structure/README.es.md) | 9 |
| M02 | Status codes y errores | [Clases de status code](../../modules/m02/status-code-classes/README.es.md) | 7 |
| M03 | JSON y formatos de datos | [Sintaxis y tipos de JSON](../../modules/m03/json-syntax/README.es.md) | 7 |
| M04 | REST y diseño de APIs | [Principios y restricciones de REST](../../modules/m04/rest-principles/README.es.md) | 9 |
| M05 | Autenticación, autorización y seguridad | [Autenticación frente a autorización](../../modules/m05/authn-vs-authz/README.es.md) | 9 |
| M06 | Caché, rendimiento y confiabilidad | [Fundamentos de caché HTTP](../../modules/m06/http-caching/README.es.md) | 8 |
| M07 | Clientes y contratos de API | [curl a fondo](../../modules/m07/curl-in-depth/README.es.md) | 8 |
| M08 | Proyectos prácticos | [Inventory API Explorer](../../projects/inventory-api-explorer/README.es.md) | 8 |
| M09 | Referencia de HTTP y APIs | [Métodos](../../reference/methods/README.es.md) | 12 |
| M10 | Práctica y entrevistas técnicas | [Quiz Junior](../../quizzes/junior/README.es.md) | 8 |

Módulos: 11 · Entradas publicadas: 93 · Proyectos: 8 · Quizzes: 36 · Desafíos: 12 · Preguntas técnicas: 24 · Simulaciones: 3

Estado: candidata a release. Todos los módulos están publicados y la primera release sigue pendiente.

## Identidad visual

La [identidad visual V1](../assets/learning-hub/README.es.md) documenta la marca de solicitud y respuesta HTTP, sus créditos y descargas. Ramon Rodriguez creó la identidad para Learning Hub.

## Recursos

- [Roadmap de sprints](../roadmap.es.md)
- [Especificación del proyecto](../specs/project-foundation/specification.es.md)
- [Configuración de Practice API](../../modules/m00/practice-api-setup/README.es.md)
- [Autores de la guía](AUTHORS.es.md)
- [Cómo contribuir](CONTRIBUTING.es.md)
- [Licencia MIT](../../LICENSE)

Ramon Rodriguez mantiene este proyecto independiente, sin afiliación ni respaldo de proveedores u organismos de normalización.
