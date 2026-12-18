# Sprint 02 · Primeiros passos e fundamentos da web

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: as oito lições do M00 (24 documentos Markdown) publicadas sob o contrato de currículo 0.1.0, que já define o status de publicação e a estrutura controlada de lição; a Inventory Practice API 0.1.0 e seu dataset não mudam. IDs estáveis, pré-requisitos, o inventário Standard e as 85 entradas planejadas restantes não mudam. O inglês é canônico; PT-BR e ES compartilham objetivos, sequência, comandos e resultados esperados. O status do guia é in-progress enquanto só algumas entradas estiverem publicadas. Nenhuma alteração em release, catálogo de referência, banco de avaliações ou integração.

Sequência: especificação → conteúdo → verificações fixas → CI/Codex → auditoria → squash autorizado → encerramento pós-merge. Este pull request está empilhado sobre a Sprint 01D e só aponta para a `main` depois do squash da 01D. Nenhum gate é declarado antes da sua evidência.

## Escopo da evidência

O smoke do M00 inicia a Practice API no próprio processo, em uma porta efêmera de loopback, e executa somente os comandos curl publicados no M00 (reescritos a partir da porta 8080), com `urllib` e com curl, comparando status, media type, cabeçalhos selecionados (`Server`, `Cache-Control`, `Content-Length`) e corpos JSON exatos; também confere a decomposição da URL, a mensagem de início do servidor e a linha de versão do curl. Os testes exigem que toda requisição curl dentro de blocos de código do M00, nos três idiomas, seja um desses casos, e que todo corpo e todo `Content-Length` mostrados nas lições correspondam a eles. O Markdown das lições nunca é executado. Instaladores, comportamento do Windows PowerShell além da regra documentada do `curl.exe`, outros clientes, formatação de transcrições verbosas e tempos continuam não verificados. As verificações de estrutura são estruturais, não uma avaliação de qualidade semântica.

## Critérios de aceite

- [ ] AC-02.01 · Encerramento da Sprint 01 registrado e governança inalterada
- [ ] AC-02.02 · Especificação trilíngue e escopo da evidência
- [ ] AC-02.03 · Exatamente oito lições do M00, 24 arquivos localizados
- [ ] AC-02.04 · Estrutura controlada de lição e navegação validadas
- [ ] AC-02.05 · 93 IDs, caminhos e dependências preservados; 85 entradas planejadas
- [ ] AC-02.06 · Comandos e resultados publicados correspondem às verificações fixas da Practice API
- [ ] AC-02.07 · Prática somente em loopback, com dados fictícios e sem credenciais
- [ ] AC-02.08 · Testes negativos de publicação e de estrutura de lição
- [ ] AC-02.09 · Três runners aprovados com logs reais
- [ ] AC-02.10 · Codex Review no HEAD exato e auditoria independente
- [ ] AC-02.11 · Squash autorizado e encerramento pós-merge
