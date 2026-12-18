# Quiz Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Conferir conhecimentos de HTTP e APIs de nível Mid-level com 12 questões determinísticas

## Como usar este quiz

Responda às doze perguntas antes de abrir o gabarito. Cada resposta indica a lição que a ensina; quando um status faz parte da resposta, o gabarito mostra o comando que o devolve na Inventory Practice API local, verificado pelo guia. Busque pelo menos 10 acertos e revise as lições por trás das que errar.

## Perguntas

### 1. Um POST em /products omite o campo obrigatório quantity. Qual status e por quê?

- A: 400, porque o JSON não pode ser interpretado
- B: 201, porque campos ausentes recebem valores padrão
- C: 422, porque o JSON é válido, mas viola o schema
- D: 415, porque o media type está errado

### 2. Por que a Practice API prefere cursor a offset para paginar produtos?

- A: Cursores permitem páginas maiores que offsets
- B: Offsets não são válidos em uma query string
- C: Cursores fazem o servidor pular a autenticação
- D: Um cursor continua depois do último item visto, então inserções e exclusões não deslocam as páginas

### 3. Qual media type a Practice API usa em todo corpo de erro?

- A: application/problem+json
- B: text/html
- C: application/json com uma string de erro
- D: text/plain

### 4. Qual valor de Idempotency-Key a Practice API rejeita antes de fazer qualquer coisa?

- A: order-2026-0001
- B: order 1, porque contém um espaço
- C: Uma chave já usada antes com o mesmo corpo
- D: Qualquer chave com mais de 8 caracteres

### 5. Antes de confiar em um JWT, o que o servidor precisa conferir?

- A: Só que o payload decodifica como base64url
- B: Só a claim exp
- C: Nada, porque um JWT é criptografado
- D: A assinatura com o algoritmo esperado, depois exp, iss e aud

### 6. Qual fluxo do OAuth 2.0 serve para um app de navegador ou celular que faz login de um usuário?

- A: Resource owner password credentials
- B: Authorization code com PKCE
- C: Implicit flow
- D: Client credentials

### 7. Um script chama a API com curl e uma Origin que a API não permite. O que acontece?

- A: O curl recebe a resposta normal; CORS só é aplicado por navegadores
- B: O servidor responde 403
- C: O curl se recusa a enviar a requisição
- D: O servidor responde 401

### 8. Um cliente recebe 429 com Retry-After: 60. O que ele deve fazer?

- A: Tentar de novo na hora com outra conexão
- B: Trocar para outra chave de API
- C: Esperar pelo menos 60 segundos antes de tentar de novo
- D: Tratar como falha permanente

### 9. O que Cache-Control: no-cache significa?

- A: Nunca guardar a resposta
- B: Guardar, mas revalidar com o servidor antes de cada reuso
- C: Guardar só no navegador
- D: Guardar por uma hora

### 10. Um PUT em /lab/settings não tem cabeçalho If-Match. O que a Practice API responde?

- A: 200, e as configurações mudam
- B: 412 Precondition Failed
- C: 428 Precondition Required
- D: 409 Conflict

### 11. Qual cabeçalho de resposta diz aos caches que existem uma versão comprimida e outra sem compressão?

- A: Content-Length
- B: ETag
- C: Accept-Encoding
- D: Vary: Accept-Encoding

### 12. Qual requisição é segura para repetir automaticamente depois de um 503?

- A: Um GET, com backoff e o atraso do Retry-After
- B: Um POST sem Idempotency-Key
- C: Qualquer requisição, na hora e sem limite
- D: Nenhuma; 503 nunca é temporário

## Gabarito

### 1

Resposta: C. 422, porque o JSON é válido, mas viola o schema

Erros de sintaxe são 400; um documento bem formado que viola o schema, como um campo obrigatório ausente, é 422.

Lição: [Descrevendo dados com JSON Schema](../../modules/m03/json-schema/README.pt-BR.md)

Verificação na Practice API, status 422:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990}' http://127.0.0.1:8080/products
```

### 2

Resposta: D. Um cursor continua depois do último item visto, então inserções e exclusões não deslocam as páginas

Um offset conta linhas, então mudanças entre requisições pulam ou repetem itens; um cursor nomeia uma posição. O tamanho da página ainda tem limite: limit=101 responde 400.

Lição: [Paginação](../../modules/m04/pagination/README.pt-BR.md)

Verificação na Practice API, status 400:

```bash
curl -i 'http://127.0.0.1:8080/products?limit=101'
```

### 3

Resposta: A. application/problem+json

Os erros seguem os problem details da RFC 9457, com type, title, status e detail, por exemplo o 422 para um preço negativo.

Lição: [Projetando erros consistentes](../../modules/m04/error-design/README.pt-BR.md)

Verificação na Practice API, status 422:

```bash
curl -i -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"priceCents":-5}' http://127.0.0.1:8080/products/1
```

### 4

Resposta: B. order 1, porque contém um espaço

As chaves precisam ter de 1 a 255 caracteres ASCII visíveis, então um espaço dá 400. Reusar uma chave com o mesmo corpo repete a primeira resposta.

Lição: [Chaves de idempotência e retries seguros](../../modules/m04/idempotency-keys/README.pt-BR.md)

Verificação na Practice API, status 400:

```bash
curl -i -H 'Idempotency-Key: order 1' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### 5

Resposta: D. A assinatura com o algoritmo esperado, depois exp, iss e aud

Um JWT assinado pode ser lido por qualquer um; a confiança vem de verificá-lo. Um token com alg none é recusado com 401.

Lição: [JSON Web Tokens: estrutura e armadilhas](../../modules/m05/jwt/README.pt-BR.md)

Verificação na Practice API, status 401:

```bash
curl -i -H 'Authorization: Bearer eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJhdWQiOiJpbnZlbnRvcnkiLCJleHAiOjQxMDI0NDQ4MDAsImlzcyI6InByYWN0aWNlLWFwaSIsInNjb3BlIjoicmVhZCIsInN1YiI6ImxlYXJuZXIifQ.' http://127.0.0.1:8080/lab/jwt
```

### 6

Resposta: B. Authorization code com PKCE

Authorization code com PKCE mantém os tokens fora da URL e protege o code. Client credentials é para chamadas entre máquinas; os fluxos password e implicit são desaconselhados.

Lição: [Conceitos de OAuth 2.0 e OpenID Connect](../../modules/m05/oauth-oidc-overview/README.pt-BR.md)

### 7

Resposta: A. O curl recebe a resposta normal; CORS só é aplicado por navegadores

A API responde 200 sem cabeçalhos CORS, e só um navegador esconderia essa resposta da página. CORS não é controle de acesso.

Lição: [Cross-Origin Resource Sharing (CORS)](../../modules/m05/cors/README.pt-BR.md)

Verificação na Practice API, status 200:

```bash
curl -i -H 'Origin: http://localhost:4000' http://127.0.0.1:8080/lab/cors
```

### 8

Resposta: C. Esperar pelo menos 60 segundos antes de tentar de novo

O Retry-After diz quanto esperar; tentar antes só aumenta a carga, e trocar de chave para fugir do limite viola os termos da API.

Lição: [Rate limiting e proteção contra abuso](../../modules/m05/rate-limiting/README.pt-BR.md)

### 9

Resposta: B. Guardar, mas revalidar com o servidor antes de cada reuso

no-cache permite guardar, mas exige revalidação; no-store proíbe guardar; private limita o armazenamento ao navegador do usuário. O recurso de perfil envia private, no-cache com 200.

Lição: [Diretivas Cache-Control](../../modules/m06/cache-control/README.pt-BR.md)

Verificação na Practice API, status 200:

```bash
curl -i http://127.0.0.1:8080/lab/cache/profile
```

### 10

Resposta: C. 428 Precondition Required

O recurso exige uma pré-condição, então um If-Match ausente dá 428. Um ETag desatualizado no If-Match dá 412.

Lição: [ETags e requisições condicionais](../../modules/m06/conditional-requests/README.pt-BR.md)

Verificação na Practice API, status 428:

```bash
curl -i -X PUT -H 'Content-Type: application/json' -d '{"lowStockThreshold":8}' http://127.0.0.1:8080/lab/settings
```

### 11

Resposta: D. Vary: Accept-Encoding

Vary: Accept-Encoding faz os caches guardarem uma cópia por valor de Accept-Encoding. O Accept-Encoding em si é um cabeçalho de requisição. O relatório responde 200 nos dois casos.

Lição: [Compressão e tamanho do payload](../../modules/m06/compression/README.pt-BR.md)

Verificação na Practice API, status 200:

```bash
curl -i --compressed http://127.0.0.1:8080/lab/report
```

### 12

Resposta: A. Um GET, com backoff e o atraso do Retry-After

Requisições idempotentes podem ser repetidas com backoff limitado; um POST precisa antes de uma Idempotency-Key. /lab/flaky responde 503 com Retry-After: 1 na primeira chamada.

Lição: [Retries e backoff exponencial](../../modules/m06/retries-backoff/README.pt-BR.md)

Verificação na Practice API, status 503:

```bash
curl -i http://127.0.0.1:8080/lab/flaky
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Quiz Junior](../junior/README.pt-BR.md) · [Próxima: Quiz Senior](../senior/README.pt-BR.md)
