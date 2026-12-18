# Conceitos de OAuth 2.0 e OpenID Connect

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar os principais fluxos do OAuth 2.0, os escopos e o papel do OpenID Connect

## Pré-requisitos

[JSON Web Tokens: estrutura e armadilhas](../jwt/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais e o limite de requisições ainda não usado. Toda credencial deste módulo é um exemplo de prática publicado, que só funciona neste servidor local; nunca a reutilize em outro lugar.

## Conceitos

O OAuth 2.0 permite que um app cliente tenha acesso limitado a uma API em nome de uma pessoa, sem nunca ver a senha dela. A pessoa entra em um servidor de autorização, aceita os escopos pedidos, e o cliente recebe um access token que a API, o servidor de recursos, aceita.

```text
Role                  In a typical web login
resource owner        the person who owns the data
client                the app that wants access
authorization server  issues tokens after the person agrees
resource server       the API that accepts the access token
```

Apps web e mobile usam o fluxo authorization code com PKCE: o navegador traz de volta um código de uso único, e o cliente o troca por tokens junto com uma prova criada no início. Tarefas entre servidores, sem pessoa envolvida, usam o fluxo client credentials. O OpenID Connect acrescenta um ID token, um JWT que diz ao cliente quem entrou; o access token é para a API, o ID token é para o cliente.

Escopos limitam o que um token pode fazer. A API verifica o escopo de cada requisição: um token de leitura não consegue excluir.

## Exemplos

Esta API de prática não tem servidor de autorização, então traz tokens fixos no lugar. Compare um token sem o escopo admin, um com ele e as claims dentro de um JWT de prática. No Windows, digite curl.exe e use aspas duplas em vez de aspas simples em cada cabeçalho.

```bash
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/admin
curl -i -H 'Authorization: Bearer practice-token-admin' http://127.0.0.1:8080/lab/admin
curl -i -H 'Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhdWQiOiJpbnZlbnRvcnkiLCJleHAiOjQxMDI0NDQ4MDAsImlzcyI6InByYWN0aWNlLWFwaSIsInNjb3BlIjoicmVhZCIsInN1YiI6ImxlYXJuZXIifQ.qTgCauDlLfIG50-jb-UKhdrl5VZejALcF_XTWpS9vBY' http://127.0.0.1:8080/lab/jwt
```

## Resultados esperados

O token de leitura recebe 403, e o desafio indica o escopo que falta:

```text
HTTP/1.1 403 Forbidden
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 113
Cache-Control: no-store
WWW-Authenticate: Bearer realm="practice-api", error="insufficient_scope", scope="admin"

{"detail":"This credential does not have the admin scope.","status":403,"title":"Forbidden","type":"about:blank"}
```

O token de administrador devolve `{"scheme":"Bearer","scopes":["read","admin"],"subject":"admin"}`, e o JWT mostra as claims que um servidor de autorização colocaria em um access token: `{"claims":{"aud":"inventory","exp":4102444800,"iss":"practice-api","scope":"read","sub":"learner"}}`.

## Erros comuns

Usar um ID token para chamar uma API. Pedir todos os escopos por precaução. Usar o fluxo implicit ou o password grant em apps novos. Construir o próprio servidor de autorização em vez de usar um já revisado.

## Segurança

Fluxos OAuth reais envolvem redirecionamentos, segredos de cliente e telas de consentimento em provedores reais; este guia não chama nenhum deles. Pratique os fluxos só com contas e aplicações de teste que um provedor cria para desenvolvedores.

## Atividade guiada

Desenhe o fluxo authorization code com PKCE para um app mobile de inventário como uma lista numerada de requisições, indicando o papel que envia e o papel que recebe cada uma. Depois liste os escopos que o app deve pedir para mostrar o estoque e nada mais.

## Resumo

O OAuth 2.0 emite access tokens com escopo para apps clientes sem compartilhar senhas; use authorization code com PKCE para apps e client credentials para tarefas. O OpenID Connect acrescenta um ID token que diz quem entrou.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: JSON Web Tokens: estrutura e armadilhas](../jwt/README.pt-BR.md) · [Próxima: HTTPS e certificados](../https-tls/README.pt-BR.md)
