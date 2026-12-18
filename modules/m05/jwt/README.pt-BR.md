# JSON Web Tokens: estrutura e armadilhas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Decodificar um JWT com segurança e listar as verificações que o servidor precisa fazer

## Pré-requisitos

[Bearer tokens](../bearer-tokens/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais e o limite de requisições ainda não usado. Toda credencial deste módulo é um exemplo de prática publicado, que só funciona neste servidor local; nunca a reutilize em outro lugar.

## Conceitos

Um JSON Web Token (JWT, RFC 7519) é um bearer token que carrega os próprios dados. Ele tem três partes em base64url separadas por pontos: um cabeçalho que indica o algoritmo de assinatura, um payload de claims e uma assinatura sobre as duas primeiras partes.

```text
header.payload.signature
header     {"alg":"HS256","typ":"JWT"}  base64url
payload    the claims: iss, aud, sub, scope, exp  base64url
signature  HMAC-SHA256(header + "." + payload, key)  base64url
```

O payload é apenas codificado, não criptografado: qualquer pessoa consegue lê-lo, então ele não deve conter segredos. A assinatura permite ao servidor detectar qualquer alteração. O servidor precisa verificar a assinatura com um algoritmo que ele mesmo escolheu e, depois, as claims em que confia: iss (quem emitiu), aud (para quem é) e exp (quando expira, em segundos desde 1970).

## Exemplos

Envie um JWT de prática válido, um expirado, um cujo cabeçalho diz alg none e não tem assinatura, e um cujo payload foi editado de scope read para scope admin mantendo a assinatura antiga. Os tokens são longos; copie cada linha inteira. No Windows, digite curl.exe e use aspas duplas em vez de aspas simples em cada cabeçalho.

```bash
curl -i -H 'Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhdWQiOiJpbnZlbnRvcnkiLCJleHAiOjQxMDI0NDQ4MDAsImlzcyI6InByYWN0aWNlLWFwaSIsInNjb3BlIjoicmVhZCIsInN1YiI6ImxlYXJuZXIifQ.qTgCauDlLfIG50-jb-UKhdrl5VZejALcF_XTWpS9vBY' http://127.0.0.1:8080/lab/jwt
curl -i -H 'Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhdWQiOiJpbnZlbnRvcnkiLCJleHAiOjk0NjY4NDgwMCwiaXNzIjoicHJhY3RpY2UtYXBpIiwic2NvcGUiOiJyZWFkIiwic3ViIjoibGVhcm5lciJ9.-Yteg6YAYw-N7VdqzIwNcv_twnpIeIvLKRXAcd2801M' http://127.0.0.1:8080/lab/jwt
curl -i -H 'Authorization: Bearer eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJhdWQiOiJpbnZlbnRvcnkiLCJleHAiOjQxMDI0NDQ4MDAsImlzcyI6InByYWN0aWNlLWFwaSIsInNjb3BlIjoicmVhZCIsInN1YiI6ImxlYXJuZXIifQ.' http://127.0.0.1:8080/lab/jwt
curl -i -H 'Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhdWQiOiJpbnZlbnRvcnkiLCJleHAiOjQxMDI0NDQ4MDAsImlzcyI6InByYWN0aWNlLWFwaSIsInNjb3BlIjoiYWRtaW4iLCJzdWIiOiJsZWFybmVyIn0.qTgCauDlLfIG50-jb-UKhdrl5VZejALcF_XTWpS9vBY' http://127.0.0.1:8080/lab/jwt
```

## Resultados esperados

O token válido devolve suas claims: `{"claims":{"aud":"inventory","exp":4102444800,"iss":"practice-api","scope":"read","sub":"learner"}}`. O token expirado, que diz exp 946684800 (o ano 2000), é recusado:

```text
HTTP/1.1 401 Unauthorized
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 88
Cache-Control: no-store
WWW-Authenticate: Bearer realm="practice-api", error="invalid_token"

{"detail":"Token has expired.","status":401,"title":"Unauthorized","type":"about:blank"}
```

O token alg none é recusado com `{"detail":"Token algorithm must be HS256.","status":401,"title":"Unauthorized","type":"about:blank"}`, e o token editado com `{"detail":"Token signature is not valid.","status":401,"title":"Unauthorized","type":"about:blank"}`: mudar uma única claim quebra a assinatura.

## Erros comuns

Confiar no valor alg do token, o que deixa um atacante escolher none. Ler claims sem verificar a assinatura. Esquecer de verificar exp, aud ou iss. Colocar dados pessoais ou segredos no payload porque ele parece embaralhado.

## Segurança

A chave de assinatura deste servidor de prática está publicada no código-fonte de propósito, então estes JWTs não provam nada fora da sua máquina. Nunca cole um token real em um decodificador online: ele é uma credencial válida até expirar.

## Atividade guiada

Separe o token válido nos pontos e decodifique as duas primeiras partes com uma ferramenta de base64url. Anote cada claim e o que o servidor verifica nela. Depois explique em duas frases por que o token editado falha, embora seu payload seja um JSON válido.

## Resumo

Um JWT é cabecalho.payload.assinatura em base64url. Qualquer pessoa lê as claims; só a assinatura, verificada com um algoritmo escolhido pelo servidor, mais iss, aud e exp, o tornam confiável.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Bearer tokens](../bearer-tokens/README.pt-BR.md) · [Próxima: Conceitos de OAuth 2.0 e OpenID Connect](../oauth-oidc-overview/README.pt-BR.md)
