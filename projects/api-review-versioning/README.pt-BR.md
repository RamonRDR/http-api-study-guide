# API Review & Versioning Plan

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Revisar o design de uma API e escrever um plano de versionamento e descontinuação

## Pré-requisitos

[Versionamento e evolução](../../modules/m04/versioning/README.pt-BR.md) e [Testes de contrato e mocks](../../modules/m07/contract-testing/README.pt-BR.md).

Inicie uma Practice API nova (python practice-api/inventory_api.py) antes da validação: os comandos supõem os dados originais e contadores ainda não usados, e rodam na ordem mostrada. No Windows, digite curl.exe; os comandos foram escritos para bash, então use Git Bash ou WSL com o Windows PowerShell 5.1.

## Cenário

A gestão de produto quer renomear priceCents para price com moeda e acrescentar um campo warehouse aos produtos. Antes de alguém mudar código, você vai revisar a API atual como revisor sênior e escrever o plano de versionamento e descontinuação que mantém os clientes atuais funcionando.

## Instruções

Baixe o contrato e leia-o junto com as respostas reais dos outros comandos de validação. Liste o que a API faz bem e pelo menos cinco achados concretos de revisão, cada um com severidade e uma mudança sugerida: nomes, erros, paginação, cache e documentação podem entrar.

Classifique cada mudança pedida como compatível (acrescentar um campo opcional) ou incompatível (renomear ou mudar o tipo de um campo). Para a mudança incompatível, escreva um plano: a nova versão e como os clientes a escolhem, o período em que os dois formatos são servidos, como os clientes são avisados (cabeçalhos Deprecation e Sunset, changelog, contrato) e como os testes de contrato protegem a versão antiga até ela ser removida.

Escreva o plano como review.md com uma tabela de cronograma e um checklist para a entrega.

## Resultados esperados

Quatro respostas que você pode citar na revisão:

```text
Passo  Status   Media type
1      200      application/json
2      200      application/json
3      200      application/json
4      404      application/problem+json
```

O health check informa `{"apiVersion":"0.8.0","status":"ok"}`, a versão que os clientes podem registrar. O produto 1 é `{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"}`, o formato que renomear priceCents quebraria. Os erros usam problem details, como em `{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}`.

## Validação

Rode estes comandos e compare cada status e media type com a tabela de Resultados esperados. Qualquer diferença indica que suas anotações ou seu ambiente precisam de uma segunda olhada; reinicie o servidor e rode tudo de novo desde o início.

```bash
curl -s -o openapi.json http://127.0.0.1:8080/openapi.json
curl -i http://127.0.0.1:8080/health
curl -i http://127.0.0.1:8080/products/1
curl -i http://127.0.0.1:8080/products/999
```

Quando terminar, compare seu trabalho com a [solução de referência](solution/README.pt-BR.md).

## Rubrica

Pontue cada critério como 0 (ausente), 1 (parcial) ou 2 (completo); 8 ou mais de 10 é aprovado.

- Pelo menos cinco achados, cada um com evidência do contrato ou de uma resposta, severidade e mudança sugerida.
- Mudanças compatíveis e incompatíveis são separadas corretamente.
- O plano de versionamento diz como os clientes escolhem uma versão e por quanto tempo as duas convivem.
- A descontinuação é comunicada por cabeçalhos, changelog e contrato, com datas.
- Os testes de contrato fazem parte do plano para as duas versões até a remoção.

## Segurança

Trabalhe somente com a Practice API local em 127.0.0.1 e seus dados fictícios. Não aponte estes comandos para serviços reais e não cole credenciais reais nas suas anotações.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Resilient Integration](../resilient-integration/README.pt-BR.md)
