# Auditoria

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

Estado atual: candidato da Sprint 01D; 01B e 01C estão encerradas, nada sobre a 01D é aceite final.

Baseline verificada em 2026-12-18 pela API do GitHub: repositório público, licença MIT, branch padrão `main` com um único commit raiz assinado pelo GitHub (verificação válida) e autoria noreply; arquivos README, LICENSE e o modelo `.gitignore` de Python do GitHub. Descrição e website definidos; zero topics. Configurações: somente squash merge, exclusão automática de branches ligada, auto-merge desligado. O mantenedor criou o ruleset ativo `main protection` (29872073) antes do bootstrap: alvo na branch padrão, lista de bypass vazia, exclusão e force push bloqueados, pull request obrigatório com zero aprovações e threads de revisão resolvidas, squash como único método de merge, histórico linear e uma regra de status checks obrigatórios com política estrita e lista vazia até os nomes reais existirem. Zero pull requests, execuções de workflow, tags ou releases antes do bootstrap. Nenhuma release, tag, topics, ativação de consumidor ou alteração entre repositórios está autorizada.

- Base: `262543d9b4ccae536a0df6a76d405f21821f8406`
- Tree: `9cf078693ab34ebb96c213862debc6314c11e18e`
- Repositório: `RamonRDR/http-api-study-guide`
- Perfil: Standard

O bootstrap usa a biblioteca padrão do Python somente para mantenedores. O smoke do CI roda casos fixos em loopback; clientes HTTP, versões e plataformas além dos runners do CI não são certificados. Resultados de CI, Codex Review, auditoria pré-merge e evidências pós-merge continuam pendentes.

## Encerramento das Sprints 01B e 01C

O PR #1 passou no CI dos três runners (execução 50217451054), no Codex Review no HEAD exato sem achados e na auditoria pré-merge separada; após autorização explícita foi incorporado por squash como `a3b5879e712c368912580c99ba40edf67bec7927` (árvore `e0f21cbf21f1d2deeb3b72093f57541bf3976dfd`, pai único, assinatura verificada). O CI pós-merge na `main` passou (execução 50218118762) e a branch de origem foi excluída. Em seguida o mantenedor acrescentou `Repository Quality (ubuntu-latest)`, `Repository Quality (windows-latest)` e `Repository Quality (macos-latest)` como checks obrigatórios estritos; o readback os confirmou. Observação: os testes unitários no macOS levam cerca de 37 segundos contra 2–4 segundos nos demais; a investigar, não é bloqueio.

## Candidato da Sprint 01D

Acrescenta o manifest planejado (11 módulos, 93 entradas, zero publicadas), o schema e o validador da biblioteca padrão com 24 fixtures negativas, os contratos preliminares trilíngues, o esqueleto da Inventory Practice API 0.1.0 com dataset fictício e oito casos fixos de contrato conferidos com `urllib` e curl, e os passos de CI para ambos. O workflow agora roda em todo pull request para que PRs empilhados sejam conferidos antes de apontarem para a `main`. CI, Codex Review, auditoria pré-merge e evidência pós-merge continuam pendentes.
