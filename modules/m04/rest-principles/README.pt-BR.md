# Princípios e restrições do REST

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar as restrições do REST e o que significam para uma API HTTP

## Pré-requisitos

[Problem Details (RFC 9457)](../../m02/problem-details/README.pt-BR.md) e [Content types e negociação](../../m03/content-negotiation/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais. Coloque entre aspas as URLs com ? ou &, para o shell repassá-las sem mudanças.

## Conceitos

O REST é um estilo de arquitetura com algumas restrições. Cliente e servidor são separados. Toda requisição é stateless: ela traz tudo de que o servidor precisa, então qualquer instância do servidor pode respondê-la. As respostas dizem se podem ir para cache. Camadas, como proxies, podem ficar no meio sem o cliente perceber. E a interface é uniforme.

Interface uniforme quer dizer que recursos são identificados por URIs, manipulados por representações como JSON, descritos por mensagens autodescritivas (método, status, media type, cabeçalhos) e conectados por links, para que um cliente siga um link next em vez de montar URLs sozinho.

## Exemplos

Leia um recurso, pergunte quais métodos uma coleção aceita e siga um link fornecido pelo servidor. No Windows, digite curl.exe, use aspas duplas nas URLs e envie corpos JSON de um arquivo, como na lição de POST.

```bash
curl -i http://127.0.0.1:8080/products/1
curl -i -X OPTIONS http://127.0.0.1:8080/products
curl -i 'http://127.0.0.1:8080/products?limit=2'
```

## Resultados esperados

O GET devolve o produto 1, o OPTIONS responde 204 No Content com Allow: GET, HEAD, POST, OPTIONS, e a requisição paginada traz um link para a próxima página no corpo e no cabeçalho Link:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.6.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 304
Cache-Control: no-store
Link: </products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19>; rel="next"

{"count":2,"items":[{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"},{"category":"cables","id":2,"name":"HDMI cable 2 m","priceCents":2450,"quantity":45,"sku":"CBL-002"}],"limit":2,"next":"/products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19","total":6}
```

## Erros comuns

Chamar de REST qualquer JSON sobre HTTP. Guardar estado de sessão no servidor entre requisições. Colocar verbos nas URIs, como /getProducts. Ignorar links e fixar padrões de URL no código dos clientes.

## Segurança

Stateless quer dizer que cada requisição leva as próprias credenciais; módulos seguintes mostram como enviá-las com segurança. Estes exemplos só leem dados.

## Atividade guiada

Para cada restrição do REST, cite algo na Practice API que a segue ou a quebra. Depois explique o que um cliente ganha ao seguir o link next em vez de calcular o próximo offset.

## Resumo

O REST restringe a interação entre clientes e servidores: requisições stateless, respostas cacheáveis, camadas e uma interface uniforme de URIs, representações, mensagens autodescritivas e links.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Recursos e design de URIs](../resources-and-uris/README.pt-BR.md)
