# Governança do repositório e CI

[English](0009-repository-governance.md) · [Português](0009-repository-governance.pt-BR.md) · [Español](0009-repository-governance.es.md)

Status: proposto no PR de bootstrap; aceito somente após o squash autorizado. Alegações de implementação ficam limitadas à evidência verificada.

Cada PR: aprovar escopo, verificar baseline, branch autorizada, implementar/testar, PR, logs do Actions, Codex Review no HEAD exato, corrigir e revalidar findings, Final Pre-Merge Audit separada, autorização explícita de squash, squash, conferir CI da main/commit/tree/parent/branch/proteção pós-merge, encerrar. Sem push direto na main, auto-merge, bypass, force push ou threads de revisão pendentes. Conventional Commits em inglês; autoria noreply do mantenedor; verificar metadados reais. Sinal verde não é permissão. O mantenedor criou o ruleset ativo `main protection` antes do PR de bootstrap (PR obrigatório, somente squash, histórico linear, conversas resolvidas, sem bypass, sem force push ou exclusão da main, exclusão automática de branches); os checks obrigatórios estritos são acrescentados pelo administrador somente depois que seus nomes reais aparecem no CI, com readback antes de prosseguir. Nunca desabilitar checks para mergear.

Revisão de 2026-12-23, aceita somente após o squash autorizado: o Repository Quality é verificado e obrigatório no Ubuntu e no Windows em cada pull request e na `main`. No macOS, ele roda toda semana na `main` e manualmente antes de cada release, e não é um check obrigatório. Motivo: nos repositórios dos guias, muitas vezes o GitHub não tinha runner de macOS disponível, e alguns jobs foram cancelados antes de começar. Consequência: um erro que só acontece no macOS pode ser encontrado depois de um merge. Uma release precisa de uma execução manual do commit exato aprovada nos três sistemas.

Revisar por meio de um ADR revisado; preservar as revisões anteriores.
