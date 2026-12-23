# Sprint 14 · Simulados de entrevista

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: três entradas do M10 em inglês, português e espanhol (9 documentos Markdown): os simulados de entrevista Júnior (30 minutos), Pleno (45 minutos) e Sênior (60 minutos). Cada um tem cenário, etapas cronometradas com pedido e notas do que observar, perguntas tiradas do banco de perguntas da Sprint 13, uma parte prática com um comando curl verificado, uma rubrica de quatro critérios pontuada de 0 a 3, uma reflexão final e lições para revisar. Os 3 registros entram em `curriculum/assessments.json` com IDs estáveis (mock-junior-01 a mock-senior-01); `scripts/assessments.py` gera as páginas, e o validador do currículo exige que sejam iguais à sua geração. Com esta sprint todas as 93 entradas do currículo ficam publicadas, então o status do manifest passa a published, como a regra existente do validador exige; isso não é um release, que continua com a Sprint 19. A Inventory Practice API continua na 0.8.0 e nenhuma outra página publicada muda além dos links de navegação.

## Escopo das evidências

O verificador de registros exige um simulado por nível, etapas que somam a duração do inventário (30, 45 e 60 minutos), de três a seis etapas com títulos distintos, prosa simples nos três idiomas, perguntas que existem no banco de perguntas no nível do simulado ou abaixo, lições publicadas no mesmo nível ou abaixo, quatro critérios de rubrica distintos e, quando todos os tipos de avaliação estão publicados, um total de registros igual ao inventário (75). Todo status da parte prática vem de um comando curl de uma linha em loopback, e a nota do que observar precisa citar esse status em todos os idiomas. O smoke do M10 exige que cada um dos 56 comandos dos registros seja um comando que as lições ou projetos já verificam, com o mesmo status, e o roda com `urllib` e curl em um servidor novo só para ele. Um teste exige uma resposta modelo em cada etapa que o banco de perguntas não responde, e o status verificado na resposta da parte prática, nos três idiomas; o verificador de registros mantém o campo opcional, porque o conteúdo travado da 1.0.0 não o tem. Os testes rejeitam resposta modelo vazia ou sem tradução, duração errada, pergunta acima do nível ou ausente do banco, status alterado, rubrica incompleta, títulos ou critérios repetidos e prosa insegura. Fazer o simulado e pontuá-lo cabe às pessoas; pedidos, notas do que observar, respostas modelo e rubricas são revisados, não executados. Os números das respostas de experiência e de design são exemplos, não medições.

## Critérios de aceitação

- [ ] AC-14.01 · Estado da Sprint 13 registrado e governança inalterada
- [ ] AC-14.02 · Especificação trilíngue e escopo das evidências
- [ ] AC-14.03 · Registros dos simulados entram na fonte única de avaliações, com as páginas exigidas pelo validador do currículo
- [ ] AC-14.04 · Três simulados de 30, 45 e 60 minutos, 3 entradas e 9 arquivos localizados
- [ ] AC-14.05 · Cenário, etapas cronometradas com pedido e notas do que observar, rubrica de quatro critérios, reflexão final e lições em todo simulado
- [ ] AC-14.06 · 93 IDs, caminhos e dependências preservados; toda entrada publicada e o total de registros igual ao inventário
- [ ] AC-14.07 · Todo status da parte prática vem de um comando verificado de lição e passa em servidor novo
- [ ] AC-14.08 · Comandos só em loopback, com dados fictícios e credenciais de prática publicadas
- [ ] AC-14.09 · Testes de regressão para o verificador de simulados, o gerador e o smoke do M10
- [ ] AC-14.10 · Três runners passam com logs reais
- [ ] AC-14.11 · Codex Review no HEAD exato e auditoria independente
- [ ] AC-14.12 · Squash autorizado e encerramento pós-merge
