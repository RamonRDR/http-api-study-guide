# Sprint 13 · Entrevistas técnicas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: uma entrada do M10 em inglês, português e espanhol (3 documentos Markdown): Perguntas de entrevista técnica, 24 perguntas (oito Júnior, oito Pleno, oito Sênior), cada uma com três pontos-chave, uma resposta modelo, um erro comum, uma pergunta de acompanhamento e as lições em que se baseia, pontuadas por uma rubrica comum de 0 a 3. Os 24 registros entram em `curriculum/assessments.json` com IDs estáveis (question-junior-01 a question-senior-08); `scripts/assessments.py` gera a página, e o validador do currículo exige que ela seja igual à sua geração. Os mock interviews continuam planejados para a Sprint 14. A Inventory Practice API continua na 0.8.0 e nenhuma lição, projeto, página de referência, quiz ou desafio publicado muda. Produtos, dataset, IDs estáveis, pré-requisitos, o inventário Standard e as 3 entradas planejadas restantes não mudam.

## Escopo das evidências

O verificador de registros exige as contagens do inventário Standard (oito perguntas por nível), IDs sequenciais, três pontos-chave distintos por pergunta, prosa simples nos três idiomas e lições publicadas do mesmo nível da pergunta ou abaixo. Todo status que faz parte de uma resposta modelo vem de um comando curl de uma linha em loopback, e a resposta modelo precisa citar esse status em todos os idiomas. O smoke do M10 exige que cada um dos 53 comandos dos registros (24 verificações de quiz, 12 soluções e 17 verificações de perguntas) seja um comando que as lições ou projetos já verificam, com o mesmo status, e o roda com `urllib` e curl em um servidor novo só para ele. Os testes rejeitam página editada, registros ausentes, campo ausente, pontos-chave repetidos, lição acima do nível, prosa insegura e resposta modelo que não cita seu status. Respostas modelo, erros comuns e perguntas de acompanhamento são revisados por pessoas, não executados; a pontuação pela rubrica fica com o aluno.

## Critérios de aceitação

- [ ] AC-13.01 · Estado da Sprint 12 registrado e governança inalterada
- [ ] AC-13.02 · Especificação trilíngue e escopo das evidências
- [ ] AC-13.03 · Registros das perguntas entram na fonte única de avaliações, com a página exigida pelo validador do currículo
- [ ] AC-13.04 · 24 perguntas, oito por nível, 1 entrada e 3 arquivos localizados
- [ ] AC-13.05 · Três pontos-chave, resposta modelo, erro comum, pergunta de acompanhamento e links de lições em toda pergunta, com rubrica comum de 0 a 3
- [ ] AC-13.06 · 93 IDs, caminhos e dependências preservados; 3 entradas planejadas
- [ ] AC-13.07 · Todo status em uma resposta modelo vem de um comando verificado de lição e passa em servidor novo
- [ ] AC-13.08 · Comandos só em loopback, com dados fictícios e credenciais de prática publicadas
- [ ] AC-13.09 · Testes de regressão para o verificador de perguntas, o gerador e o smoke do M10
- [ ] AC-13.10 · Três runners passam com logs reais
- [ ] AC-13.11 · Codex Review no HEAD exato e auditoria independente
- [ ] AC-13.12 · Squash autorizado e encerramento pós-merge
