# Esquemas de autenticação

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar as entradas da categoria Esquemas de autenticação por intenção, sintaxe, efeito e diferenças entre clientes

## Como ler esta página

Cada entrada traz a intenção, a sintaxe, o efeito e as diferenças entre clientes (curl, PowerShell, urllib do Python e navegadores). Os exemplos rodam na Inventory Practice API local em 127.0.0.1, com seus dados fictícios; inicie um servidor novo antes de testá-los e digite curl.exe no Windows.

## Entradas

### Basic

Intenção: Enviar usuário e senha em toda requisição.

Sintaxe: `Authorization: Basic bGVhcm5lcjpwcmFjdGljZS1vbmx5`

Efeito: O valor é base64 de usuario:senha, o que é codificação, não criptografia. Use só sobre HTTPS, ou no loopback para praticar.

Diferenças entre clientes: O curl -u monta o cabeçalho; o PowerShell 7 precisa de -Authentication Basic com -Credential, além de -AllowUnencryptedAuthentication em HTTP puro; o urllib tem HTTPBasicAuthHandler, que espera primeiro um desafio 401.

Exemplo na Practice API, status 200:

```bash
curl -i -u learner:practice-only http://127.0.0.1:8080/lab/whoami
```

### Bearer

Intenção: Enviar um token que prova que o cliente recebeu acesso.

Sintaxe: `Authorization: Bearer practice-token-reader`

Efeito: Quem tem o token pode usá-lo, então mantenha-o fora de URLs, logs e código-fonte. Tokens devem expirar e levar só os scopes necessários.

Diferenças entre clientes: O curl usa -H ou --oauth2-bearer; o PowerShell 7 tem -Authentication Bearer com -Token em SecureString, além de -AllowUnencryptedAuthentication em HTTP puro; o urllib precisa do cabeçalho.

Exemplo na Practice API, status 200:

```bash
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/whoami
```

### API key

Intenção: Identificar a aplicação chamadora com uma chave estática.

Sintaxe: `X-API-Key: practice-key-0001`

Efeito: Simples de usar, mas de vida longa; troque as chaves periodicamente e envie-as em cabeçalho, nunca na query string. O nome do cabeçalho é escolhido por cada API.

Diferenças entre clientes: Um cabeçalho comum em todo cliente; navegadores não conseguem escondê-lo, então ele não pertence a código front-end.

Exemplo na Practice API, status 200:

```bash
curl -i -H 'X-API-Key: practice-key-0001' http://127.0.0.1:8080/lab/whoami
```

### JWT

Intenção: Levar claims assinadas, como subject, audience e expiração, dentro de um token Bearer.

Sintaxe: `Authorization: Bearer header.payload.signature`

Efeito: O payload é só base64url, então qualquer um pode lê-lo. O servidor precisa conferir a assinatura, o algoritmo, exp, iss e aud antes de confiar nele.

Diferenças entre clientes: Clientes o enviam como qualquer token Bearer e não devem decidir acesso a partir das claims; isso é tarefa do servidor.

Exemplo na Practice API, status 200:

```bash
curl -i -H 'Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhdWQiOiJpbnZlbnRvcnkiLCJleHAiOjQxMDI0NDQ4MDAsImlzcyI6InByYWN0aWNlLWFwaSIsInNjb3BlIjoicmVhZCIsInN1YiI6ImxlYXJuZXIifQ.qTgCauDlLfIG50-jb-UKhdrl5VZejALcF_XTWpS9vBY' http://127.0.0.1:8080/lab/jwt
```

### 401 Unauthorized

Intenção: Informar que a requisição não tem credenciais válidas.

Sintaxe: `HTTP/1.1 401 Unauthorized`

Efeito: Significa não autenticado, apesar do nome. Vem com WWW-Authenticate; envie credenciais e tente de novo.

Diferenças entre clientes: Navegadores mostram um pedido de login para um desafio Basic; outros clientes só informam o status.

Exemplo na Practice API, status 401:

```bash
curl -i http://127.0.0.1:8080/lab/whoami
```

### 403 and scopes

Intenção: Informar que o cliente é conhecido, mas não tem permissão para isso.

Sintaxe: `WWW-Authenticate: Bearer error="insufficient_scope", scope="admin"`

Efeito: A autorização falhou, não a autenticação: repetir com as mesmas credenciais não adianta. O token precisa de um scope maior, ou a conta precisa de outro papel.

Diferenças entre clientes: Todo cliente o trata como erro; o Invoke-RestMethod lança exceção.

Exemplo na Practice API, status 403:

```bash
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/admin
```

### One scheme per request

Intenção: Enviar exatamente um tipo de credencial.

Sintaxe: `Authorization: Basic ... or X-API-Key: ..., never both`

Efeito: Duas credenciais tornam a identidade ambígua. A Practice API responde 400 em vez de adivinhar qual vale.

Diferenças entre clientes: Cuidado com clientes ou proxies que acrescentam um cabeçalho próprio, como um -u salvo em um arquivo de configuração do curl.

Exemplo na Practice API, status 400:

```bash
curl -i -u learner:practice-only -H 'X-API-Key: practice-key-0001' http://127.0.0.1:8080/lab/whoami
```

### Credentials in URLs

Intenção: Reconhecer credenciais colocadas em uma URL e movê-las para um cabeçalho.

Sintaxe: `http://user:password@host/ or ?token=...`

Efeito: URLs acabam em logs, histórico do navegador e cabeçalhos Referer, então um segredo ali vaza. Use o cabeçalho Authorization.

Diferenças entre clientes: O curl transforma usuario:senha em uma URL em Basic; navegadores bloqueiam credenciais em muitas URLs; o urllib não as suporta e as trata como parte do nome do host.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Media types](../media-types/README.pt-BR.md) · [Próxima: Diretivas de cache](../caching/README.pt-BR.md)
