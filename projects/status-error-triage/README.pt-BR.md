# Status & Error Triage

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Classificar um conjunto de requisições com falha e propor a correção de cada uma

## Pré-requisitos

[Diagnosticando requisições com falha](../../modules/m02/diagnosing-failures/README.pt-BR.md).

Inicie uma Practice API nova (python practice-api/inventory_api.py) antes da validação: os comandos supõem os dados originais e contadores ainda não usados, e rodam na ordem mostrada. No Windows, digite curl.exe; os comandos foram escritos para bash, então use Git Bash ou WSL com o Windows PowerShell 5.1.

## Cenário

Um parceiro de integração enviou uma lista de sete requisições que falharam na API de estoque, sem nenhum outro contexto. Você vai reproduzir cada falha, classificá-la, achar a causa e propor a requisição corrigida, e depois provar que três das correções funcionam.

## Instruções

Rode os sete primeiros comandos de validação. Para cada um, escreva uma linha em triage.md com: o status code, sua classe (erro do cliente ou do servidor), a causa em uma frase tirada do problem details e dos cabeçalhos, e quem precisa agir (o cliente, quem opera o servidor ou ninguém, só tentar de novo mais tarde).

Proponha uma requisição corrigida para cada erro do cliente. Três correções já estão na lista de validação como os três últimos comandos: rode-as e confirme que dão certo.

Explique qual cabeçalho você usou no 401, no 405 e no 503, e o que o cliente deve fazer com ele.

## Resultados esperados

Sete falhas seguidas de três correções bem-sucedidas:

```text
Passo  Status   Media type
1      404      application/problem+json
2      400      application/problem+json
3      415      application/problem+json
4      422      application/problem+json
5      405      application/problem+json
6      401      application/problem+json
7      503      application/problem+json
8      200      application/json
9      200      application/json
10     200      application/json
```

O caminho errado devolve `{"detail":"No resource matches this path.","status":404,"title":"Not Found","type":"about:blank"}`; o parâmetro duplicado devolve `{"detail":"Parameter category must appear at most once.","status":400,"title":"Bad Request","type":"about:blank"}`. O 405 traz Allow: GET, HEAD, POST, OPTIONS, o 401 traz WWW-Authenticate e o 503 simulado traz Retry-After: 30. A requisição corrigida do whoami devolve `{"scheme":"Bearer","scopes":["read"],"subject":"reader"}`.

## Validação

Rode estes comandos e compare cada status e media type com a tabela de Resultados esperados. Qualquer diferença indica que suas anotações ou seu ambiente precisam de uma segunda olhada; reinicie o servidor e rode tudo de novo desde o início.

```bash
curl -i http://127.0.0.1:8080/product/1
curl -i 'http://127.0.0.1:8080/products?category=tools&category=cables'
curl -i -H 'Content-Type: text/plain' -d 'hello' http://127.0.0.1:8080/products
curl -i -X PUT -H 'Content-Type: application/json' -d '{"quantity":1}' http://127.0.0.1:8080/products/1
curl -i -X DELETE http://127.0.0.1:8080/products
curl -i http://127.0.0.1:8080/lab/whoami
curl -i http://127.0.0.1:8080/lab/status/503
curl -i http://127.0.0.1:8080/products/1
curl -i 'http://127.0.0.1:8080/products?category=tools'
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/whoami
```

Quando terminar, compare seu trabalho com a [solução de referência](solution/README.pt-BR.md).

## Rubrica

Pontue cada critério como 0 (ausente), 1 (parcial) ou 2 (completo); 8 ou mais de 10 é aprovado.

- As sete falhas foram reproduzidas e classificadas corretamente.
- Cada causa se apoia no problem details ou em um cabeçalho, não em um palpite.
- Todo erro do cliente tem uma requisição corrigida concreta.
- As três correções fornecidas foram rodadas e confirmadas.
- O 503 é tratado como algo a tentar de novo, com a espera tirada do Retry-After.

## Segurança

Trabalhe somente com a Practice API local em 127.0.0.1 e seus dados fictícios. Não aponte estes comandos para serviços reais e não cole credenciais reais nas suas anotações.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: HTTP Message Inspector](../http-message-inspector/README.pt-BR.md) · [Próxima: Inventory API Contract (OpenAPI)](../inventory-api-contract/README.pt-BR.md)
