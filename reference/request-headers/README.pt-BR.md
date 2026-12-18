# Cabeçalhos de requisição

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar as entradas da categoria Cabeçalhos de requisição por intenção, sintaxe, efeito e diferenças entre clientes

## Como ler esta página

Cada entrada traz a intenção, a sintaxe, o efeito e as diferenças entre clientes (curl, PowerShell, urllib do Python e navegadores). Os exemplos rodam na Inventory Practice API local em 127.0.0.1, com seus dados fictícios; inicie um servidor novo antes de testá-los e digite curl.exe no Windows.

## Entradas

### Host

Intenção: Indicar o host e a porta a que a requisição se destina.

Sintaxe: `Host: 127.0.0.1:8080`

Efeito: Obrigatório no HTTP/1.1; um endereço de servidor pode atender vários sites, e o Host escolhe o site. Um Host errado pode chegar à aplicação errada.

Diferenças entre clientes: Todo cliente o define a partir da URL; o curl -v o mostra, e o curl -H 'Host: nome' o substitui para testes.

Exemplo na Practice API, status 200:

```bash
curl -v http://127.0.0.1:8080/products/3
```

### Accept

Intenção: Dizer ao servidor quais media types o cliente consegue tratar.

Sintaxe: `Accept: application/json`

Efeito: Guia a negociação de conteúdo; valores q ordenam alternativas e q=0 exclui uma. A Practice API responde 406 quando JSON é excluído.

Diferenças entre clientes: O curl envia por padrão um Accept que permite qualquer tipo; o urllib não envia Accept, a menos que você o acrescente; navegadores enviam uma lista longa que favorece HTML.

Exemplo na Practice API, status 200:

```bash
curl -i -H 'Accept: application/json' http://127.0.0.1:8080/products/5
```

### Accept-Encoding

Intenção: Listar as codificações de conteúdo, como gzip, que o cliente consegue descomprimir.

Sintaxe: `Accept-Encoding: gzip, br;q=0.8`

Efeito: O servidor pode comprimir o corpo e informar isso no Content-Encoding, acrescentando Vary: Accept-Encoding para os caches. q=0 recusa uma codificação.

Diferenças entre clientes: O curl só o envia com --compressed, que também descomprime; navegadores e PowerShell 7 descomprimem automaticamente; o urllib nunca descomprime por você.

Exemplo na Practice API, status 200:

```bash
curl -i -H 'Accept-Encoding: gzip;q=0' http://127.0.0.1:8080/lab/report
```

### Content-Type

Intenção: Declarar o media type do corpo enviado.

Sintaxe: `Content-Type: application/json`

Efeito: O servidor interpreta o corpo de acordo com ele; um tipo que ele não aceita dá 415. Acrescente charset só quando o tipo permitir.

Diferenças entre clientes: O curl -d envia application/x-www-form-urlencoded, a menos que você o defina, enquanto --json define JSON; o PowerShell usa -ContentType; o urllib envia codificação de formulário por padrão.

Exemplo na Practice API, status 415:

```bash
curl -i -H 'Content-Type: text/plain' -d 'hello' http://127.0.0.1:8080/products
```

### Content-Length

Intenção: Informar o tamanho do corpo da requisição em bytes.

Sintaxe: `Content-Length: 89`

Efeito: Permite ao servidor saber onde o corpo termina. A Practice API responde 411 quando um corpo vem sem ele e 413 quando é grande demais.

Diferenças entre clientes: Os quatro clientes o calculam a partir do corpo; nunca o defina à mão, porque um valor errado corrompe a troca.

### Authorization

Intenção: Enviar as credenciais que autenticam o cliente.

Sintaxe: `Authorization: Bearer practice-token-reader`

Efeito: O esquema vem primeiro (Basic, Bearer), depois a credencial. Em HTTP puro qualquer um no caminho pode lê-la; use HTTPS fora do loopback.

Diferenças entre clientes: O curl -u monta Basic, -H define qualquer esquema; o PowerShell 7 tem -Authentication e -Token; o urllib precisa do cabeçalho ou de um handler de autenticação. O curl o descarta quando um redirecionamento sai do host.

Exemplo na Practice API, status 200:

```bash
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/whoami
```

### If-None-Match

Intenção: Pedir o corpo só se o ETag atual for diferente do que o cliente tem.

Sintaxe: `If-None-Match: "catalog-v1"`

Efeito: Uma correspondência responde 304 sem corpo, e o cliente reutiliza sua cópia. Usa-se comparação fraca, então tags W/ também correspondem.

Diferenças entre clientes: Navegadores o acrescentam a partir do cache; com curl, PowerShell e urllib você guarda o ETag e o envia.

Exemplo na Practice API, status 304:

```bash
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

### If-Match

Intenção: Aplicar uma mudança só se o recurso ainda tiver o ETag que o cliente leu.

Sintaxe: `If-Match: "settings-v1"`

Efeito: Evita atualizações perdidas: uma diferença responde 412 sem mudar nada. Um servidor pode exigi-lo e responder 428 quando falta.

Diferenças entre clientes: Nenhum cliente o acrescenta por você; leia o ETag do GET e envie-o com o PUT ou PATCH.

Exemplo na Practice API, status 200:

```bash
curl -i -X PUT -H 'Content-Type: application/json' -H 'If-Match: "settings-v1"' -d '{"lowStockThreshold":8}' http://127.0.0.1:8080/lab/settings
```

### Idempotency-Key

Intenção: Tornar seguro repetir uma requisição não idempotente, como POST.

Sintaxe: `Idempotency-Key: order-2026-0001`

Efeito: O servidor guarda a primeira resposta da chave e a repete nos retries; a mesma chave com outro corpo é rejeitada. A Practice API marca as repetições com Idempotent-Replayed.

Diferenças entre clientes: Um cabeçalho comum em todo cliente; gere uma chave por operação e reutilize-a só ao repetir essa operação.

Exemplo na Practice API, status 201:

```bash
curl -i -H 'Idempotency-Key: order-2026-0001' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### User-Agent

Intenção: Identificar o software cliente.

Sintaxe: `User-Agent: inventory-lesson/1.0`

Efeito: Útil em logs e suporte; nunca o use para decisões de segurança, porque qualquer cliente pode enviar qualquer valor.

Diferenças entre clientes: O curl envia curl/versão, o PowerShell envia um texto compatível com Mozilla que menciona PowerShell, o urllib envia Python-urllib/versão; cada um permite substituí-lo.

Exemplo na Practice API, status 200:

```bash
curl -i -H 'User-Agent: inventory-lesson/1.0' http://127.0.0.1:8080/health
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Status codes](../status-codes/README.pt-BR.md) · [Próxima: Cabeçalhos de resposta](../response-headers/README.pt-BR.md)
