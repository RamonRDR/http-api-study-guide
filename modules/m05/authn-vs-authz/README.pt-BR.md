# Autenticação versus autorização

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Distinguir autenticação de autorização e 401 de 403

## Pré-requisitos

[Mapeando operações para métodos](../../m04/crud-mapping/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais e o limite de requisições ainda não usado. Toda credencial deste módulo é um exemplo de prática publicado, que só funciona neste servidor local; nunca a reutilize em outro lugar.

## Conceitos

Autenticação responde quem está chamando. Autorização responde o que esse chamador pode fazer. São verificações separadas: uma requisição pode estar perfeitamente autenticada e ainda assim não ser permitida.

O HTTP informa cada uma com um status diferente. 401 Unauthorized significa que o servidor não conseguiu autenticar a requisição: as credenciais faltam ou não são válidas. Ele vem com um cabeçalho WWW-Authenticate que indica os esquemas aceitos. 403 Forbidden significa que o servidor sabe quem você é e recusa a ação mesmo assim; mandar as mesmas credenciais de novo não adianta.

```text
Situation                                   Status
no credentials, or credentials not valid     401 Unauthorized + WWW-Authenticate
valid credentials, action not allowed        403 Forbidden
valid credentials, resource hidden from you  404 Not Found (does not reveal it exists)
```

## Exemplos

Chame um recurso protegido sem credenciais, depois com um token de leitura, depois tente o recurso de administração com o token de leitura e com o token de administrador. No Windows, digite curl.exe e use aspas duplas em vez de aspas simples em cada cabeçalho.

```bash
curl -i http://127.0.0.1:8080/lab/whoami
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/whoami
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/admin
curl -i -H 'Authorization: Bearer practice-token-admin' http://127.0.0.1:8080/lab/admin
```

## Resultados esperados

Sem credenciais, o servidor desafia o cliente:

```text
HTTP/1.1 401 Unauthorized
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 108
Cache-Control: no-store
WWW-Authenticate: Basic realm="practice-api", Bearer realm="practice-api"

{"detail":"Send credentials to use this resource.","status":401,"title":"Unauthorized","type":"about:blank"}
```

O token de leitura é autenticado e devolve `{"scheme":"Bearer","scopes":["read"],"subject":"reader"}`. O mesmo token no recurso de administração recebe 403, com um desafio que indica o escopo que falta:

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

O token de administrador devolve `{"scheme":"Bearer","scopes":["read","admin"],"subject":"admin"}`.

## Erros comuns

Devolver 403 quando faltam credenciais, ou 401 quando o chamador é conhecido mas não tem permissão. Tratar um login válido como permissão para tudo. Verificar a autorização só na interface, em vez de no servidor a cada requisição.

## Segurança

Estes tokens são exemplos de prática impressos neste guia; qualquer pessoa pode lê-los, então não protegem nada. Tokens reais são segredos: mantenha-os fora do código, dos logs, de capturas de tela e de URLs.

## Atividade guiada

Para cada uma das quatro respostas acima, escreva uma frase dizendo se a autenticação passou, se a autorização passou e qual status prova isso. Depois decida qual status uma API de banco deveria devolver quando um cliente conhecido pede a conta de outro cliente, e justifique.

## Resumo

A autenticação identifica o chamador; a autorização decide o que ele pode fazer. 401 com WWW-Authenticate significa não autenticado; 403 significa autenticado, mas sem permissão.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Autenticação Basic e API keys](../basic-and-api-keys/README.pt-BR.md)
