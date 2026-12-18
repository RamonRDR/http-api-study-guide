# Sprint 12 · Quizzes e desafios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: quatro entradas do M10 em inglês, português e espanhol (12 documentos Markdown): os quizzes Júnior, Pleno e Sênior, com 12 perguntas de múltipla escolha cada e gabarito, e Desafios, 12 tarefas (quatro por nível) com dica, as lições em que se baseiam e uma solução. `curriculum/assessments.json` guarda os 48 registros com IDs estáveis (quiz-junior-01 a challenge-senior-04); `scripts/assessments.py` gera as páginas, e o validador do currículo exige que cada página de avaliação publicada seja igual à sua geração. Perguntas de entrevista técnica e mock interviews continuam planejadas para as Sprints 13 e 14. A Inventory Practice API continua na 0.8.0 e nenhuma lição, projeto ou página de referência publicada muda. Produtos, dataset, IDs estáveis, pré-requisitos, o inventário Standard e as 4 entradas planejadas restantes não mudam.

## Escopo das evidências

O verificador de registros exige as contagens do inventário Standard (12 perguntas por quiz, quatro desafios por nível), IDs sequenciais, quatro opções distintas por pergunta com cada letra de A a D como resposta três vezes por quiz, prosa simples nos três idiomas e lições publicadas do mesmo nível do registro ou abaixo. Todo status que faz parte de uma resposta ou solução vem de um comando curl de uma linha em loopback; a explicação precisa citar esse status em todos os idiomas. O smoke do M10 exige que cada um desses 36 comandos (24 verificações de quiz e 12 soluções) seja um comando que as lições ou projetos já verificam, com o mesmo status, e o roda com `urllib` e curl em um servidor novo só para ele. Os testes rejeitam página editada, registros ausentes, respostas desequilibradas, lição acima do nível, prosa insegura e comandos que não são casos verificados. Respostas conceituais sem status são revisadas por pessoas, não executadas; a pontuação do quiz e as partes escritas dos desafios ficam com o aluno.

## Critérios de aceitação

- [ ] AC-12.01 · Estado da Sprint 11 registrado e governança inalterada
- [ ] AC-12.02 · Especificação trilíngue e escopo das evidências
- [ ] AC-12.03 · Registros como fonte única com páginas geradas, aplicado pelo validador do currículo
- [ ] AC-12.04 · Três quizzes de 12 perguntas e 12 desafios, 4 entradas e 12 arquivos localizados
- [ ] AC-12.05 · Gabarito, link de lição e explicação em toda pergunta; tarefa, dica e solução em todo desafio
- [ ] AC-12.06 · 93 IDs, caminhos e dependências preservados; 4 entradas planejadas
- [ ] AC-12.07 · Todo status em resposta ou solução vem de um comando verificado de lição e passa em servidor novo
- [ ] AC-12.08 · Comandos só em loopback, com dados fictícios e credenciais de prática publicadas
- [ ] AC-12.09 · Testes de regressão do verificador de registros, do gerador e do smoke do M10
- [ ] AC-12.10 · Três runners passam com logs reais
- [ ] AC-12.11 · Codex Review no HEAD exato e auditoria independente
- [ ] AC-12.12 · Squash autorizado e fechamento pós-merge
