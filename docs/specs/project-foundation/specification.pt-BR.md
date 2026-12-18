# Especificação

[English](specification.md) · [Português](specification.pt-BR.md) · [Español](specification.es.md)

Meta v1.0.0, pública, MIT, guide ID `http-api-study-guide`. O aluno consegue explicar cliente/servidor, URLs, DNS e TLS em nível introdutório; ler e escrever mensagens HTTP cruas; escolher métodos e status codes pela semântica (seguro, idempotente, cacheável); tratar JSON corretamente; projetar APIs orientadas a recursos com erros, paginação, filtros e versionamento; aplicar com segurança conceitos de autenticação e autorização; usar cache, requisições condicionais, timeouts e retries; e consumir e especificar um contrato HTTP com OpenAPI, independente de framework. Evidência para a trilha Junior Python Backend: consumir e especificar um contrato HTTP para o projeto de estoque. O curl é o cliente principal (`curl.exe` no Windows); PowerShell e `urllib` do Python são variantes documentadas. A prática roda contra a Inventory Practice API local (biblioteca padrão do Python 3.12, somente `127.0.0.1`, dados fictícios). GraphQL, gRPC, WebSockets e frameworks de servidor são comparados brevemente no M07, sem aprofundamento. Sem APIs públicas de terceiros na prática ou no CI, credenciais reais, código do aluno no servidor, correção ou entrevista por IA, serviço pago, Docker ou framework obrigatórios, nem alterações nos guias existentes.

Arquitetura: o Markdown localizado é a fonte de aprendizagem; um manifest estruturado (Sprint 01D) descreve IDs estáveis `mNN.semantic-slug`, ordem, objetivos e pré-requisitos sob contratos preliminares. A Inventory Practice API, o catálogo canônico de referência (cerca de 100 entradas lógicas em 12 categorias), os bancos de avaliação, schemas e validadores evoluem em sprints próprias. Os desafios são conferidos por comparação determinística de status, cabeçalhos selecionados e corpos JSON. Consumidor confiável e independente, versões exatas e lock externo na Sprint 15; rejeitar caminhos inseguros, conteúdo ausente/extra/modificado, chaves JSON duplicadas, symlinks/submódulos, versões não suportadas, IDs inválidos e referências quebradas. Nunca executar código do snapshot; preparar, validar e ativar somente pins aprovados; manter o pin anterior e testar o rollback. Marcar compatibilidade não verificada e distinguir evidência por cliente, versão e sistema operacional.

Standard: 36 quizzes (12/12/12), 12 desafios (4/4/4), 24 perguntas técnicas (8/8/8), 8 projetos (3/3/2), 3 simulados (1/1/1; 30/45/60 minutos), na ordem Junior/Mid-level/Senior. 75 registros de avaliação mais 8 projetos; idiomas e variantes de cliente não multiplicam a contagem. Dificuldade e senioridade recomendada são distintas.

## Currículo planejado

- M00 Primeiros passos e fundamentos da web: 8
- M01 Mensagens e métodos HTTP: 9
- M02 Status codes e erros: 7
- M03 JSON e formatos de dados: 7
- M04 REST e design de APIs: 9
- M05 Autenticação, autorização e segurança: 9
- M06 Cache, desempenho e confiabilidade: 8
- M07 Clientes e contratos de API: 8
- M08 Projetos práticos: 8
- M09 Referência de HTTP e APIs: 12
- M10 Prática e entrevistas técnicas: 8

Total: 93 entradas planejadas (65 lições, 8 projetos, 12 categorias de referência, 8 capítulos de avaliação), não concluídas.

## Projetos práticos

- Junior: Inventory API Explorer
- Junior: HTTP Message Inspector
- Junior: Status & Error Triage
- Mid-level: Inventory API Contract (OpenAPI)
- Mid-level: Paginated Sync Client
- Mid-level: Secure Access Workflow
- Senior: Resilient Integration
- Senior: API Review & Versioning Plan

Todos os projetos usam a Inventory Practice API e dados fictícios, e exigem instruções, resultados esperados, validação e rubrica.
