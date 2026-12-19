# HTTP & API Study Guide

[English](../../README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![Banner do HTTP & API Study Guide com setas violetas de requisição e resposta](../assets/learning-hub/banner.png)

[![English](../assets/language-badges/language-en-v2.svg)](../../README.md) [![Português](../assets/language-badges/language-pt-br-v2.svg)](README.pt-BR.md) [![Español](../assets/language-badges/language-es-v2.svg)](README.es.md)

## Ramon Rodriguez Learning Hub

[![Explore o Learning Hub](../assets/learning-hub/badge-pt-br.svg)](https://github.com/RamonRDR/learning-hub/blob/main/docs/localized/README.pt-BR.md) [![Estude Python](../assets/learning-hub/study-python-pt-br.svg)](https://github.com/RamonRDR/python-study-guide/blob/main/docs/localized/README.pt-BR.md) [![Estude Git](../assets/learning-hub/study-git-pt-br.svg)](https://github.com/RamonRDR/git-study-guide/blob/main/docs/localized/README.pt-BR.md) [![Estude SQL](../assets/learning-hub/study-sql-pt-br.svg)](https://github.com/RamonRDR/sql-study-guide/blob/main/docs/localized/README.pt-BR.md) [![Estude Terminal](../assets/learning-hub/study-terminal-pt-br.svg)](https://github.com/RamonRDR/terminal-cli-study-guide/blob/main/docs/localized/README.pt-BR.md) [![Estude HTTP & API](../assets/learning-hub/study-http-api-pt-br.svg)](README.pt-BR.md)

Criado e mantido por Ramon Rodriguez

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2)](https://www.linkedin.com/in/ramon-e-rodriguez/) [![Portfolio](https://img.shields.io/badge/Portfolio-334155)](https://ramonrodriguez.com.br/) [![RDR Labs](https://img.shields.io/badge/RDR%20Labs-0F766E)](https://rdrlabs.com.br/) [![GitHub](https://img.shields.io/badge/GitHub-24292F)](https://github.com/RamonRDR)

**Tecnologia e plataformas**
[![HTTP and REST](https://img.shields.io/badge/HTTP-REST-5B21B6)](../../curriculum/manifest.json) [![OpenAPI 3.1](https://img.shields.io/badge/OpenAPI-3.1-176B87)](../../practice-api/openapi.json) [![Ubuntu, Windows, macOS](https://img.shields.io/badge/CI-Ubuntu%2FWindows%2FmacOS-334155)](https://github.com/RamonRDR/http-api-study-guide/actions/workflows/quality.yml)

**Integração contínua**
[![Repository Quality](https://github.com/RamonRDR/http-api-study-guide/actions/workflows/quality.yml/badge.svg?branch=main)](https://github.com/RamonRDR/http-api-study-guide/actions/workflows/quality.yml) [![Python 3.12 stdlib QA](https://img.shields.io/badge/Python-3.12%20stdlib%20QA-3776AB)](../../.github/workflows/quality.yml) [![curl loopback](https://img.shields.io/badge/curl-loopback-176B87)](../../scripts/practice_api_smoke.py)

**Documentação e licença**
[![EN, PT-BR, ES](https://img.shields.io/badge/Docs-EN%20%2F%20PT--BR%20%2F%20ES-176B87)](../../scripts/curriculum_qa.py) [![MIT](https://img.shields.io/badge/License-MIT-2E7D32)](../../LICENSE)

Retrato da qualidade · [GitHub Actions 50500183213](https://github.com/RamonRDR/http-api-study-guide/actions/runs/50500183213) · tree `1f861f787b57fe15b0a116e90ceeaef1fe0c4409` · mesmos 287 testes por sistema, Ubuntu, Windows e macOS.

Guia gratuito e independente de HTTP e APIs em inglês, português do Brasil e espanhol. Estude métodos e códigos de status HTTP, JSON, REST, autenticação, cache e OpenAPI, depois pratique em projetos e entrevistas técnicas.

## Como estudar

Comece pelo M00 e siga a sequência abaixo. Leia as trocas HTTP dos exemplos antes de reproduzi-las com dados fictícios na Practice API em loopback. Use o M09 como referência e o M10 para quizzes, desafios e entrevistas.

## Pré-requisitos

Você pode ler o guia no navegador. Para executar os exercícios, use curl (`curl.exe` no Windows) e Python 3.12 para a Inventory Practice API local. Os exercícios dispensam serviços pagos, frameworks e APIs de terceiros.

## Roteiro de estudos

| ID | Módulo | Primeira entrada | Entradas |
| --- | --- | --- | ---: |
| M00 | Primeiros passos e fundamentos da web | [O que são HTTP e APIs](../../modules/m00/what-is-http-and-an-api/README.pt-BR.md) | 8 |
| M01 | Mensagens e métodos HTTP | [Estrutura de uma mensagem HTTP](../../modules/m01/message-structure/README.pt-BR.md) | 9 |
| M02 | Status codes e erros | [Classes de status code](../../modules/m02/status-code-classes/README.pt-BR.md) | 7 |
| M03 | JSON e formatos de dados | [Sintaxe e tipos do JSON](../../modules/m03/json-syntax/README.pt-BR.md) | 7 |
| M04 | REST e design de APIs | [Princípios e restrições do REST](../../modules/m04/rest-principles/README.pt-BR.md) | 9 |
| M05 | Autenticação, autorização e segurança | [Autenticação versus autorização](../../modules/m05/authn-vs-authz/README.pt-BR.md) | 9 |
| M06 | Cache, desempenho e confiabilidade | [Fundamentos de cache HTTP](../../modules/m06/http-caching/README.pt-BR.md) | 8 |
| M07 | Clientes e contratos de API | [curl a fundo](../../modules/m07/curl-in-depth/README.pt-BR.md) | 8 |
| M08 | Projetos práticos | [Inventory API Explorer](../../projects/inventory-api-explorer/README.pt-BR.md) | 8 |
| M09 | Referência de HTTP e APIs | [Métodos](../../reference/methods/README.pt-BR.md) | 12 |
| M10 | Prática e entrevistas técnicas | [Quiz Junior](../../quizzes/junior/README.pt-BR.md) | 8 |

Módulos: 11 · Entradas publicadas: 93 · Projetos: 8 · Quizzes: 36 · Desafios: 12 · Perguntas técnicas: 24 · Simulados: 3

Status: candidata a release. Todos os módulos estão publicados e a primeira release está pendente.

## Identidade visual

A [identidade visual V1](../assets/learning-hub/README.pt-BR.md) documenta a marca de requisição e resposta HTTP, os créditos e os downloads. Ramon Rodriguez criou a identidade para o Learning Hub.

## Recursos

- [Roadmap das sprints](../roadmap.pt-BR.md)
- [Especificação do projeto](../specs/project-foundation/specification.pt-BR.md)
- [Configuração da Practice API](../../modules/m00/practice-api-setup/README.pt-BR.md)
- [Autores do guia](AUTHORS.pt-BR.md)
- [Como contribuir](CONTRIBUTING.pt-BR.md)
- [Licença MIT](../../LICENSE)

Ramon Rodriguez mantém este projeto independente, sem afiliação ou endosso de fornecedores ou órgãos de padronização.
