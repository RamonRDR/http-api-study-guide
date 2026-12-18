# Sprint 11 · Referência de HTTP e APIs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: as doze categorias de referência do M09 (36 documentos Markdown) com 100 entradas: Métodos (9), Status codes (12), Cabeçalhos de requisição (10), Cabeçalhos de resposta (10), Media types (6), Esquemas de autenticação (8), Diretivas de cache (8), Cabeçalhos CORS (6), Opções do curl (12), URLs e parâmetros de query (6), Formatos de erro e problem details (5) e Elementos do OpenAPI (8). Cada entrada traz a intenção, a sintaxe, o efeito e as diferenças entre clientes (curl, PowerShell, urllib do Python e navegadores), e a maioria acrescenta um exemplo na Practice API com seu status. `reference/catalog.json` é a fonte única; `scripts/reference.py` gera as páginas, e o validador do currículo exige que cada página publicada seja igual à sua geração. A Inventory Practice API continua na 0.8.0 e nenhuma lição ou projeto publicado muda. Produtos, dataset, IDs estáveis, pré-requisitos, o inventário Standard e as 8 entradas planejadas restantes não mudam.

## Escopo das evidências

O verificador do catálogo exige as categorias e as contagens de entradas do manifesto, nomes de entrada únicos, sintaxe em uma linha, prosa simples nos três idiomas (sem marcação Markdown ou HTML e sem referências de caractere) e exemplos que são um único comando curl que só alcança `http://127.0.0.1:8080/`; um arquivo que um exemplo envia é declarado no catálogo, e a página mostra como criá-lo. O smoke do M09 exige que cada exemplo seja um comando que as lições ou projetos já verificam, com o mesmo status, e o roda com `urllib` e curl em um servidor novo só para ele, contra a resposta esperada daquela lição. Os testes rejeitam página editada, catálogo ausente, chaves duplicadas, prosa insegura, URLs externas e exemplos que não são casos verificados. Os textos de intenção, efeito e diferenças entre clientes são revisados por pessoas, não executados; o comportamento de PowerShell, navegadores e outros clientes descrito ali continua não verificado. TRACE e CONNECT não têm exemplo: a Practice API responde a eles com a página HTML 501 da biblioteca padrão, não com problem+json.

## Critérios de aceitação

- [ ] AC-11.01 · Estado da Sprint 10 registrado e governança inalterada
- [ ] AC-11.02 · Especificação trilíngue e escopo das evidências
- [ ] AC-11.03 · Catálogo como fonte única com páginas geradas, aplicado pelo validador do currículo
- [ ] AC-11.04 · Exatamente doze categorias do M09, 36 arquivos localizados, 100 entradas conforme as metas
- [ ] AC-11.05 · Intenção, sintaxe, efeito e diferenças entre clientes em toda entrada e idioma
- [ ] AC-11.06 · 93 IDs, caminhos e dependências preservados; 8 entradas planejadas
- [ ] AC-11.07 · Todo exemplo é um comando verificado de lição com o mesmo status e passa em servidor novo
- [ ] AC-11.08 · Exemplos só em loopback, com dados fictícios e credenciais de prática publicadas
- [ ] AC-11.09 · Testes de regressão do verificador do catálogo, do gerador e do smoke do M09
- [ ] AC-11.10 · Três runners passam com logs reais
- [ ] AC-11.11 · Codex Review no HEAD exato e auditoria independente
- [ ] AC-11.12 · Squash autorizado e fechamento pós-merge
