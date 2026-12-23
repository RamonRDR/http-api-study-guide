# Sprint 10 · Projetos práticos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: os oito projetos do M08 (24 documentos Markdown): Inventory API Explorer, HTTP Message Inspector e Status & Error Triage (júnior); Inventory API Contract (OpenAPI), Paginated Sync Client e Secure Access Workflow (pleno); Resilient Integration e API Review & Versioning Plan (sênior). Cada projeto tem cenário, instruções, resultados esperados com uma tabela de status, comandos de validação e uma rubrica pontuada de 0 a 2 por critério. Os projetos usam o template controlado, agora aplicado pelo validador do currículo com as seções Objetivo, Pré-requisitos, Cenário, Instruções, Resultados esperados, Validação, Rubrica, Segurança e Navegação. A Inventory Practice API continua na 0.8.0 e nenhuma lição publicada muda. Produtos, dataset, IDs estáveis, pré-requisitos, o inventário Standard e as 20 entradas planejadas restantes não mudam.

## Escopo da evidência

O smoke do M08 executa em ordem os comandos de validação de cada projeto, em um servidor recém-iniciado, com `urllib` e curl. Cada passo é um caso exato já verificado nas lições em que o projeto se baseia, mais a última página por cursor do projeto de sincronização, então um projeto nunca mostra um resultado que as lições não mostram. O smoke também roda as soluções de referência publicadas do projeto de contrato (o documento publicado ampliado com o contrato de configurações do M07, conferido com o verificador de contrato) e do projeto de sincronização; as duas saídas precisam ser iguais ao texto que os projetos mostram. Os testes exigem que o bloco de validação de cada projeto, nos três idiomas, liste exatamente os passos verificados, em ordem, que toda tabela de status corresponda aos casos, que todo corpo JSON e cabeçalho mostrados venham de um caso, que toda credencial mostrada seja um exemplo publicado e que o alvo de contrato mantenha o documento publicado sem mudanças. Desde a publicação das soluções, cada projeto também traz um link para um exemplo completo da entrega em solution/, nos três idiomas, e os testes exigem que os comandos, os corpos JSON e o código mostrados ali correspondam aos casos verificados e aos arquivos executados. Os testes do currículo exigem o template de projeto e rejeitam um projeto sem rubrica, com seção renomeada ou com marcação escondida. As entregas do aluno (anotações, scripts, contratos, projetos de integração e revisões) são avaliadas pela rubrica, pelo próprio aluno ou por um mentor, não pelo CI; o Markdown dos projetos nunca é executado; outros shells e clientes continuam não verificados.

## Critérios de aceite

- [ ] AC-10.01 · Estado da Sprint 09 registrado e governança inalterada
- [ ] AC-10.02 · Especificação trilíngue e escopo da evidência
- [ ] AC-10.03 · Template controlado de projeto aplicado pelo validador do currículo
- [ ] AC-10.04 · Exatamente oito projetos do M08, 24 arquivos localizados, 3/3/2 por senioridade
- [ ] AC-10.05 · Instruções, resultados esperados, validação e rubrica em todo projeto
- [ ] AC-10.06 · 93 IDs, caminhos e dependências preservados; 20 entradas planejadas
- [ ] AC-10.07 · Comandos de validação, tabelas de status, corpos e saídas correspondem a verificações fixas e executadas
- [ ] AC-10.08 · Prática somente em loopback, com dados fictícios e credenciais de prática publicadas
- [ ] AC-10.09 · Testes de regressão do template de projeto e das verificações dos projetos
- [ ] AC-10.10 · Três runners aprovados com logs reais
- [ ] AC-10.11 · Codex Review no HEAD exato e auditoria independente
- [ ] AC-10.12 · Squash autorizado e encerramento pós-merge
