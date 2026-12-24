# HTTP & API Study Guide

[English](../../README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

<div align="center">

### Estudia. Comprende. Practica.

<img src="../assets/learning-hub/banner.png" alt="Ramon Rodriguez Learning Hub, HTTP &amp; API Study Guide. Flechas violetas de solicitud y respuesta dentro de llaves de código y hexágono cian, con un libro abierto. Estudia. Comprende. Practica." width="100%" />

<p align="center"><strong>Elige tu idioma</strong><br/><sub>Disponible en 3 idiomas</sub></p>
<p align="center">
  <a href="../../README.md"><img src="../assets/language-badges/language-en-v2.svg" alt="English (EN)" width="207" height="34" /></a>
  <a href="README.pt-BR.md"><img src="../assets/language-badges/language-pt-br-v2.svg" alt="Português do Brasil (PT-BR)" width="207" height="34" /></a>
  <a href="README.es.md"><img src="../assets/language-badges/language-es-v2.svg" alt="Español (ES)" width="207" height="34" /></a>
</p>

<!-- learning-hub:start -->
<p align="center"><strong>Ramon Rodriguez Learning Hub</strong><br/><sub>Estudia. Comprende. Practica.</sub></p>
<p align="center"><a href="https://github.com/RamonRDR/learning-hub/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/badge-es.svg" alt="Explora Learning Hub" width="207" height="34" /></a></p>
<p align="center">
  <a href="https://github.com/RamonRDR/python-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-python-es.svg" alt="Estudia Python" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/git-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-git-es.svg" alt="Estudia Git" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/sql-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-sql-es.svg" alt="Estudia SQL" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/terminal-cli-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-terminal-es.svg" alt="Estudia Terminal" width="207" height="34" /></a>
  <a href="README.es.md" title="Guía actual"><img src="../assets/learning-hub/study-http-api-es.svg" alt="Estudia HTTP &amp; API (Guía actual)" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-fastapi-es.svg" alt="Estudia FastAPI" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/software-testing-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-software-testing-es.svg" alt="Estudia Software Testing" width="207" height="34" /></a>
  <br/><sub>Guía actual: HTTP &amp; API</sub>
</p>
<p align="center"><a href="../specs/learning-hub-foundation/related-guides.es.md">Temas de estudio relacionados: HTTP &amp; API, Python, Git, SQL, Terminal, FastAPI y Software Testing</a></p>
<!-- learning-hub:end -->

<p align="center"><sub>Creado y mantenido por Ramon Rodriguez</sub></p>
<p align="center">
  <a href="https://www.linkedin.com/in/ramon-e-rodriguez/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0A66C2" /></a>
  <a href="https://ramonrodriguez.com.br/"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-334155" /></a>
  <a href="https://rdrlabs.com.br/"><img alt="RDR Labs" src="https://img.shields.io/badge/RDR%20Labs-0F766E" /></a>
  <a href="https://github.com/RamonRDR"><img alt="GitHub" src="https://img.shields.io/badge/GitHub-24292F" /></a>
</p>

<hr />

<!-- technical-badges:start -->
<p align="center"><strong>Tecnología e integración continua</strong></p>
<p align="center">
  <a href="../../curriculum/manifest.json"><img alt="HTTP REST" src="https://img.shields.io/badge/HTTP-REST-5B21B6" /></a>
  <a href="../../practice-api/openapi.json"><img alt="OpenAPI 3.1" src="https://img.shields.io/badge/OpenAPI-3.1-176B87" /></a>
  <img alt="Platforms Ubuntu · Windows" src="https://img.shields.io/badge/Platforms-Ubuntu%20%C2%B7%20Windows-334155" />
  <a href="../../LICENSE"><img alt="License MIT" src="https://img.shields.io/badge/License-MIT-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/http-api-study-guide/actions/workflows/quality.yml"><img alt="GitHub Actions Quality" src="https://github.com/RamonRDR/http-api-study-guide/actions/workflows/quality.yml/badge.svg?branch=main" /></a>
</p>

<hr />

<p align="center"><strong>Herramientas y dependencias</strong></p>
<p align="center">
  <a href="../../.github/workflows/quality.yml"><img alt="Python 3.12 stdlib QA" src="https://img.shields.io/badge/Python-3.12%20stdlib%20QA-3776AB" /></a>
  <a href="../../scripts/practice_api_smoke.py"><img alt="curl loopback" src="https://img.shields.io/badge/curl-loopback-176B87" /></a>
  <img alt="No third-party API" src="https://img.shields.io/badge/Third--party%20API-none-334155" />
</p>

<hr />

<p align="center"><strong>Pruebas y ejecución</strong></p>
<p align="center">
  <a href="https://github.com/RamonRDR/http-api-study-guide/actions/runs/50693885827"><img alt="Ubuntu 300 PASS" src="https://img.shields.io/badge/Ubuntu-300%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/http-api-study-guide/actions/runs/50693885827"><img alt="Windows 300 PASS" src="https://img.shields.io/badge/Windows-300%20PASS-2E7D32" /></a>
</p>

<hr />

<p align="center"><strong>Documentación e integridad del repositorio</strong></p>
<p align="center">
  <a href="../../scripts/curriculum_qa.py"><img alt="Documentation EN · PT-BR · ES" src="https://img.shields.io/badge/Documentation-EN%20%C2%B7%20PT--BR%20%C2%B7%20ES-176B87" /></a>
  <a href="https://github.com/RamonRDR/http-api-study-guide/actions/runs/50693885827"><img alt="Curriculum QA PASS" src="https://img.shields.io/badge/Curriculum%20QA-PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/http-api-study-guide/actions/runs/50693885827"><img alt="Learning Hub contract PASS" src="https://img.shields.io/badge/Learning%20Hub%20contract-PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/http-api-study-guide/actions/runs/50693885827"><img alt="Visual assets PASS" src="https://img.shields.io/badge/Visual%20assets-PASS-2E7D32" /></a>
</p>

<hr />

<p align="center"><strong>Ingeniería y desarrollo</strong></p>
<p align="center">
  <a href="../../projects/inventory-api-explorer/README.md"><img alt="Practical projects 8" src="https://img.shields.io/badge/Practical%20projects-8-5B21B6" /></a>
  <a href="../specs/project-foundation/specification.md"><img alt="SDD Specifications" src="https://img.shields.io/badge/SDD-Specifications-5B21B6" /></a>
  <a href="../../reference/methods/README.md"><img alt="Reference entries 100" src="https://img.shields.io/badge/Reference%20entries-100-5B21B6" /></a>
</p>

<sub>Snapshot de calidad verificado: <a href="https://github.com/RamonRDR/http-api-study-guide/actions/runs/50693885827">GitHub Actions run 50693885827</a> en el árbol 0a23874a, main 32b806b, 20/12/2026 UTC. Los conteos son snapshots, no métricas en vivo. Ubuntu y Windows ejecutan la misma suite de 300 pruebas; no sumarlas.</sub>
<!-- technical-badges:end -->

</div>

Guía gratuita e independiente de HTTP y APIs en inglés, portugués brasileño y español. Estudia métodos y códigos de estado HTTP, JSON, REST, autenticación, caché y OpenAPI, y practica con proyectos y entrevistas técnicas.

## Cómo estudiar

Comienza por M00 y sigue el orden indicado. Lee los intercambios de los ejemplos antes de reproducirlos con datos ficticios en la Practice API de loopback. Usa M09 como referencia y M10 para quizzes, desafíos y entrevistas.

## Requisitos

Puedes leer la guía en un navegador. Para ejecutar los ejercicios, usa curl (`curl.exe` en Windows) y Python 3.12 para la Inventory Practice API local. Los ejercicios prescinden de servicios de pago, frameworks y APIs de terceros.

## Ruta de estudio

<table align="center">
<thead><tr><th scope="col">ID</th><th scope="col">Módulo</th><th scope="col">Primera entrada</th><th scope="col">Entradas</th></tr></thead>
<tbody>
  <tr><td>M00</td><td>Primeros pasos y fundamentos de la web</td><td><a href="../../modules/m00/what-is-http-and-an-api/README.es.md">Qué son HTTP y las APIs</a></td><td align="right">8</td></tr>
  <tr><td>M01</td><td>Mensajes y métodos HTTP</td><td><a href="../../modules/m01/message-structure/README.es.md">Estructura de un mensaje HTTP</a></td><td align="right">9</td></tr>
  <tr><td>M02</td><td>Status codes y errores</td><td><a href="../../modules/m02/status-code-classes/README.es.md">Clases de status code</a></td><td align="right">7</td></tr>
  <tr><td>M03</td><td>JSON y formatos de datos</td><td><a href="../../modules/m03/json-syntax/README.es.md">Sintaxis y tipos de JSON</a></td><td align="right">7</td></tr>
  <tr><td>M04</td><td>REST y diseño de APIs</td><td><a href="../../modules/m04/rest-principles/README.es.md">Principios y restricciones de REST</a></td><td align="right">9</td></tr>
  <tr><td>M05</td><td>Autenticación, autorización y seguridad</td><td><a href="../../modules/m05/authn-vs-authz/README.es.md">Autenticación frente a autorización</a></td><td align="right">9</td></tr>
  <tr><td>M06</td><td>Caché, rendimiento y confiabilidad</td><td><a href="../../modules/m06/http-caching/README.es.md">Fundamentos de caché HTTP</a></td><td align="right">8</td></tr>
  <tr><td>M07</td><td>Clientes y contratos de API</td><td><a href="../../modules/m07/curl-in-depth/README.es.md">curl a fondo</a></td><td align="right">8</td></tr>
  <tr><td>M08</td><td>Proyectos prácticos</td><td><a href="../../projects/inventory-api-explorer/README.es.md">Inventory API Explorer</a></td><td align="right">8</td></tr>
  <tr><td>M09</td><td>Referencia de HTTP y APIs</td><td><a href="../../reference/methods/README.es.md">Métodos</a></td><td align="right">12</td></tr>
  <tr><td>M10</td><td>Práctica y entrevistas técnicas</td><td><a href="../../quizzes/junior/README.es.md">Quiz Junior</a></td><td align="right">8</td></tr>
</tbody>
</table>

Módulos: 11 · Entradas publicadas: 93 · Proyectos: 8 · Quizzes: 36 · Desafíos: 12 · Preguntas técnicas: 24 · Simulaciones: 3

Versión 1.1.0 · [Notas de la release](../releases/v1.1.0.es.md)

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
