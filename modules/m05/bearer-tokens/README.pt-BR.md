# Bearer tokens

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Enviar um bearer token e tratar tokens ausentes, inválidos e expirados

## Pré-requisitos

[Autenticação Basic e API keys](../basic-and-api-keys/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais e o limite de requisições ainda não usado. Toda credencial deste módulo é um exemplo de prática publicado, que só funciona neste servidor local; nunca a reutilize em outro lugar.

## Conceitos

Um bearer token é enviado como Authorization: Bearer seguido do token (RFC 6750). Quem tem, ou porta, o token pode usá-lo: o servidor não pede mais nada. Por isso bearer tokens costumam durar pouco e ser emitidos por um login ou por um servidor de autorização, em vez de digitados por pessoas.

Quando falta o bearer token, o servidor responde 401 com um desafio Bearer. Quando ele existe mas não é válido, expirou ou foi revogado, o desafio acrescenta error="invalid_token"; quando é válido mas não tem uma permissão, o servidor responde 403 com error="insufficient_scope". Os clientes podem ler esses valores para decidir se fazem login de novo ou se param.

## Exemplos

Envie um token conhecido, um token desconhecido, nenhum token e, por fim, leia um produto, que não precisa de credenciais. No Windows, digite curl.exe e use aspas duplas em vez de aspas simples em cada cabeçalho.

```bash
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/whoami
curl -i -H 'Authorization: Bearer practice-token-unknown' http://127.0.0.1:8080/lab/whoami
curl -i http://127.0.0.1:8080/lab/whoami
curl -i http://127.0.0.1:8080/products/1
```

## Resultados esperados

O token conhecido devolve `{"scheme":"Bearer","scopes":["read"],"subject":"reader"}`. O token desconhecido é recusado com um desafio invalid_token:

```text
HTTP/1.1 401 Unauthorized
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 94
Cache-Control: no-store
WWW-Authenticate: Bearer realm="practice-api", error="invalid_token"

{"detail":"This token is not valid.","status":401,"title":"Unauthorized","type":"about:blank"}
```

Sem token, o desafio lista Basic e Bearer e não traz erro. A leitura do produto funciona sem credenciais: nesta API de prática, só os recursos de laboratório são protegidos.

## Erros comuns

Enviar o token na URL, onde proxies e logs o guardam. Guardar tokens em lugares que outros scripts ou páginas conseguem ler. Repetir um 401 invalid_token com o mesmo token, em vez de obter um novo. Usar tokens que nunca expiram.

## Segurança

Trate todo bearer token real como uma senha de vida curta: envie-o só por HTTPS, nunca o imprima em logs e revogue-o quando puder ter vazado. Os tokens daqui são strings fixas de prática que só funcionam no seu servidor local.

## Atividade guiada

Escreva a sequência de requisições que um cliente deve fazer quando uma chamada devolve 401 com error="invalid_token": o que fazer com o token antigo, como obter um novo e quando desistir. Depois explique por que um bearer token na URL é mais arriscado do que em um cabeçalho.

## Resumo

Um bearer token no cabeçalho Authorization dá acesso a quem o tiver. 401 com error="invalid_token" significa obter um token novo; 403 com error="insufficient_scope" significa que este token não tem permissão.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Autenticação Basic e API keys](../basic-and-api-keys/README.pt-BR.md) · [Próxima: JSON Web Tokens: estrutura e armadilhas](../jwt/README.pt-BR.md)
