# Fundamentos de cache HTTP

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar frescor, validação e onde ficam os caches HTTP

## Pré-requisitos

[Representações e nomes de campos](../../m04/representations/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais e contadores ainda não usados. Coloque entre aspas as URLs com ? ou &, para o shell repassá-las sem mudanças.

## Conceitos

Um cache HTTP guarda respostas para que uma requisição posterior seja atendida sem refazer todo o trabalho. Há caches no navegador, em proxies e CDNs compartilhados e em gateways na frente de uma API. Eles economizam tempo, banda e carga no servidor, mas só quando o servidor diz por quanto tempo uma resposta continua válida.

```text
Cache                 Where it lives                    Stores responses for
private (browser)     on the user's device              that user only
shared (proxy, CDN)   between many clients and server   every client that asks
gateway / reverse     in front of the API, same owner   every client that asks
```

Duas ideias decidem o que um cache faz. Frescor: enquanto uma resposta guardada está fresca (Cache-Control: max-age), o cache responde sozinho. Validação: quando ela fica velha, o cache pergunta ao servidor se ela mudou, mandando o validador que guardou (um ETag ou uma data Last-Modified). Se nada mudou, o servidor responde 304 Not Modified sem corpo e o cache reaproveita a cópia.

```text
time 0      response stored (Cache-Control: max-age=300)
0 to 300 s  fresh: the cache answers without asking the server
after 300 s stale: the cache revalidates with If-None-Match
            304 Not Modified -> fresh again, body reused
            200 OK           -> new body stored
```

## Exemplos

Leia o catálogo, que o servidor permite guardar em cache, depois um produto, que ele não permite; por fim revalide o catálogo com o ETag recebido. Estes comandos foram escritos para bash. O PowerShell 7.3 ou mais novo repassa ao curl.exe os valores entre aspas simples com as aspas duplas internas intactas; o Windows PowerShell 5.1 remove essas aspas internas, então use Git Bash ou WSL nele.

```bash
curl -i http://127.0.0.1:8080/lab/cache/catalog
curl -i http://127.0.0.1:8080/products/1
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

## Resultados esperados

O catálogo vem com frescor e validadores:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 67
Cache-Control: public, max-age=300
ETag: "catalog-v1"
Last-Modified: Tue, 01 Dec 2026 09:00:00 GMT

{"catalog":"winter-2026","categories":["cables","storage","tools"]}
```

O produto tem o mesmo tipo de corpo, mas Cache-Control: no-store, então nenhum cache pode guardá-lo. A revalidação recebe 304 com os mesmos validadores e sem corpo:

```text
HTTP/1.1 304 Not Modified
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Cache-Control: public, max-age=300
ETag: "catalog-v1"
Last-Modified: Tue, 01 Dec 2026 09:00:00 GMT
```

## Erros comuns

Supor que a ausência de Cache-Control significa sem cache: os caches podem então estimar uma validade a partir do Last-Modified. Guardar em cache respostas que dependem do usuário sem private ou Vary. Esquecer que um 304 não tem corpo e tratá-lo como resultado vazio.

## Segurança

Um cache compartilhado que guarda uma resposta pessoal ou autenticada pode mostrá-la ao próximo cliente. Na dúvida, marque respostas com dados pessoais como no-store ou private.

## Atividade guiada

Para cada uma das três respostas acima, diga se um navegador pode guardá-la, por quanto tempo ela fica fresca e como seria revalidada. Depois explique o que uma CDN faria com o catálogo nos primeiros 300 segundos e depois disso.

## Resumo

Os caches reaproveitam respostas enquanto estão frescas e as revalidam com ETag ou Last-Modified quando ficam velhas; um 304 confirma que a cópia guardada continua boa.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Diretivas Cache-Control](../cache-control/README.pt-BR.md)
