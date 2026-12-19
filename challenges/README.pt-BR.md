# Desafios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Resolver 12 desafios práticos conferidos contra respostas fixas da Practice API

## Como usar estes desafios

Cada desafio pede uma requisição à Inventory Practice API local. Inicie um servidor novo (python practice-api/inventory_api.py), tente a tarefa só com a dica e depois compare com a solução: o comando e o status mostrados ali são verificados pelo guia. No Windows, digite curl.exe.

## Desafios

### Júnior 1 · Ler um produto

Tarefa: Busque o produto 3 com a linha de status e os cabeçalhos, depois diga a categoria, o media type e como os caches podem tratá-lo.

Dica: O curl -i mostra os cabeçalhos antes do corpo; procure Content-Type e Cache-Control.

Lições: [GET e HEAD](../modules/m01/get-and-head/README.pt-BR.md), [Lendo uma troca HTTP crua](../modules/m00/reading-an-exchange/README.pt-BR.md)

### Júnior 2 · Criar um produto

Tarefa: Crie o produto TOL-003, Cable crimper, na categoria tools, a 2990 centavos, com 25 unidades, e encontre na resposta a URL do novo produto.

Dica: Envie JSON com um cabeçalho Content-Type e leia o cabeçalho Location.

Lições: [POST](../modules/m01/post/README.pt-BR.md)

### Júnior 3 · Ler um problem detail

Tarefa: Peça o produto 999 e explique o erro usando só os campos do corpo da resposta.

Dica: Confira primeiro o Content-Type: application/problem+json tem type, title, status e detail.

Lições: [Problem Details (RFC 9457)](../modules/m02/problem-details/README.pt-BR.md), [Diagnosticando requisições com falha](../modules/m02/diagnosing-failures/README.pt-BR.md)

### Júnior 4 · Buscar com um espaço

Tarefa: Busque os produtos cujo nome contém box large, deixando o curl codificar o espaço por você.

Dica: Combine -G com --data-urlencode para o valor ir para a query string.

Lições: [Query strings e parâmetros](../modules/m01/query-strings/README.pt-BR.md)

### Pleno 1 · Revalidar o catálogo

Tarefa: Você tem o catálogo com ETag "catalog-v1". Pergunte se ele mudou sem baixá-lo de novo.

Dica: Envie o ETag, com as aspas, no If-None-Match.

Lições: [ETags e requisições condicionais](../modules/m06/conditional-requests/README.pt-BR.md), [Fundamentos de cache HTTP](../modules/m06/http-caching/README.pt-BR.md)

### Pleno 2 · Atualizar sem perder mudanças

Tarefa: Defina lowStockThreshold como 8 em /lab/settings de modo que a mudança seja recusada se alguém tiver mudado as configurações desde sua leitura da versão settings-v1.

Dica: Use PUT com If-Match levando o ETag que você leu.

Lições: [ETags e requisições condicionais](../modules/m06/conditional-requests/README.pt-BR.md)

### Pleno 3 · Seguir a próxima página

Tarefa: Liste os produtos de dois em dois e busque a segunda página usando o link que a primeira página fornece.

Dica: A primeira página envia um cabeçalho Link com rel="next"; copie a URL dele como está.

Lições: [Paginação](../modules/m04/pagination/README.pt-BR.md)

### Pleno 4 · Chamar com um token bearer

Tarefa: Pergunte a /lab/whoami quem você é, autenticando com o token de prática publicado practice-token-reader.

Dica: O token vai no cabeçalho Authorization depois da palavra Bearer.

Lições: [Bearer tokens](../modules/m05/bearer-tokens/README.pt-BR.md), [Autenticação versus autorização](../modules/m05/authn-vs-authz/README.pt-BR.md)

### Sênior 1 · Exigir uma pré-condição

Tarefa: Mostre que o recurso de configurações recusa uma atualização às cegas e explique por que um servidor deve exigi-la para configuração compartilhada.

Dica: Envie o PUT sem If-Match.

Lições: [ETags e requisições condicionais](../modules/m06/conditional-requests/README.pt-BR.md), [Projetando erros consistentes](../modules/m04/error-design/README.pt-BR.md)

### Sênior 2 · Verificar o menor privilégio

Tarefa: Prove que o token de leitura não alcança o recurso de admin e diga o que um 200 aqui significaria para a API.

Dica: Chame /lab/admin com Bearer practice-token-reader.

Lições: [Riscos comuns de segurança em APIs](../modules/m05/api-security-risks/README.pt-BR.md), [Autenticação versus autorização](../modules/m05/authn-vs-authz/README.pt-BR.md)

### Sênior 3 · Planejar um retry

Tarefa: Chame o recurso instável uma vez e escreva a regra de retry que seu cliente deve seguir, com base só na resposta.

Dica: Leia o status e o Retry-After; o método é GET.

Lições: [Retries e backoff exponencial](../modules/m06/retries-backoff/README.pt-BR.md)

### Sênior 4 · Rastrear uma requisição

Tarefa: Envie uma requisição com seu próprio id de correlação e confirme que o servidor o usou, para que o suporte ache sua chamada nos logs.

Dica: Use o cabeçalho X-Request-ID em /lab/trace.

Lições: [Request IDs, logs e observabilidade](../modules/m06/observability/README.pt-BR.md)

## Soluções

### Solução: Júnior 1 · Ler um produto

Status esperado 200:

```bash
curl -i http://127.0.0.1:8080/products/3
```

A resposta é 200 com application/json e Cache-Control: no-store, então nenhum cache pode guardá-la; a categoria está no corpo.

### Solução: Júnior 2 · Criar um produto

Status esperado 201:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

A API responde 201 Created e Location: /products/7 em um servidor novo.

### Solução: Júnior 3 · Ler um problem detail

Status esperado 404:

```bash
curl -i http://127.0.0.1:8080/products/999
```

A resposta é 404 com um problem detail; o detail diz que nenhum produto tem esse id, e o status no corpo coincide com a linha de status.

### Solução: Júnior 4 · Buscar com um espaço

Status esperado 200:

```bash
curl -G --data-urlencode 'q=box large' http://127.0.0.1:8080/products
```

O curl envia q=box%20large e a API responde 200 com os produtos correspondentes.

### Solução: Pleno 1 · Revalidar o catálogo

Status esperado 304:

```bash
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

304 Not Modified não tem corpo: continue usando sua cópia.

### Solução: Pleno 2 · Atualizar sem perder mudanças

Status esperado 200:

```bash
curl -i -X PUT -H 'Content-Type: application/json' -H 'If-Match: "settings-v1"' -d '{"lowStockThreshold":8}' http://127.0.0.1:8080/lab/settings
```

A primeira atualização responde 200 com um novo ETag; repeti-la com settings-v1 agora daria 412.

### Solução: Pleno 3 · Seguir a próxima página

Status esperado 200:

```bash
curl -i 'http://127.0.0.1:8080/products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19'
```

A segunda página responde 200 com os produtos 3 e 4 e outro link next; nunca monte o cursor por conta própria.

### Solução: Pleno 4 · Chamar com um token bearer

Status esperado 200:

```bash
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/whoami
```

A resposta é 200 com o subject e o scope de leitura; sem o cabeçalho a mesma chamada recebe 401.

### Solução: Sênior 1 · Exigir uma pré-condição

Status esperado 428:

```bash
curl -i -X PUT -H 'Content-Type: application/json' -d '{"lowStockThreshold":8}' http://127.0.0.1:8080/lab/settings
```

428 Precondition Required impede atualizações perdidas: todo escritor precisa provar qual versão leu.

### Solução: Sênior 2 · Verificar o menor privilégio

Status esperado 403:

```bash
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/admin
```

403 com insufficient_scope está correto; um 200 seria broken function level authorization.

### Solução: Sênior 3 · Planejar um retry

Status esperado 503:

```bash
curl -i http://127.0.0.1:8080/lab/flaky
```

503 com Retry-After: 1 em um GET idempotente: espere pelo menos um segundo, acrescente jitter e limite as tentativas.

### Solução: Sênior 4 · Rastrear uma requisição

Status esperado 200:

```bash
curl -i -H 'X-Request-ID: checkout-42' http://127.0.0.1:8080/lab/trace
```

A resposta é 200 e devolve checkout-42 no cabeçalho X-Request-ID e como requestId no corpo.

## Navegação

[Guia](../docs/localized/README.pt-BR.md) · [Anterior: Quiz Senior](../quizzes/senior/README.pt-BR.md) · [Próxima: Perguntas de entrevista técnica](../interviews/questions/README.pt-BR.md)
