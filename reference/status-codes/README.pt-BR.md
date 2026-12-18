# Status codes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar as entradas da categoria Status codes por intenção, sintaxe, efeito e diferenças entre clientes

## Como ler esta página

Cada entrada traz a intenção, a sintaxe, o efeito e as diferenças entre clientes (curl, PowerShell, urllib do Python e navegadores). Os exemplos rodam na Inventory Practice API local em 127.0.0.1, com seus dados fictícios; inicie um servidor novo antes de testá-los e digite curl.exe no Windows.

## Entradas

### 200 OK

Intenção: A requisição deu certo e o corpo traz o resultado.

Sintaxe: `HTTP/1.1 200 OK`

Efeito: No GET o corpo é a representação; em outros métodos ele descreve o resultado. Cacheável por padrão em GET e HEAD.

Diferenças entre clientes: Todos os clientes o tratam como sucesso; o Invoke-RestMethod devolve o corpo já interpretado, o urllib devolve um objeto de resposta.

Exemplo na Practice API, status 200:

```bash
curl -i http://127.0.0.1:8080/lab/status/200
```

### 201 Created

Intenção: Um novo recurso foi criado.

Sintaxe: `HTTP/1.1 201 Created`

Efeito: O cabeçalho Location aponta para o novo recurso e o corpo normalmente o contém. Repetir a requisição pode criar outro.

Diferenças entre clientes: Clientes não seguem o Location automaticamente depois de um 201; leia-o você mesmo. O Invoke-RestMethod esconde os cabeçalhos, a menos que você use -ResponseHeadersVariable.

Exemplo na Practice API, status 201:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### 204 No Content

Intenção: A requisição deu certo e propositalmente não há corpo.

Sintaxe: `HTTP/1.1 204 No Content`

Efeito: Comum depois de DELETE, OPTIONS ou de uma atualização que não devolve nada. Clientes não devem esperar um corpo.

Diferenças entre clientes: O curl não imprime nada depois dos cabeçalhos; o Invoke-RestMethod devolve um resultado vazio; o read do urllib devolve bytes vazios.

Exemplo na Practice API, status 204:

```bash
curl -i -X OPTIONS http://127.0.0.1:8080/products
```

### 301 Moved Permanently

Intenção: O recurso tem uma nova URL permanente, informada no Location.

Sintaxe: `HTTP/1.1 301 Moved Permanently`

Efeito: Clientes e caches devem usar a nova URL daqui em diante. Alguns clientes trocam POST por GET ao segui-lo; o 308 proíbe isso.

Diferenças entre clientes: O curl só segue redirecionamentos com -L; o PowerShell os segue por padrão; o urllib os segue por padrão só em GET e HEAD, transforma um POST em GET de 301 a 303 e lança HTTPError nas demais escritas; navegadores os seguem e atualizam a barra de endereço.

Exemplo na Practice API, status 301:

```bash
curl -i http://127.0.0.1:8080/lab/status/301
```

### 304 Not Modified

Intenção: A cópia em cache que o cliente tem continua válida.

Sintaxe: `HTTP/1.1 304 Not Modified`

Efeito: Resposta a um GET condicional com If-None-Match ou If-Modified-Since. Não há corpo; o cliente reutiliza a representação guardada.

Diferenças entre clientes: Navegadores enviam os validadores e tratam o 304 sozinhos; com curl, PowerShell e urllib você envia o cabeçalho e guarda a cópia. O urllib lança HTTPError para 304.

Exemplo na Practice API, status 304:

```bash
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

### 400 Bad Request

Intenção: A requisição está malformada: sintaxe, parâmetros ou cabeçalhos que o servidor não aceita.

Sintaxe: `HTTP/1.1 400 Bad Request`

Efeito: Corrija a requisição antes de tentar de novo; reenviá-la igual dá a mesma resposta. O detail do problema diz o que está errado.

Diferenças entre clientes: O curl termina com 0, a menos que se use --fail; o Invoke-RestMethod lança um erro que você precisa capturar; o urllib lança HTTPError com o corpo legível.

Exemplo na Practice API, status 400:

```bash
curl -i 'http://127.0.0.1:8080/products?category=tools&category=cables'
```

### 401 Unauthorized

Intenção: A autenticação está ausente ou é inválida.

Sintaxe: `HTTP/1.1 401 Unauthorized`

Efeito: O cabeçalho WWW-Authenticate diz quais esquemas são aceitos. Envie credenciais ou troque-as; repetir a mesma requisição não adianta.

Diferenças entre clientes: Navegadores mostram uma janela de login para desafios Basic; curl, PowerShell e urllib só devolvem o erro, a menos que haja credenciais configuradas.

Exemplo na Practice API, status 401:

```bash
curl -i http://127.0.0.1:8080/lab/whoami
```

### 403 Forbidden

Intenção: O cliente é conhecido, mas não tem permissão para isso.

Sintaxe: `HTTP/1.1 403 Forbidden`

Efeito: Uma decisão de autorização: são necessárias outras credenciais ou mais scopes. Tentar de novo com a mesma credencial não dá certo.

Diferenças entre clientes: Todos os clientes o apresentam como erro; nenhum tenta de novo ou pede login automaticamente.

Exemplo na Practice API, status 403:

```bash
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/admin
```

### 404 Not Found

Intenção: Não existe recurso nesta URL, ou o servidor não quer dizer que existe.

Sintaxe: `HTTP/1.1 404 Not Found`

Efeito: Confira o caminho e o id. Um servidor pode responder 404 em vez de 403 para esconder que um recurso existe.

Diferenças entre clientes: Mesmo tratamento dos outros erros do cliente em cada cliente; navegadores mostram a página de erro que o servidor envia.

Exemplo na Practice API, status 404:

```bash
curl -i http://127.0.0.1:8080/products/99
```

### 422 Unprocessable Content

Intenção: A requisição está bem formada, mas seu conteúdo viola as regras.

Sintaxe: `HTTP/1.1 422 Unprocessable Content`

Efeito: A validação falhou: falta um campo obrigatório ou um valor está fora da faixa. Corrija os dados, não a sintaxe.

Diferenças entre clientes: Tratado como os outros erros do cliente; leia o detail do problema para mostrar ao usuário o que mudar.

Exemplo na Practice API, status 422:

```bash
curl -i -X PUT -H 'Content-Type: application/json' -d '{"quantity":1}' http://127.0.0.1:8080/products/1
```

### 429 Too Many Requests

Intenção: O cliente enviou requisições demais em uma janela de tempo.

Sintaxe: `HTTP/1.1 429 Too Many Requests`

Efeito: Espere antes de tentar de novo; o Retry-After, quando existe, diz quanto tempo. Tentar de novo na hora piora.

Diferenças entre clientes: Nenhum cliente espera por você: o curl tem --retry, o PowerShell 7 tem -MaximumRetryCount e -RetryIntervalSec, o urllib não tem nada embutido.

Exemplo na Practice API, status 429:

```bash
curl -i http://127.0.0.1:8080/lab/status/429
```

### 503 Service Unavailable

Intenção: O servidor não consegue atender a requisição agora.

Sintaxe: `HTTP/1.1 503 Service Unavailable`

Efeito: Uma condição temporária, como sobrecarga ou manutenção. Tente de novo mais tarde com backoff, respeitando o Retry-After.

Diferenças entre clientes: O curl --retry trata 503 como erro transitório e tenta de novo; o PowerShell 7 tenta de novo com -MaximumRetryCount; com urllib você escreve o laço.

Exemplo na Practice API, status 503:

```bash
curl -i http://127.0.0.1:8080/lab/status/503
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Métodos](../methods/README.pt-BR.md) · [Próxima: Cabeçalhos de requisição](../request-headers/README.pt-BR.md)
