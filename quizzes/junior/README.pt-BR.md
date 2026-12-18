# Quiz Junior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Conferir conhecimentos de HTTP e APIs de nível Junior com 12 questões determinísticas

## Como usar este quiz

Responda às doze perguntas antes de abrir o gabarito. Cada resposta indica a lição que a ensina; quando um status faz parte da resposta, o gabarito mostra o comando que o devolve na Inventory Practice API local, verificado pelo guia. Busque pelo menos 10 acertos e revise as lições por trás das que errar.

## Perguntas

### 1. Em http://127.0.0.1:8080/products?category=storage, qual parte é a query string?

- A: /products
- B: category=storage
- C: 127.0.0.1
- D: 8080

### 2. O que uma requisição HEAD devolve em comparação com um GET na mesma URL?

- A: O mesmo status e cabeçalhos, sem corpo
- B: Só o corpo, sem cabeçalhos
- C: Uma lista dos métodos permitidos
- D: Nada, porque HEAD está obsoleto

### 3. Qual status a Practice API devolve quando um POST em /products cria um produto?

- A: 200 OK
- B: 204 No Content
- C: 201 Created
- D: 202 Accepted

### 4. Qual método é seguro, ou seja, não deve mudar estado no servidor?

- A: POST
- B: PATCH
- C: DELETE
- D: GET

### 5. Um PUT em /products/4 envia só o campo quantity. O que a Practice API responde?

- A: 422, porque o PUT substitui o produto inteiro e faltam campos obrigatórios
- B: 200, e só a quantity muda
- C: 201, e um novo produto é criado
- D: 405, porque PUT não é permitido

### 6. O que um código de status da classe 5xx diz ao cliente?

- A: A requisição estava malformada e precisa ser corrigida
- B: O recurso mudou para outra URL
- C: A requisição deu certo sem corpo
- D: O servidor falhou ao tratar uma requisição que pode ser válida

### 7. Uma requisição a /lab/whoami sem nenhuma credencial recebe qual status?

- A: 403 Forbidden
- B: 401 Unauthorized
- C: 404 Not Found
- D: 400 Bad Request

### 8. Você roda curl -i em uma URL que responde 301. O que acontece sem -L?

- A: O curl segue o cabeçalho Location automaticamente
- B: O curl sai com um código de erro
- C: O curl imprime a resposta 301 e para
- D: O curl repete a mesma URL

### 9. Qual destes corpos de requisição é JSON válido?

- A: {sku: "TOL-003"}
- B: {"sku": "TOL-003",}
- C: {"sku": "TOL-003"}
- D: {'sku': 'TOL-003'}

### 10. Um cliente envia Accept: text/csv para /products/1, mas a API só produz JSON. Qual é a resposta?

- A: 200 com corpo CSV
- B: 406 Not Acceptable
- C: 415 Unsupported Media Type
- D: 400 Bad Request

### 11. curl -d sku=TOL-003 envia um corpo com qual Content-Type quando você não define nenhum?

- A: application/json
- B: text/plain
- C: multipart/form-data
- D: application/x-www-form-urlencoded

### 12. Qual opção do curl faz uma resposta 4xx ou 5xx terminar o comando com código de saída diferente de zero?

- A: --fail
- B: -i
- C: -L
- D: -v

## Gabarito

### 1

Resposta: B. category=storage

Tudo depois de ? é a query string; /products é o path, 127.0.0.1 o host e 8080 a porta.

Lição: [Anatomia de uma URL](../../modules/m00/url-anatomy/README.pt-BR.md)

### 2

Resposta: A. O mesmo status e cabeçalhos, sem corpo

HEAD responde como o GET, sem o corpo: curl -I no produto 6 mostra status 200 e só os cabeçalhos. A lista de métodos permitidos vem do OPTIONS.

Lição: [GET e HEAD](../../modules/m01/get-and-head/README.pt-BR.md)

Verificação na Practice API, status 200:

```bash
curl -I http://127.0.0.1:8080/products/6
```

### 3

Resposta: C. 201 Created

Uma criação responde 201 Created com um cabeçalho Location que aponta para o novo produto.

Lição: [POST](../../modules/m01/post/README.pt-BR.md)

Verificação na Practice API, status 201:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### 4

Resposta: D. GET

GET é seguro, idempotente e cacheável. DELETE é idempotente, mas não seguro; POST e PATCH em geral não são nenhum dos dois.

Lição: [Métodos seguros, idempotentes e cacheáveis](../../modules/m01/safe-idempotent-cacheable/README.pt-BR.md)

### 5

Resposta: A. 422, porque o PUT substitui o produto inteiro e faltam campos obrigatórios

O PUT envia a representação completa, então campos ausentes falham na validação com 422. Para mudar um campo, use PATCH com merge patch.

Lição: [PUT e PATCH](../../modules/m01/put-and-patch/README.pt-BR.md)

Verificação na Practice API, status 422:

```bash
curl -i -X PUT -H 'Content-Type: application/json' -d '{"quantity":40}' http://127.0.0.1:8080/products/4
```

### 6

Resposta: D. O servidor falhou ao tratar uma requisição que pode ser válida

5xx significa falha no servidor; o 503 em /lab/status/503 é um exemplo. Requisições malformadas são 4xx, mudanças de endereço são 3xx e sucesso é 2xx.

Lição: [Classes de status code](../../modules/m02/status-code-classes/README.pt-BR.md)

Verificação na Practice API, status 503:

```bash
curl -i http://127.0.0.1:8080/lab/status/503
```

### 7

Resposta: B. 401 Unauthorized

401 significa que o cliente não está autenticado e vem com WWW-Authenticate. 403 é para um cliente conhecido sem permissão.

Lição: [Autenticação versus autorização](../../modules/m05/authn-vs-authz/README.pt-BR.md)

Verificação na Practice API, status 401:

```bash
curl -i http://127.0.0.1:8080/lab/whoami
```

### 8

Resposta: C. O curl imprime a resposta 301 e para

O curl mostra o 301 com seu Location e para; acrescente -L para segui-lo. PowerShell, urllib e navegadores seguem redirecionamentos por padrão.

Lição: [3xx Redirecionamento](../../modules/m02/redirects/README.pt-BR.md)

Verificação na Practice API, status 301:

```bash
curl -i http://127.0.0.1:8080/lab/status/301
```

### 9

Resposta: C. {"sku": "TOL-003"}

JSON exige chaves e strings entre aspas duplas e não aceita vírgula final; o recurso de eco responde 400 à vírgula final.

Lição: [Sintaxe e tipos do JSON](../../modules/m03/json-syntax/README.pt-BR.md)

Verificação na Practice API, status 400:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003",}' http://127.0.0.1:8080/lab/echo
```

### 10

Resposta: B. 406 Not Acceptable

406 significa que o servidor não consegue produzir nenhum tipo que o cliente aceita. 415 trata do tipo do corpo que o cliente enviou.

Lição: [Content types e negociação](../../modules/m03/content-negotiation/README.pt-BR.md)

Verificação na Practice API, status 406:

```bash
curl -i -H 'Accept: text/csv' http://127.0.0.1:8080/products/1
```

### 11

Resposta: D. application/x-www-form-urlencoded

O curl -d usa codificação de formulário por padrão, então o /products, que só aceita JSON, responde 415; use --json ou defina o Content-Type.

Lição: [Formulários e uploads multipart](../../modules/m03/forms-and-multipart/README.pt-BR.md)

Verificação na Practice API, status 415:

```bash
curl -i -d sku=TOL-003 http://127.0.0.1:8080/products
```

### 12

Resposta: A. --fail

Com --fail, o curl sai com código 22 em um erro HTTP, como o 404 do produto 99. -i mostra cabeçalhos, -L segue redirecionamentos e -v mostra a troca.

Lição: [curl a fundo](../../modules/m07/curl-in-depth/README.pt-BR.md)

Verificação na Practice API, status 404:

```bash
curl -sS --fail http://127.0.0.1:8080/products/99
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Próxima: Quiz Mid-level](../mid/README.pt-BR.md)
