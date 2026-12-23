# Sprint 15 · Fundação do Learning Hub

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: apenas um contrato de integração do lado do guia. Esta sprint adiciona `schemas/revision-lock.schema.json` (lock 1.0.0), um lock de referência em `tests/fixtures/learning-hub/reference-lock.json`, o consumidor somente leitura `scripts/learning_hub_consumer.py`, seus testes, um passo de CI e esta especificação com o [contrato de integração e handoff](integration-contract.pt-BR.md). Nenhum arquivo do currículo, página publicada ou validador existente muda. Nada é escrito no registry do Learning Hub, em outros guias ou em site, e nada é lançado ou ativado: a integração depois do release exige aprovação separada do mantenedor.

## Conteúdo fixado

O lock de referência original apontava a main após a Sprint 14, commit `27d7525dc1d150f97eded634682811b6f0e2898b` com tree `4017ffa129d122af7c6dad6454f7ff5d2b4f5a0b`: 450 arquivos regulares, 2.651.094 bytes, 11 módulos e 93 entradas publicadas (65 lições, 8 projetos, 12 categorias de referência e 8 entradas de avaliação), 279 páginas localizadas, 100 entradas de referência e 75 registros de avaliação. Ele fixa os IDs de blob Git de `curriculum/manifest.json`, `curriculum/assessments.json`, `reference/catalog.json`, `schemas/curriculum-manifest.schema.json` e `practice-api/openapi.json`, com manifest 0.1.0 e Practice API 0.8.0. O lock é um dado de referência para testes e CI, não um lock ativo de site, e não aponta o commit que o adiciona.

A fixture pós-release usa a revisão publicada da v1.0.0 `5bccb3621e07b25b2b986a0f65a9926b3053b75e`, igual à do catálogo do Learning Hub. Só mudaram a revisão e a árvore da fixture.

## Escopo das evidências

Os testes criam repositórios descartáveis com comandos de baixo nível do Git para provar cada rejeição: formato e versões do lock, revisões ausentes e misturadas, symlinks, submódulos e arquivos executáveis, nomes inseguros e colisões, blobs fixados alterados e ausentes, limites de arquivos, bytes, blob e tempo, o schema confiável e os validadores do currículo. Também verificam o pin real, uma repetição, que o checkout de origem não muda e que nenhuma pasta de staging sobra, e um rollback local: um candidato quebrado mantém o último lock aceito, um candidato válido distinto (a main após a Sprint 13) só é selecionado depois de passar, e voltar à referência devolve o mesmo inventário. Mutações confirmaram que desligar qualquer um de oito controles faz um teste falhar. O CI baixa o histórico completo para que os commits fixados existam e falha se não existirem. Limites: identidade Git não é verificação de assinatura, o staging tem um único escritor e não é sandbox contra concorrência hostil, e a qualidade semântica continua sendo revisão humana.

## Critérios de aceitação

- [ ] AC-15.01 · Estado da Sprint 14 registrado e governança inalterada
- [ ] AC-15.02 · Especificação, contrato de integração e handoff trilíngues
- [ ] AC-15.03 · Schema de lock de revisão 1.0.0 com formato rígido, versões exatas e cinco blobs fixados
- [ ] AC-15.04 · O lock de referência aponta o commit e a tree aprovados da main após a Sprint 14; não é um lock ativo nem autorreferente
- [ ] AC-15.05 · Ferramentas e bytes de schema confiáveis; o conteúdo do snapshot nunca é extraído, importado ou executado
- [ ] AC-15.06 · Objetos Git brutos por ID completo; sem objetos de substituição, fetch preguiçoso, rede ou filtros; falha fechada em objeto ausente ou misturado
- [ ] AC-15.07 · Só arquivos regulares em caminhos seguros; symlinks, submódulos, modos executáveis e colisões de caixa ou de arquivo/pasta rejeitados
- [ ] AC-15.08 · Limites de arquivos, bytes, tamanho de blob e tempo, com um único motivo sanitizado
- [ ] AC-15.09 · Staging privado e descartável com inventário exato e bytes verificados; repositório de origem inalterado
- [ ] AC-15.10 · Os validadores confiáveis de currículo, referência e avaliações passam nos bytes do staging
- [ ] AC-15.11 · Positivo real fixado, negativos discriminantes, repetição e rollback local
- [ ] AC-15.12 · Nenhuma mudança no registry, em outros guias, no site, em runtime ou em release; a integração exige aprovação separada
- [ ] AC-15.13 · Três runners passam com logs reais, incluindo a verificação do lock de referência com histórico completo
- [ ] AC-15.14 · Codex Review no HEAD exato, auditoria independente, squash autorizado e encerramento pós-merge
