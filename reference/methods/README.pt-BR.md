# Métodos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar as entradas da categoria Métodos por intenção, sintaxe, efeito e diferenças entre clientes

## Como ler esta página

Cada entrada traz a intenção, a sintaxe, o efeito e as diferenças entre clientes (curl, PowerShell, urllib do Python e navegadores). Os exemplos rodam na Inventory Practice API local em 127.0.0.1, com seus dados fictícios; inicie um servidor novo antes de testá-los e digite curl.exe no Windows.

## Entradas

### GET

Intenção: Ler uma representação de um recurso.

Sintaxe: `GET /products/1 HTTP/1.1`

Efeito: Seguro, idempotente e cacheável; o servidor não deve mudar estado. Um corpo em uma requisição GET não tem significado definido.

Diferenças entre clientes: O curl envia GET por padrão; Invoke-RestMethod e urllib.request.urlopen também; navegadores o usam em links e na barra de endereço.

Exemplo na Practice API, status 200:

```bash
curl -i http://127.0.0.1:8080/products/1
```

### HEAD

Intenção: Obter só o status e os cabeçalhos que um GET devolveria.

Sintaxe: `HEAD /products/6 HTTP/1.1`

Efeito: Seguro e idempotente; a resposta não tem corpo, mas pode trazer o Content-Length que o corpo teria.

Diferenças entre clientes: O curl -I envia HEAD (curl -X HEAD espera um corpo que nunca vem); o PowerShell usa -Method Head; o urllib precisa de Request com method HEAD.

Exemplo na Practice API, status 200:

```bash
curl -I http://127.0.0.1:8080/products/6
```

### POST

Intenção: Enviar dados para o recurso processar, normalmente para criar um item de uma coleção.

Sintaxe: `POST /products HTTP/1.1`

Efeito: Não é seguro nem idempotente: repetir pode criar duplicatas, a menos que se use uma Idempotency-Key. Uma criação responde 201 com Location.

Diferenças entre clientes: O curl muda para POST com -d ou --json; o PowerShell precisa de -Method Post e -ContentType; o urllib envia POST quando há data.

Exemplo na Practice API, status 201:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### PUT

Intenção: Substituir todo o estado de um recurso pela representação enviada.

Sintaxe: `PUT /products/1 HTTP/1.1`

Efeito: Idempotente mas não seguro: enviar o mesmo documento duas vezes deixa o mesmo resultado. Campos ausentes são erro na Practice API, respondidos com 422.

Diferenças entre clientes: O curl precisa de -X PUT com -d; o PowerShell usa -Method Put; o urllib usa Request com method PUT; formulários HTML não enviam PUT.

Exemplo na Practice API, status 422:

```bash
curl -i -X PUT -H 'Content-Type: application/json' -d '{"quantity":1}' http://127.0.0.1:8080/products/1
```

### PATCH

Intenção: Alterar parte de um recurso com um documento de patch.

Sintaxe: `PATCH /products/1 HTTP/1.1`

Efeito: Não é seguro nem idempotente em geral; um JSON merge patch (application/merge-patch+json) substitui só os campos que contém.

Diferenças entre clientes: O curl precisa de -X PATCH; o PowerShell usa -Method Patch; o urllib usa Request com method PATCH; defina o media type do patch explicitamente em todo cliente.

Exemplo na Practice API, status 422:

```bash
curl -i -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"priceCents":-5}' http://127.0.0.1:8080/products/1
```

### DELETE

Intenção: Remover a associação entre a URL e o recurso.

Sintaxe: `DELETE /products/6 HTTP/1.1`

Efeito: Idempotente: o estado depois de um ou vários deletes é o mesmo, embora chamadas seguintes possam responder 404. O sucesso costuma ser 204 sem corpo.

Diferenças entre clientes: O curl precisa de -X DELETE; o PowerShell usa -Method Delete; o urllib usa Request com method DELETE; navegadores só o enviam por scripts.

Exemplo na Practice API, status 405:

```bash
curl -i -X DELETE http://127.0.0.1:8080/products
```

### OPTIONS

Intenção: Perguntar quais métodos e opções um recurso suporta.

Sintaxe: `OPTIONS /products HTTP/1.1`

Efeito: Seguro e idempotente; o cabeçalho Allow lista os métodos. Navegadores também usam OPTIONS nas requisições de preflight do CORS.

Diferenças entre clientes: O curl precisa de -X OPTIONS; o PowerShell usa -Method Options; o urllib usa Request com method OPTIONS; navegadores enviam preflights automaticamente.

Exemplo na Practice API, status 204:

```bash
curl -i -X OPTIONS http://127.0.0.1:8080/products
```

### TRACE

Intenção: Pedir ao servidor que devolva a requisição recebida, para diagnóstico.

Sintaxe: `TRACE /products HTTP/1.1`

Efeito: Seguro e idempotente, mas normalmente desativado porque cabeçalhos ecoados podem vazar credenciais. A Practice API não o implementa.

Diferenças entre clientes: O curl pode enviá-lo com -X TRACE; o PowerShell com -Method Trace; navegadores se recusam a enviar TRACE por scripts.

### CONNECT

Intenção: Pedir a um proxy que abra um túnel para outro host, normalmente para HTTPS.

Sintaxe: `CONNECT api.example.com:443 HTTP/1.1`

Efeito: Usado entre um cliente e um proxy, não contra uma API; depois de uma resposta 2xx a conexão carrega bytes crus. A Practice API não o implementa.

Diferenças entre clientes: O curl envia CONNECT sozinho quando há um proxy HTTPS configurado (-x ou HTTPS_PROXY); o PowerShell e o urllib fazem o mesmo pelas configurações de proxy.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Próxima: Status codes](../status-codes/README.pt-BR.md)
