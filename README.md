# HTTP & API Study Guide

[English](README.md) · [Português](docs/localized/README.pt-BR.md) · [Español](docs/localized/README.es.md)

![HTTP & API Study Guide banner with violet request and response arrows](docs/assets/learning-hub/banner.png)

[![English](docs/assets/language-badges/language-en-v2.svg)](README.md) [![Português](docs/assets/language-badges/language-pt-br-v2.svg)](docs/localized/README.pt-BR.md) [![Español](docs/assets/language-badges/language-es-v2.svg)](docs/localized/README.es.md)

## Ramon Rodriguez Learning Hub

[![Explore Learning Hub](docs/assets/learning-hub/badge-en.svg)](https://github.com/RamonRDR/learning-hub/blob/main/README.md) [![Study Python](docs/assets/learning-hub/study-python-en.svg)](https://github.com/RamonRDR/python-study-guide/blob/main/README.md) [![Study Git](docs/assets/learning-hub/study-git-en.svg)](https://github.com/RamonRDR/git-study-guide/blob/main/README.md) [![Study SQL](docs/assets/learning-hub/study-sql-en.svg)](https://github.com/RamonRDR/sql-study-guide/blob/main/README.md) [![Study Terminal](docs/assets/learning-hub/study-terminal-en.svg)](https://github.com/RamonRDR/terminal-cli-study-guide/blob/main/README.md) [![Study HTTP & API](docs/assets/learning-hub/study-http-api-en.svg)](README.md)

Created and maintained by Ramon Rodriguez

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2)](https://www.linkedin.com/in/ramon-e-rodriguez/) [![Portfolio](https://img.shields.io/badge/Portfolio-334155)](https://ramonrodriguez.com.br/) [![RDR Labs](https://img.shields.io/badge/RDR%20Labs-0F766E)](https://rdrlabs.com.br/) [![GitHub](https://img.shields.io/badge/GitHub-24292F)](https://github.com/RamonRDR)

**Technology and platforms**
[![HTTP and REST](https://img.shields.io/badge/HTTP-REST-5B21B6)](curriculum/manifest.json) [![OpenAPI 3.1](https://img.shields.io/badge/OpenAPI-3.1-176B87)](practice-api/openapi.json) [![Ubuntu, Windows, macOS](https://img.shields.io/badge/CI-Ubuntu%2FWindows%2FmacOS-334155)](https://github.com/RamonRDR/http-api-study-guide/actions/workflows/quality.yml)

**Continuous integration**
[![Repository Quality](https://github.com/RamonRDR/http-api-study-guide/actions/workflows/quality.yml/badge.svg?branch=main)](https://github.com/RamonRDR/http-api-study-guide/actions/workflows/quality.yml) [![Python 3.12 stdlib QA](https://img.shields.io/badge/Python-3.12%20stdlib%20QA-3776AB)](.github/workflows/quality.yml) [![curl loopback](https://img.shields.io/badge/curl-loopback-176B87)](scripts/practice_api_smoke.py)

**Documentation and license**
[![EN, PT-BR, ES](https://img.shields.io/badge/Docs-EN%20%2F%20PT--BR%20%2F%20ES-176B87)](scripts/curriculum_qa.py) [![MIT](https://img.shields.io/badge/License-MIT-2E7D32)](LICENSE)

Quality snapshot · [GitHub Actions 50500183213](https://github.com/RamonRDR/http-api-study-guide/actions/runs/50500183213) · tree `1f861f787b57fe15b0a116e90ceeaef1fe0c4409` · same 287 tests per system, Ubuntu, Windows and macOS.

A free, independent guide to HTTP and APIs in English, Brazilian Portuguese and Spanish. Study HTTP methods and status codes, JSON, REST, authentication, caching and OpenAPI, then apply them in projects and technical interview practice.

## How to study

Start with M00 and follow the sequence below. Read the example exchanges first, then reproduce them with fictional data on the loopback Practice API. Use M09 for reference and M10 for quizzes, challenges and interview practice.

## Prerequisites

The guide can be read in a browser. To run the exercises, use curl (`curl.exe` on Windows) and Python 3.12 for the local Inventory Practice API. No paid service, framework or third-party API is required.

## Learning roadmap

| ID | Module | First entry | Entries |
| --- | --- | --- | ---: |
| M00 | Getting Started & Web Fundamentals | [What HTTP and APIs Are](modules/m00/what-is-http-and-an-api/README.md) | 8 |
| M01 | HTTP Messages & Methods | [HTTP Message Structure](modules/m01/message-structure/README.md) | 9 |
| M02 | Status Codes & Errors | [Status Code Classes](modules/m02/status-code-classes/README.md) | 7 |
| M03 | JSON & Data Formats | [JSON Syntax and Types](modules/m03/json-syntax/README.md) | 7 |
| M04 | REST & API Design | [REST Principles and Constraints](modules/m04/rest-principles/README.md) | 9 |
| M05 | Authentication, Authorization & Security | [Authentication vs Authorization](modules/m05/authn-vs-authz/README.md) | 9 |
| M06 | Caching, Performance & Reliability | [HTTP Caching Basics](modules/m06/http-caching/README.md) | 8 |
| M07 | API Clients & Contracts | [curl in Depth](modules/m07/curl-in-depth/README.md) | 8 |
| M08 | Practical Projects | [Inventory API Explorer](projects/inventory-api-explorer/README.md) | 8 |
| M09 | HTTP & API Reference | [Methods](reference/methods/README.md) | 12 |
| M10 | Practice & Technical Interviews | [Junior Quiz](quizzes/junior/README.md) | 8 |

Modules: 11 · Published entries: 93 · Projects: 8 · Quizzes: 36 · Challenges: 12 · Interview questions: 24 · Mock interviews: 3

Status: release candidate. All modules are published and the first release is pending.

## Visual identity

The [V1 visual identity](docs/assets/learning-hub/README.md) documents the HTTP request and response mark, credits, and downloads. Ramon Rodriguez designed the identity for the Learning Hub.

## Resources

- [Sprint roadmap](docs/roadmap.md)
- [Project specification](docs/specs/project-foundation/specification.md)
- [Practice API setup](modules/m00/practice-api-setup/README.md)
- [Guide authors](AUTHORS.md)
- [Contributing](CONTRIBUTING.md)
- [MIT license](LICENSE)

Ramon Rodriguez maintains this independent project. It is not affiliated with or endorsed by any vendor or standards organization.
