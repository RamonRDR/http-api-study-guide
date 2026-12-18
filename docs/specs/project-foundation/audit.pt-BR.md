# Auditoria

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

Estado atual: candidato da Sprint 01B; nada abaixo é aceite final.

Baseline verificada em 2026-12-18 pela API do GitHub: repositório público, licença MIT, branch padrão `main` com um único commit raiz assinado pelo GitHub (verificação válida) e autoria noreply; arquivos README, LICENSE e o modelo `.gitignore` de Python do GitHub. Descrição e website definidos; zero topics. Configurações: somente squash merge, exclusão automática de branches ligada, auto-merge desligado. O mantenedor criou o ruleset ativo `main protection` (29872073) antes do bootstrap: alvo na branch padrão, lista de bypass vazia, exclusão e force push bloqueados, pull request obrigatório com zero aprovações e threads de revisão resolvidas, squash como único método de merge, histórico linear e uma regra de status checks obrigatórios com política estrita e lista vazia até os nomes reais existirem. Zero pull requests, execuções de workflow, tags ou releases antes do bootstrap. Nenhuma release, tag, topics, ativação de consumidor ou alteração entre repositórios está autorizada.

- Base: `262543d9b4ccae536a0df6a76d405f21821f8406`
- Tree: `9cf078693ab34ebb96c213862debc6314c11e18e`
- Repositório: `RamonRDR/http-api-study-guide`
- Perfil: Standard

O bootstrap usa a biblioteca padrão do Python somente para mantenedores. O smoke do CI roda casos fixos em loopback; clientes HTTP, versões e plataformas além dos runners do CI não são certificados. Resultados de CI, Codex Review, auditoria pré-merge e evidências pós-merge continuam pendentes.
