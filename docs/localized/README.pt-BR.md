# HTTP & API Study Guide

[English](../../README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

<div align="center">

### Estude. Entenda. Pratique.

<img src="../assets/learning-hub/banner.png" alt="Ramon Rodriguez Learning Hub, HTTP &amp; API Study Guide. Setas violetas de requisição e resposta dentro de chaves de código e hexágono cyan, com livro aberto. Estude. Entenda. Pratique." width="100%" />

<p align="center"><strong>Escolha seu idioma</strong><br/><sub>Disponível em 3 idiomas</sub></p>
<p align="center">
  <a href="../../README.md"><img src="../assets/language-badges/language-en-v2.svg" alt="English (EN)" width="207" height="34" /></a>
  <a href="README.pt-BR.md"><img src="../assets/language-badges/language-pt-br-v2.svg" alt="Português do Brasil (PT-BR)" width="207" height="34" /></a>
  <a href="README.es.md"><img src="../assets/language-badges/language-es-v2.svg" alt="Español (ES)" width="207" height="34" /></a>
</p>

<!-- learning-hub:start -->
<p align="center"><strong>Ramon Rodriguez Learning Hub</strong><br/><sub>Estude. Entenda. Pratique.</sub></p>
<p align="center"><a href="https://github.com/RamonRDR/learning-hub/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/badge-pt-br.svg" alt="Explore o Learning Hub" width="207" height="34" /></a></p>
<p align="center">
  <a href="https://github.com/RamonRDR/python-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-python-pt-br.svg" alt="Estude Python" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/git-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-git-pt-br.svg" alt="Estude Git" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/sql-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-sql-pt-br.svg" alt="Estude SQL" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/terminal-cli-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-terminal-pt-br.svg" alt="Estude Terminal" width="207" height="34" /></a>
  <a href="README.pt-BR.md" title="Guia atual"><img src="../assets/learning-hub/study-http-api-pt-br.svg" alt="Estude HTTP &amp; API (Guia atual)" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-fastapi-pt-br.svg" alt="Estude FastAPI" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/software-testing-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-software-testing-pt-br.svg" alt="Estude Software Testing" width="207" height="34" /></a>
  <br/><sub>Guia atual: HTTP &amp; API</sub>
</p>
<p align="center"><a href="../specs/learning-hub-foundation/related-guides.pt-BR.md">Temas de estudo relacionados: HTTP &amp; API, Python, Git, SQL, Terminal, FastAPI e Software Testing</a></p>
<!-- learning-hub:end -->

<p align="center"><sub>Criado e mantido por Ramon Rodriguez</sub></p>
<p align="center">
  <a href="https://www.linkedin.com/in/ramon-e-rodriguez/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0A66C2" /></a>
  <a href="https://ramonrodriguez.com.br/"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-334155" /></a>
  <a href="https://rdrlabs.com.br/"><img alt="RDR Labs" src="https://img.shields.io/badge/RDR%20Labs-0F766E" /></a>
  <a href="https://github.com/RamonRDR"><img alt="GitHub" src="https://img.shields.io/badge/GitHub-24292F" /></a>
</p>

<hr />

<!-- technical-badges:start -->
<p align="center"><strong>Tecnologia e integração contínua</strong></p>
<p align="center">
  <a href="../../curriculum/manifest.json"><img alt="HTTP REST" src="https://img.shields.io/badge/HTTP-REST-5B21B6" /></a>
  <a href="../../practice-api/openapi.json"><img alt="OpenAPI 3.1" src="https://img.shields.io/badge/OpenAPI-3.1-176B87" /></a>
  <img alt="Platforms Ubuntu · Windows" src="https://img.shields.io/badge/Platforms-Ubuntu%20%C2%B7%20Windows-334155" />
  <a href="../../LICENSE"><img alt="License MIT" src="https://img.shields.io/badge/License-MIT-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/http-api-study-guide/actions/workflows/quality.yml"><img alt="GitHub Actions Quality" src="https://github.com/RamonRDR/http-api-study-guide/actions/workflows/quality.yml/badge.svg?branch=main" /></a>
</p>

<hr />

<p align="center"><strong>Ferramentas e dependências</strong></p>
<p align="center">
  <a href="../../.github/workflows/quality.yml"><img alt="Python 3.12 stdlib QA" src="https://img.shields.io/badge/Python-3.12%20stdlib%20QA-3776AB" /></a>
  <a href="../../scripts/practice_api_smoke.py"><img alt="curl loopback" src="https://img.shields.io/badge/curl-loopback-176B87" /></a>
  <img alt="No third-party API" src="https://img.shields.io/badge/Third--party%20API-none-334155" />
</p>

<hr />

<p align="center"><strong>Testes e execução</strong></p>
<p align="center">
  <a href="https://github.com/RamonRDR/http-api-study-guide/actions/runs/50693885827"><img alt="Ubuntu 300 PASS" src="https://img.shields.io/badge/Ubuntu-300%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/http-api-study-guide/actions/runs/50693885827"><img alt="Windows 300 PASS" src="https://img.shields.io/badge/Windows-300%20PASS-2E7D32" /></a>
</p>

<hr />

<p align="center"><strong>Documentação e integridade do repositório</strong></p>
<p align="center">
  <a href="../../scripts/curriculum_qa.py"><img alt="Documentation EN · PT-BR · ES" src="https://img.shields.io/badge/Documentation-EN%20%C2%B7%20PT--BR%20%C2%B7%20ES-176B87" /></a>
  <a href="https://github.com/RamonRDR/http-api-study-guide/actions/runs/50693885827"><img alt="Curriculum QA PASS" src="https://img.shields.io/badge/Curriculum%20QA-PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/http-api-study-guide/actions/runs/50693885827"><img alt="Learning Hub contract PASS" src="https://img.shields.io/badge/Learning%20Hub%20contract-PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/http-api-study-guide/actions/runs/50693885827"><img alt="Visual assets PASS" src="https://img.shields.io/badge/Visual%20assets-PASS-2E7D32" /></a>
</p>

<hr />

<p align="center"><strong>Engenharia e desenvolvimento</strong></p>
<p align="center">
  <a href="../../projects/inventory-api-explorer/README.md"><img alt="Practical projects 8" src="https://img.shields.io/badge/Practical%20projects-8-5B21B6" /></a>
  <a href="../specs/project-foundation/specification.md"><img alt="SDD Specifications" src="https://img.shields.io/badge/SDD-Specifications-5B21B6" /></a>
  <a href="../../reference/methods/README.md"><img alt="Reference entries 100" src="https://img.shields.io/badge/Reference%20entries-100-5B21B6" /></a>
</p>

<sub>Snapshot de qualidade verificado: <a href="https://github.com/RamonRDR/http-api-study-guide/actions/runs/50693885827">GitHub Actions run 50693885827</a> na árvore 0a23874a, main 32b806b, 20/12/2026 UTC. Contagens são snapshots, não métricas ao vivo. Ubuntu e Windows executam a mesma suíte de 300 testes; não somar.</sub>
<!-- technical-badges:end -->

</div>

Guia gratuito e independente de HTTP e APIs em inglês, português do Brasil e espanhol. Estude métodos e códigos de status HTTP, JSON, REST, autenticação, cache e OpenAPI, depois pratique em projetos e entrevistas técnicas.

## Como estudar

Comece pelo M00 e siga a sequência abaixo. Leia as trocas HTTP dos exemplos antes de reproduzi-las com dados fictícios na Practice API em loopback. Use o M09 como referência e o M10 para quizzes, desafios e entrevistas.

## Pré-requisitos

Você pode ler o guia no navegador. Para executar os exercícios, use curl (`curl.exe` no Windows) e Python 3.12 para a Inventory Practice API local. Os exercícios dispensam serviços pagos, frameworks e APIs de terceiros.

## Roteiro de estudos

<table align="center">
<thead><tr><th scope="col">ID</th><th scope="col">Módulo</th><th scope="col">Primeira entrada</th><th scope="col">Entradas</th></tr></thead>
<tbody>
  <tr><td>M00</td><td>Primeiros passos e fundamentos da web</td><td><a href="../../modules/m00/what-is-http-and-an-api/README.pt-BR.md">O que são HTTP e APIs</a></td><td align="right">8</td></tr>
  <tr><td>M01</td><td>Mensagens e métodos HTTP</td><td><a href="../../modules/m01/message-structure/README.pt-BR.md">Estrutura de uma mensagem HTTP</a></td><td align="right">9</td></tr>
  <tr><td>M02</td><td>Status codes e erros</td><td><a href="../../modules/m02/status-code-classes/README.pt-BR.md">Classes de status code</a></td><td align="right">7</td></tr>
  <tr><td>M03</td><td>JSON e formatos de dados</td><td><a href="../../modules/m03/json-syntax/README.pt-BR.md">Sintaxe e tipos do JSON</a></td><td align="right">7</td></tr>
  <tr><td>M04</td><td>REST e design de APIs</td><td><a href="../../modules/m04/rest-principles/README.pt-BR.md">Princípios e restrições do REST</a></td><td align="right">9</td></tr>
  <tr><td>M05</td><td>Autenticação, autorização e segurança</td><td><a href="../../modules/m05/authn-vs-authz/README.pt-BR.md">Autenticação versus autorização</a></td><td align="right">9</td></tr>
  <tr><td>M06</td><td>Cache, desempenho e confiabilidade</td><td><a href="../../modules/m06/http-caching/README.pt-BR.md">Fundamentos de cache HTTP</a></td><td align="right">8</td></tr>
  <tr><td>M07</td><td>Clientes e contratos de API</td><td><a href="../../modules/m07/curl-in-depth/README.pt-BR.md">curl a fundo</a></td><td align="right">8</td></tr>
  <tr><td>M08</td><td>Projetos práticos</td><td><a href="../../projects/inventory-api-explorer/README.pt-BR.md">Inventory API Explorer</a></td><td align="right">8</td></tr>
  <tr><td>M09</td><td>Referência de HTTP e APIs</td><td><a href="../../reference/methods/README.pt-BR.md">Métodos</a></td><td align="right">12</td></tr>
  <tr><td>M10</td><td>Prática e entrevistas técnicas</td><td><a href="../../quizzes/junior/README.pt-BR.md">Quiz Junior</a></td><td align="right">8</td></tr>
</tbody>
</table>

Módulos: 11 · Entradas publicadas: 93 · Projetos: 8 · Quizzes: 36 · Desafios: 12 · Perguntas técnicas: 24 · Simulados: 3

Versão 1.1.0 · [Notas da release](../releases/v1.1.0.pt-BR.md)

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
