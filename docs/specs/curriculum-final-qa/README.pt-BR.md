# Sprint 16 · Curriculum Final QA

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: uma revisão final de qualidade do guia publicado antes das sprints de identidade visual, apresentação e release. Ela adiciona `scripts/curriculum_qa.py`, uma verificação somente leitura que mantém os três idiomas alinhados e as URLs dentro da política do guia, roda essa verificação no CI, registra a revisão abaixo e corrige o que a revisão encontrou. Nenhuma entrada, ID, caminho, registro de avaliação, entrada de referência ou comportamento da Practice API muda; a Practice API continua na 0.8.0 e o lock de referência da Sprint 15 continua fixado no mesmo commit.

## Método

As verificações mecânicas cobrem todo documento Markdown rastreado: 406 documentos em 135 trios de idiomas mais o modelo de pull request em inglês, incluindo as 93 entradas do currículo. Em cada trio, a contagem de linhas, os níveis de título e os blocos de código (cercados com qualquer recuo, também dentro de citações e itens de lista, ou recuados com quatro espaços) precisam coincidir; blocos marcados `text` trazem prosa ou saída e podem ser traduzidos, todo outro bloco (bash, powershell, http, json, python) precisa ser idêntico byte a byte, e nas páginas do currículo os trechos de código inline precisam ser os mesmos nos três idiomas. Todo trio tem as mesmas URLs, inclusive nos blocos text. Toda página precisa ficar dentro de um subconjunto de Markdown que a verificação consegue comparar: sem HTML bruto, títulos no formato ATX na coluna 0, finais de linha LF, sem sublinhados Setext nem quebras temáticas, e código inline como trechos de uma crase fechados na mesma linha. A única exceção é a apresentação dos READMEs: o cabeçalho e a tabela do roteiro exatos que `scripts/presentation.py` gera podem conter HTML, e o gate de apresentação os compara byte a byte. Todas as 1.368 URLs, qualquer que seja a caixa do esquema, precisam ser loopback, um nome de exemplo reservado, o host de exemplo de uma ilustração de sintaxe ou um host de documentação permitido com https (json-schema.org), e nenhuma página pode manter `TODO`, `TBD`, `FIXME`, `XXX` ou `lorem ipsum`. Os gates existentes continuam rodando sem mudança: os validadores de bootstrap e de currículo, os geradores da referência e das avaliações, os casos de contrato da Practice API, o lock de referência do Learning Hub e os comandos de cada módulo com urllib e curl em servidores novos.

Revisão humana, por risco: as seções Conceitos das 65 lições em inglês, as 100 entradas da referência (intenção e efeito), as 36 perguntas de quiz com suas respostas e toda citação de RFC foram lidas em busca de correção técnica. Português e espanhol foram comparados pelas verificações mecânicas de paridade e pela leitura dos trechos que mudaram. Comandos e status não foram julgados de novo à mão, porque o smoke de cada módulo executa todos eles.

## Achados

| ID | Severidade | Onde | Observado | Resolução |
| --- | --- | --- | --- | --- |
| QA16-001 | Menor | Lição de CORS do M05, Conceitos, três idiomas | "Para outros métodos" sugeria que todo método exceto GET dispara um preflight; um POST de formulário é uma requisição simples e não dispara | Reescrito para nomear o que não é simples: PUT ou DELETE, um POST com corpo JSON ou um cabeçalho como Authorization; o diagrama diz non-simple |
| QA16-002 | Menor | Lição de corpo da mensagem do M01, Conceitos, três idiomas | "Algumas mensagens nunca têm corpo" listava a maioria das requisições GET e DELETE ao lado de respostas que nunca têm corpo | Separado em respostas que nunca têm corpo e requisições que normalmente não levam um |

Nenhum achado bloqueante ou maior. As oito RFCs citadas (3339, 6750, 7396, 7519, 8259, 8594, 9457 e 9745) apontam os documentos certos.

## Limitações

A revisão é por risco: leu as partes que fazem afirmações técnicas, não cada frase dos 279 arquivos do currículo nos três idiomas. A qualidade da tradução além da estrutura e do código se apoia nas revisões anteriores de cada sprint. Links de documentação externa são verificados pela política, não pela disponibilidade. Um host escrito sem esquema não é URL para esta verificação; os smokes dos módulos recusam qualquer comando curl que não aponte para http://127.0.0.1:8080.

## Critérios de aceite

- [ ] AC-16.01 · Estado da Sprint 15 registrado e governança inalterada
- [ ] AC-16.02 · Especificação trilíngue com método, achados e limitações
- [ ] AC-16.03 · A verificação de QA do currículo cobre todo documento Markdown rastreado e roda no CI
- [ ] AC-16.04 · Os três idiomas mantêm as mesmas linhas, títulos, blocos de código e código inline do currículo
- [ ] AC-16.05 · Toda URL é loopback, um exemplo reservado ou um host de documentação permitido; nenhum marcador de texto inacabado
- [ ] AC-16.06 · Revisão humana por risco registrada com cobertura e IDs de achados
- [ ] AC-16.07 · Todo achado corrigido nos três idiomas, ou registrado como aceito com um motivo
- [ ] AC-16.08 · 93 IDs, caminhos, registros, entradas de referência, Practice API 0.8.0 e o lock de referência inalterados
- [ ] AC-16.09 · O roadmap mostra as sprints integradas e esta sprint em andamento
- [ ] AC-16.10 · Testes de regressão para a verificação de QA; três runners passam com logs reais
- [ ] AC-16.11 · Codex Review no HEAD exato e auditoria independente
- [ ] AC-16.12 · Squash autorizado e encerramento pós-merge
