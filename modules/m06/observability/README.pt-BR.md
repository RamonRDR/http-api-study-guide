# Request IDs, logs e observabilidade

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Rastrear uma requisição com request IDs e registrar dados úteis sem vazar segredos

## Pré-requisitos

[Webhooks e callbacks](../webhooks/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais e contadores ainda não usados. Coloque entre aspas as URLs com ? ou &, para o shell repassá-las sem mudanças.

## Conceitos

Quando uma requisição falha em algum ponto entre um navegador, um gateway e três serviços, você precisa achar todas as linhas de log que ela produziu. Um request ID faz isso: o primeiro componente aceita um ID bem formado vindo do chamador ou gera um, devolve-o em um cabeçalho de resposta como X-Request-ID, repassa-o a cada serviço que chama e o escreve em cada linha de log. Padrões como o W3C Trace Context (o cabeçalho traceparent) levam a mesma ideia entre ferramentas de tracing.

Observabilidade combina logs estruturados, métricas (taxa de requisições, taxa de erros, percentis de latência) e traces. Os logs precisam ser úteis sem virar um vazamento: registre método, caminho, status, duração e o request ID, e mascare credenciais e dados pessoais antes de escrevê-los.

```text
Log it                                   Never log it
request ID, method, path, status         Authorization header, cookies
duration, response size                  passwords, tokens, API keys
client ID, error type                    full card numbers, personal data
redacted query parameters                secrets in query strings or bodies
```

## Exemplos

O recurso de prática devolve o request ID e a entrada de log que escreveria. Mande o seu próprio ID, não mande nenhum, mande um token no cabeçalho e na query string, e mande um ID com um espaço. No Windows, digite curl.exe e use aspas duplas nas URLs e nos cabeçalhos.

```bash
curl -i -H 'X-Request-ID: checkout-42' http://127.0.0.1:8080/lab/trace
curl -i http://127.0.0.1:8080/lab/trace
curl -i -H 'Authorization: Bearer practice-token-reader' 'http://127.0.0.1:8080/lab/trace?view=summary&token=practice-token-reader'
curl -i -H 'X-Request-ID: two words' http://127.0.0.1:8080/lab/trace
```

## Resultados esperados

O seu ID é mantido e ecoado no cabeçalho e no corpo:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 115
Cache-Control: no-store
X-Request-ID: checkout-42

{"log":{"authorization":null,"method":"GET","path":"/lab/trace","query":{},"status":200},"requestId":"checkout-42"}
```

Sem ID, o servidor gera um, começando por req-000001. Com credenciais, a entrada de log guarda só o que é seguro:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 166
Cache-Control: no-store
X-Request-ID: req-000002

{"log":{"authorization":"Bearer [redacted]","method":"GET","path":"/lab/trace","query":{"token":"[redacted]","view":"summary"},"status":200},"requestId":"req-000002"}
```

O ID com espaço não é um ID válido, então o servidor o troca por req-000003 em vez de copiar texto não confiável para os logs.

## Erros comuns

Registrar requisições inteiras, inclusive cabeçalhos Authorization, cookies e corpos com dados pessoais. Colocar tokens na query string, onde todo log de proxy os guarda. Confiar em qualquer ID vindo do chamador sem verificar tamanho e caracteres, o que permite injeção em logs. Gerar um ID novo em cada serviço, e a requisição não pode mais ser seguida.

## Segurança

Logs são copiados, enviados e guardados por muito tempo; trate-os como públicos dentro da organização. Mascare na origem e nunca cole logs reais com tokens em chamados, chats ou ferramentas de IA.

## Atividade guiada

Um cliente diz que o checkout falhou às 14:03 e mostra a página de erro com o request ID checkout-42. Descreva como você acharia a causa passando pelo gateway, pelo serviço de pedidos e pelo de pagamentos, e liste os campos que cada linha de log deveria ter. Depois reescreva esta linha de log para que fique segura: GET /orders?token=abc123 Authorization: Bearer abc123 200 35ms.

## Resumo

Request IDs ligam todas as linhas de log de uma requisição; valide-os ou gere-os, devolva-os ao chamador e registre campos úteis mascarando segredos e dados pessoais.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Webhooks e callbacks](../webhooks/README.pt-BR.md)
