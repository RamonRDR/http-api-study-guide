# Autenticação Basic e API keys

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Enviar credenciais Basic e API keys e explicar seus riscos

## Pré-requisitos

[Autenticação versus autorização](../authn-vs-authz/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais e o limite de requisições ainda não usado. Toda credencial deste módulo é um exemplo de prática publicado, que só funciona neste servidor local; nunca a reutilize em outro lugar.

## Conceitos

A autenticação Basic envia nome de usuário e senha no cabeçalho Authorization como Basic seguido do base64 de usuario:senha. Base64 é uma codificação, não criptografia: qualquer pessoa que veja o cabeçalho consegue decodificá-lo, então o Basic só é aceitável sobre HTTPS, e a senha viaja em toda requisição.

Uma chave de API é uma string longa e aleatória que identifica um programa chamador. Esta API a lê no cabeçalho X-API-Key. Chaves são simples para scripts entre servidores, mas em geral não têm validade nem identidade de usuário, então precisam ser guardadas como senhas, trocadas periodicamente e limitadas ao que o script precisa.

```text
Credential        Sent as                                   Typical use
user and password Authorization: Basic base64(user:password) simple internal tools, over HTTPS only
API key           X-API-Key: key (a custom header)          server-to-server scripts
bearer token      Authorization: Bearer token               users and apps, short-lived tokens
```

## Exemplos

O curl monta o cabeçalho Basic para você com -u usuario:senha; o segundo comando envia o mesmo cabeçalho à mão. Depois tente uma senha errada, a chave de API, uma chave desconhecida e duas credenciais ao mesmo tempo. No Windows, digite curl.exe e use aspas duplas em vez de aspas simples em cada cabeçalho.

```bash
curl -i -u learner:practice-only http://127.0.0.1:8080/lab/whoami
curl -i -H 'Authorization: Basic bGVhcm5lcjpwcmFjdGljZS1vbmx5' http://127.0.0.1:8080/lab/whoami
curl -i -u learner:wrong-password http://127.0.0.1:8080/lab/whoami
curl -i -H 'X-API-Key: practice-key-0001' http://127.0.0.1:8080/lab/whoami
curl -i -H 'X-API-Key: practice-key-9999' http://127.0.0.1:8080/lab/whoami
curl -i -u learner:practice-only -H 'X-API-Key: practice-key-0001' http://127.0.0.1:8080/lab/whoami
```

## Resultados esperados

Os dois primeiros comandos enviam requisições idênticas e ambos devolvem `{"scheme":"Basic","scopes":["read"],"subject":"learner"}`. A senha errada é recusada com um desafio Basic:

```text
HTTP/1.1 401 Unauthorized
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 105
Cache-Control: no-store
WWW-Authenticate: Basic realm="practice-api"

{"detail":"User name or password is not valid.","status":401,"title":"Unauthorized","type":"about:blank"}
```

A chave de API devolve `{"scheme":"ApiKey","scopes":["read"],"subject":"inventory-script"}`, a chave desconhecida recebe 401, e enviar uma chave junto com uma senha recebe 400 com `{"detail":"Send exactly one credential.","status":400,"title":"Bad Request","type":"about:blank"}`: o servidor não vai adivinhar qual credencial você quis usar.

## Erros comuns

Achar que base64 esconde a senha. Colocar chaves de API na query string, onde vão parar em logs e no histórico do navegador. Fazer commit de chaves em um repositório. Aceitar várias credenciais em uma requisição e escolher uma em silêncio.

## Segurança

Em HTTP puro, credenciais Basic e chaves de API podem ser lidas por qualquer pessoa no caminho da rede; este servidor local é o único lugar onde isso é inofensivo. Chaves reais ficam em variáveis de ambiente ou em um gerenciador de segredos, nunca em scripts compartilhados.

## Atividade guiada

Decodifique o valor bGVhcm5lcjpwcmFjdGljZS1vbmx5 com qualquer ferramenta de base64 e explique o que um atacante aprenderia com um cabeçalho Basic capturado. Depois escreva três regras para guardar e trocar a chave de API de um script noturno de exportação do inventário.

## Resumo

O Basic envia o base64 de usuario:senha e exige HTTPS; uma chave de API identifica um programa e precisa ser guardada e trocada como uma senha. Envie exatamente uma credencial por requisição.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Autenticação versus autorização](../authn-vs-authz/README.pt-BR.md) · [Próxima: Bearer tokens](../bearer-tokens/README.pt-BR.md)
