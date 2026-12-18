# Quiz Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Conferir conhecimentos de HTTP e APIs de nível Senior com 12 questões determinísticas

## Como usar este quiz

Responda às doze perguntas antes de abrir o gabarito. Cada resposta indica a lição que a ensina; quando um status faz parte da resposta, o gabarito mostra o comando que o devolve na Inventory Practice API local, verificado pelo guia. Busque pelo menos 10 acertos e revise as lições por trás das que errar.

## Perguntas

### 1. Qual mudança em uma resposta publicada quebra clientes existentes?

- A: Acrescentar um novo campo opcional
- B: Acrescentar um novo endpoint
- C: Documentar um cabeçalho existente
- D: Remover ou renomear um campo que os clientes leem

### 2. Quais cabeçalhos de resposta anunciam que um endpoint está descontinuado e quando deixará de funcionar?

- A: Cache-Control e Expires
- B: Deprecation e Sunset
- C: Retry-After e Warning
- D: Allow e Vary

### 3. Um usuário troca o id em /orders/123 para /orders/124 e vê o pedido de outro cliente. Que risco é esse?

- A: Falta de rate limiting
- B: Cross-site scripting
- C: Broken object level authorization
- D: Configuração fraca de TLS

### 4. Uma chave de API válida, só de leitura, chama /lab/admin. Qual resposta mostra o menor privilégio funcionando?

- A: 403, porque a chave é conhecida, mas não tem o scope admin
- B: 200, porque a chave é válida
- C: 401, porque chaves de API nunca são aceitas
- D: 404, para esconder toda função de admin de todos os usuários

### 5. Como um receptor deve verificar um webhook assinado?

- A: Conferir se o IP do remetente parece conhecido
- B: Recalcular o HMAC sobre id, timestamp e corpo cru, comparar em tempo constante e rejeitar timestamps antigos
- C: Interpretar o JSON primeiro e assinar o objeto interpretado
- D: Aceitar se o cabeçalho de assinatura estiver presente

### 6. O mesmo id de evento de webhook chega duas vezes. O que o receptor deve fazer?

- A: Confirmar o recebimento e pular o trabalho já feito para aquele id
- B: Processar de novo, já que retries nunca acontecem
- C: Responder 500 para o remetente parar
- D: Desativar o webhook

### 7. Por que enviar um cabeçalho X-Request-ID com uma requisição?

- A: Para autenticar o cliente
- B: Para tornar a resposta cacheável
- C: Para contornar limites de taxa
- D: Para achar a mesma requisição nos logs do cliente e do servidor

### 8. Um cliente coloca o token na query string. Por que isso é um problema mesmo com HTTPS?

- A: HTTPS não criptografa query strings
- B: Servidores não conseguem ler query strings
- C: URLs são gravadas em logs, históricos e cabeçalhos Referer
- D: Tokens em URLs expiram mais rápido

### 9. Uma chamada GraphQL responde HTTP 200 com um array errors. O que o cliente deve concluir?

- A: A operação pode ter falhado; leia o array errors, não só o status
- B: Tudo deu certo, porque o status é 200
- C: O servidor está mal configurado
- D: A requisição precisa ser repetida

### 10. Milhares de clientes repetem chamadas a um serviço que falhou nos mesmos intervalos fixos. O que reduz o pico?

- A: Timeouts mais curtos
- B: Mais retries por cliente
- C: Repetir também requisições POST
- D: Backoff exponencial com jitter aleatório e um orçamento de retries

### 11. Uma resposta contém dados da conta de um usuário e passa por uma CDN. Qual Cache-Control é adequado?

- A: public, max-age=3600
- B: s-maxage=600
- C: private, ou no-store se não puder ser guardada de jeito nenhum
- D: Nenhum cabeçalho, para os caches decidirem

### 12. O provedor acrescenta um novo campo a uma resposta. Como um cliente bem escrito deve reagir?

- A: Falhar na validação, porque o campo é desconhecido
- B: Ignorar o campo que não usa, como um leitor tolerante
- C: Repetir até o campo sumir
- D: Trocar para uma versão antiga da API

## Gabarito

### 1

Resposta: D. Remover ou renomear um campo que os clientes leem

Remover ou renomear um campo quebra quem o lê; acréscimos são compatíveis para clientes tolerantes. Mudanças que quebram exigem nova versão e um período de descontinuação.

Lição: [Versionamento e evolução](../../modules/m04/versioning/README.pt-BR.md)

### 2

Resposta: B. Deprecation e Sunset

Deprecation (RFC 9745) marca o recurso como descontinuado e Sunset (RFC 8594) dá a data em que ele sai; um Link pode apontar para notas de migração.

Lição: [Versionamento e evolução](../../modules/m04/versioning/README.pt-BR.md)

### 3

Resposta: C. Broken object level authorization

A autenticação passou, mas o servidor nunca conferiu se este usuário pode ler este objeto. Confira a posse em todo acesso a objeto.

Lição: [Riscos comuns de segurança em APIs](../../modules/m05/api-security-risks/README.pt-BR.md)

### 4

Resposta: A. 403, porque a chave é conhecida, mas não tem o scope admin

Quem chama está autenticado, então 401 está errado; falta a permissão, então a resposta é 403 e nada é executado.

Lição: [Riscos comuns de segurança em APIs](../../modules/m05/api-security-risks/README.pt-BR.md)

Verificação na Practice API, status 403:

```bash
curl -i -H 'X-API-Key: practice-key-0001' http://127.0.0.1:8080/lab/admin
```

### 5

Resposta: B. Recalcular o HMAC sobre id, timestamp e corpo cru, comparar em tempo constante e rejeitar timestamps antigos

A assinatura cobre os bytes exatos recebidos; interpretar antes os altera. Um cabeçalho de assinatura ausente é respondido com 400.

Lição: [Webhooks e callbacks](../../modules/m06/webhooks/README.pt-BR.md)

Verificação na Practice API, status 400:

```bash
curl -i -H 'Content-Type: application/json' -H 'Webhook-Id: evt_0001' -H 'Webhook-Timestamp: 1798200000' -d '{"type":"stock.low","productId":3,"quantity":4}' http://127.0.0.1:8080/lab/webhooks
```

### 6

Resposta: A. Confirmar o recebimento e pular o trabalho já feito para aquele id

A entrega é pelo menos uma vez, então duplicatas são normais; guarde os ids processados e responda sucesso sem repetir efeitos colaterais.

Lição: [Webhooks e callbacks](../../modules/m06/webhooks/README.pt-BR.md)

### 7

Resposta: D. Para achar a mesma requisição nos logs do cliente e do servidor

Um id de requisição correlaciona uma chamada entre sistemas; o recurso de trace o devolve com 200. Ele não dá nenhuma autoridade.

Lição: [Request IDs, logs e observabilidade](../../modules/m06/observability/README.pt-BR.md)

Verificação na Practice API, status 200:

```bash
curl -i -H 'X-Request-ID: checkout-42' http://127.0.0.1:8080/lab/trace
```

### 8

Resposta: C. URLs são gravadas em logs, históricos e cabeçalhos Referer

O TLS protege a URL no caminho, mas as pontas a guardam em muitos lugares. Envie tokens no cabeçalho Authorization e oculte-os nos logs.

Lição: [Request IDs, logs e observabilidade](../../modules/m06/observability/README.pt-BR.md)

### 9

Resposta: A. A operação pode ter falhado; leia o array errors, não só o status

Muitos servidores GraphQL informam erros de campo dentro de uma resposta 200, às vezes com dados parciais, então checagens só de status deixam falhas passarem.

Lição: [GraphQL, gRPC e WebSockets comparados](../../modules/m07/other-api-styles/README.pt-BR.md)

### 10

Resposta: D. Backoff exponencial com jitter aleatório e um orçamento de retries

O jitter espalha os retries no tempo e o orçamento limita a carga extra, para que o serviço possa se recuperar.

Lição: [Retries e backoff exponencial](../../modules/m06/retries-backoff/README.pt-BR.md)

### 11

Resposta: C. private, ou no-store se não puder ser guardada de jeito nenhum

Caches compartilhados não devem guardar dados pessoais; private os limita ao navegador do usuário e no-store não os guarda em lugar nenhum. O recurso de perfil responde 200 com private, no-cache.

Lição: [Fundamentos de cache HTTP](../../modules/m06/http-caching/README.pt-BR.md)

Verificação na Practice API, status 200:

```bash
curl -i http://127.0.0.1:8080/lab/cache/profile
```

### 12

Resposta: B. Ignorar o campo que não usa, como um leitor tolerante

Clientes devem depender só dos campos que usam, para que provedores possam acrescentar campos sem nova versão. Testes de contrato verificam os campos de que os consumidores dependem.

Lição: [Testes de contrato e mocks](../../modules/m07/contract-testing/README.pt-BR.md)

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Quiz Mid-level](../mid/README.pt-BR.md) · [Próxima: Desafios](../../challenges/README.pt-BR.md)
