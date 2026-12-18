# Diretivas Cache-Control

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escolher diretivas Cache-Control para respostas públicas, privadas e sensíveis

## Pré-requisitos

[Fundamentos de cache HTTP](../http-caching/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais e contadores ainda não usados. Coloque entre aspas as URLs com ? ou &, para o shell repassá-las sem mudanças.

## Conceitos

Cache-Control é o cabeçalho de resposta que diz a todo cache o que ele pode fazer. Suas diretivas se combinam: public, max-age=300 deixa qualquer cache reaproveitar a resposta por cinco minutos; private, no-cache deixa só o cache do próprio usuário guardá-la e exige consultar o servidor antes de cada uso; no-store proíbe guardá-la.

```text
Directive               Meaning
public                  any cache may store it
private                 only the user's own cache may store it
no-cache                may be stored, but revalidate before every use
no-store                never store it anywhere
max-age=300             fresh for 300 seconds
s-maxage=600            freshness for shared caches only
must-revalidate         once stale, never use without revalidating
immutable               will not change while fresh; skip revalidation
```

Escolha pelo público e pela sensibilidade. Dados públicos que mudam pouco (um catálogo, um logo) recebem public e um max-age compatível com a frequência de mudança. Dados de um usuário recebem private. Respostas com segredos, tokens ou dados pessoais que não devem ficar em disco recebem no-store. Quando uma resposta varia conforme um cabeçalho da requisição (Accept-Encoding, Accept-Language), o servidor o lista em Vary para os caches guardarem uma cópia por variante.

## Exemplos

Compare três políticas da mesma API: o catálogo compartilhado, um perfil de usuário e uma resposta de identidade autenticada. No Windows, digite curl.exe e use aspas duplas nas URLs e nos cabeçalhos.

```bash
curl -i http://127.0.0.1:8080/lab/cache/catalog
curl -i http://127.0.0.1:8080/lab/cache/profile
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/whoami
```

## Resultados esperados

O catálogo tem Cache-Control: public, max-age=300. O perfil só pode ficar no cache do usuário e exige revalidação:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 49
Cache-Control: private, no-cache
ETag: "profile-v1"

{"language":"en","theme":"dark","user":"learner"}
```

A resposta autenticada devolve `{"scheme":"Bearer","scopes":["read"],"subject":"reader"}` com Cache-Control: no-store, como todo recurso de produto desta API.

## Erros comuns

Usar no-cache quando a intenção é no-store: no-cache ainda permite guardar. Definir um max-age longo para dados que mudam, e os clientes continuam mostrando valores antigos. Marcar respostas autenticadas como public. Esquecer o Vary quando o corpo depende de um cabeçalho da requisição.

## Segurança

Caches compartilhados não reaproveitam respostas a requisições com cabeçalho Authorization, a menos que a resposta permita isso explicitamente (public, s-maxage ou must-revalidate); nunca acrescente essas diretivas a respostas pessoais. Tokens e dados pessoais merecem no-store.

## Atividade guiada

Escreva um valor de Cache-Control para cada resposta de uma loja on-line: as imagens dos produtos, a lista de preços atualizada a cada hora, o carrinho, a página de confirmação do pedido e a resposta do login. Justifique cada escolha em uma frase.

## Resumo

As diretivas Cache-Control dizem quem pode guardar uma resposta, por quanto tempo e se ela precisa ser revalidada; ajuste-as ao público e à sensibilidade dos dados.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Fundamentos de cache HTTP](../http-caching/README.pt-BR.md) · [Próxima: ETags e requisições condicionais](../conditional-requests/README.pt-BR.md)
