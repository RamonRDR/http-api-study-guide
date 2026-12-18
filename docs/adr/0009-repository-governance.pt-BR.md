# Governança do repositório e CI

[English](0009-repository-governance.md) · [Português](0009-repository-governance.pt-BR.md) · [Español](0009-repository-governance.es.md)

Status: proposto no PR de bootstrap; aceito somente após o squash autorizado. Alegações de implementação ficam limitadas à evidência verificada.

Cada PR: aprovar escopo, verificar baseline, branch autorizada, implementar/testar, PR, logs do Actions, Codex Review no HEAD exato, corrigir e revalidar findings, Final Pre-Merge Audit separada, autorização explícita de squash, squash, conferir CI da main/commit/tree/parent/branch/proteção pós-merge, encerrar. Sem push direto na main, auto-merge, bypass, force push ou threads de revisão pendentes. Conventional Commits em inglês; autoria noreply do mantenedor; verificar metadados reais. Sinal verde não é permissão. O mantenedor criou o ruleset ativo `main protection` antes do PR de bootstrap (PR obrigatório, somente squash, histórico linear, conversas resolvidas, sem bypass, sem force push ou exclusão da main, exclusão automática de branches); os checks obrigatórios estritos são acrescentados pelo administrador somente depois que seus nomes reais aparecem no CI, com readback antes de prosseguir. Nunca desabilitar checks para mergear.

Revisar por meio de um ADR revisado; preservar as revisões anteriores.
