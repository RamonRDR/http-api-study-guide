# Contratos preliminares da fundação

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Status: 0.1.0 proposto na Sprint 01D; aceito somente após o squash autorizado. Nenhuma integração ativa.

## 1. Manifest do currículo
Inventário planejado canônico: [manifest](../../../../curriculum/manifest.json) e [schema](../../../../schemas/curriculum-manifest.schema.json). IDs de módulo M00–M10, IDs estáveis de entrada `mNN.semantic-slug`, ordens explícitas a partir de 1. Os IDs independem dos títulos traduzidos; mudar um ID exige migração revisada. A ordem das entradas é a ordem de navegação; dentro de um módulo de lições cada lição depende da anterior, e a primeira lição do módulo indica seu pré-requisito de outro módulo. Pré-requisitos de módulo só apontam para módulos anteriores; pré-requisitos de entrada só apontam para entradas anteriores, então ciclos são impossíveis. Títulos e objetivos exigem en, pt-BR e es com o mesmo número de objetivos. Dificuldade (foundational, intermediate, advanced, mixed) e senioridade recomendada (junior, mid-level, senior, all) são campos independentes. 11 módulos, 93 entradas: 65 lições (M00–M07), 8 projetos (M08), 12 categorias de referência (M09), 8 entradas de avaliação (M10). O status do guia é planned com zero entradas publicadas, in-progress com algumas e published com todas; o status da entrada é planned ou published. Caminhos planejados ficam reservados e devem continuar ausentes; uma entrada publicada exige seus três arquivos versionados e não vazios, e uma lição publicada a estrutura controlada (título, linha de idiomas, dez seções localizadas, objetivos iguais ao manifest e uma linha de navegação) que o validador já aplica.

## 2. Localização
Uma entrada semântica, três caminhos reservados; idiomas e variantes de cliente não multiplicam a contagem. O inglês é canônico para identificadores, não substitui o conteúdo traduzido. Os caminhos são relativos, canônicos e POSIX; colisões sem diferenciar maiúsculas, conflitos arquivo/diretório e nomes reservados do Windows são rejeitados. Sem links privados do Drive em arquivos públicos.

## 3. Referência de HTTP e APIs
12 categorias de referência com orçamento de planejamento de 100 entradas lógicas (métodos 9, status codes 12, cabeçalhos de requisição 10, cabeçalhos de resposta 10, media types 6, autenticação 8, cache 8, CORS 6, opções do curl 12, URLs e queries 6, problem details 5, OpenAPI 8). IDs, campos e variantes de cliente concretos ficam para a Sprint 11.

## 4. Avaliação
Inventário Standard: quizzes 12/12/12, desafios 4/4/4, perguntas técnicas 8/8/8, projetos 3/3/2, simulados 1/1/1 de 30/45/60 minutos, na ordem Junior/Mid-level/Senior. 75 registros de avaliação mais oito projetos, distintos das oito entradas de navegação de avaliação. Os desafios serão conferidos por comparação determinística de status, cabeçalhos selecionados e corpos JSON contra a Practice API. Bancos e rubricas são entregas futuras.

## 5. Inventory Practice API
[Servidor](../../../../practice-api/inventory_api.py) 0.2.0 com o [dataset fictício](../../../../practice-api/data/inventory.json) 0.1.0: biblioteca padrão do Python 3.12, escuta somente em `127.0.0.1` (porta padrão 8080, `--port` para mudar) e copia os dados a cada início, então nada persiste. Recursos: `/health` (`GET`, `HEAD`, `OPTIONS`); `/products` (`GET` e `HEAD` com os parâmetros opcionais `category` e `q`, cada um no máximo uma vez; `POST` com `application/json`, 201 e `Location`; `OPTIONS`); `/products/{id}` (`GET`, `HEAD`, `PUT` com documento completo, `PATCH` com `application/merge-patch+json` ou `application/json`, `DELETE` com 204, `OPTIONS`). Documentos de produto têm exatamente `sku` (três letras maiúsculas, hífen e três dígitos; único), `name` (1–80 caracteres), `category` (uma categoria do dataset), `priceCents` e `quantity` (inteiros de 0 a 100000000); os ids são atribuídos pelo servidor e nunca reaproveitados enquanto ele roda. Erros usam `application/problem+json`: 400 JSON inválido (inclusive chaves duplicadas ou constantes não padrão), delimitação inválida ou parâmetros repetidos; 404; 405 com `Allow`; 409 SKU duplicado; 411 corpo chunked; 413 corpo acima de 1 MiB; 415 media type; 422 validação, informando o primeiro problema. Erros de delimitação fecham a conexão com `Connection: close`. Toda resposta tem `Cache-Control: no-store`; respostas 204 não têm `Content-Type` nem `Content-Length`. Os [casos fixos de contrato](../../../../tests/fixtures/practice-api/contract-cases.json) 0.2.0 são conferidos com `urllib` e curl. As sprints seguintes ampliam o contrato (paginação, autenticação, cache) por meio de incrementos de versão revisados.

## 6. Compatibilidade
O curl é o cliente principal (`curl.exe` no Windows); a evidência do smoke registra sistema operacional, Python e versão do curl. O CI roda em Ubuntu, Windows e macOS; outros clientes, versões e plataformas ficam não verificados até haver evidência.

## 7. Limites de runtime
Prática local somente com dados fictícios e tokens de exemplo; sem APIs de terceiros, credenciais reais, direitos de administrador, serviço pago, Docker, framework, código do aluno no servidor, simulador, corretor ou entrevistador por IA. Os validadores de mantenedor usam somente a biblioteca padrão do Python; o avaliador de schema implementa um subconjunto documentado de palavras-chave e falha de forma fechada em palavras desconhecidas.

## 8. Integração com o Learning Hub
Consumidor confiável e independente, contrato versionado e pin e lock exatos aprovados; rejeitar IDs inválidos, chaves JSON duplicadas, caminhos inseguros, symlinks/submódulos, conteúdo ausente/extra/alterado, versões não suportadas e referências quebradas. Nunca executar código do snapshot; manter o último pin aceito e testar o rollback. Finalizado na Sprint 15; nenhuma alteração em registry, outros guias, site ou releases aqui.

## Verificação
O CI acrescenta o contrato do currículo e os casos de contrato da Practice API nos três runners. As fixtures negativas são mutações sintéticas, não currículo. Revisão no HEAD exato, auditoria separada, autorização explícita de squash e verificação pós-merge.
