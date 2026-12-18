# Cabeçalhos CORS

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar as entradas da categoria Cabeçalhos CORS por intenção, sintaxe, efeito e diferenças entre clientes

## Como ler esta página

Cada entrada traz a intenção, a sintaxe, o efeito e as diferenças entre clientes (curl, PowerShell, urllib do Python e navegadores). Os exemplos rodam na Inventory Practice API local em 127.0.0.1, com seus dados fictícios; inicie um servidor novo antes de testá-los e digite curl.exe no Windows.

## Entradas

### Origin

Intenção: Dizer ao servidor de qual origem de página vem uma requisição do navegador.

Sintaxe: `Origin: http://localhost:3000`

Efeito: Uma origem é esquema, host e porta. Navegadores o definem em requisições entre origens e scripts não podem mudá-lo; outros clientes podem enviar qualquer valor.

Diferenças entre clientes: Só navegadores aplicam CORS. curl, PowerShell e urllib o ignoram, e por isso CORS não é controle de acesso para APIs.

Exemplo na Practice API, status 200:

```bash
curl -i -H 'Origin: http://localhost:3000' http://127.0.0.1:8080/lab/cors
```

### Access-Control-Allow-Origin

Intenção: Permitir que páginas de uma origem leiam a resposta.

Sintaxe: `Access-Control-Allow-Origin: http://localhost:3000`

Efeito: Sem ele o navegador ainda envia a requisição, mas esconde a resposta da página. Ecoar origens exige Vary: Origin; o valor curinga não pode ser usado com credenciais.

Diferenças entre clientes: Visível no curl -i; o console do navegador mostra um erro de CORS quando ele falta.

Exemplo na Practice API, status 200:

```bash
curl -i -H 'Origin: http://localhost:4000' http://127.0.0.1:8080/lab/cors
```

### Preflight

Intenção: Pedir permissão antes de uma requisição que não seja um GET, HEAD ou POST de formulário simples.

Sintaxe: `OPTIONS /lab/cors with Origin and Access-Control-Request-Method`

Efeito: O navegador envia OPTIONS antes e só envia a requisição real se a resposta permitir seu método e cabeçalhos.

Diferenças entre clientes: Navegadores o enviam por conta própria; com curl você o monta à mão para ver o que o navegador receberia.

Exemplo na Practice API, status 204:

```bash
curl -i -X OPTIONS -H 'Origin: http://localhost:3000' -H 'Access-Control-Request-Method: GET' -H 'Access-Control-Request-Headers: authorization' http://127.0.0.1:8080/lab/cors
```

### Access-Control-Allow-Methods

Intenção: Listar os métodos que uma página de outra origem pode usar.

Sintaxe: `Access-Control-Allow-Methods: GET`

Efeito: Responde ao Access-Control-Request-Method em um preflight. A Practice API omite os cabeçalhos CORS quando o método não é permitido, e o navegador bloqueia.

Diferenças entre clientes: Só navegadores agem sobre ele.

Exemplo na Practice API, status 204:

```bash
curl -i -X OPTIONS -H 'Origin: http://localhost:3000' -H 'Access-Control-Request-Method: DELETE' http://127.0.0.1:8080/lab/cors
```

### Access-Control-Allow-Headers

Intenção: Listar os cabeçalhos de requisição que uma página de outra origem pode enviar.

Sintaxe: `Access-Control-Allow-Headers: Authorization`

Efeito: Responde ao Access-Control-Request-Headers. Cabeçalhos como Authorization ou um Content-Type JSON sempre precisam dele.

Diferenças entre clientes: Só navegadores agem sobre ele.

Exemplo na Practice API, status 204:

```bash
curl -i -X OPTIONS -H 'Origin: http://localhost:3000' -H 'Access-Control-Request-Method: GET' -H 'Access-Control-Request-Headers: authorization' http://127.0.0.1:8080/lab/cors
```

### Access-Control-Max-Age

Intenção: Permitir que o navegador reutilize a resposta de um preflight por alguns segundos.

Sintaxe: `Access-Control-Max-Age: 600`

Efeito: Corta uma ida e volta extra por requisição. Navegadores limitam o valor; os baseados em Chromium, a duas horas.

Diferenças entre clientes: Só navegadores agem sobre ele.

Exemplo na Practice API, status 204:

```bash
curl -i -X OPTIONS -H 'Origin: http://localhost:3000' -H 'Access-Control-Request-Method: GET' -H 'Access-Control-Request-Headers: authorization' http://127.0.0.1:8080/lab/cors
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Diretivas de cache](../caching/README.pt-BR.md) · [Próxima: Opções do curl](../curl-options/README.pt-BR.md)
