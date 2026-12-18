# Inspecionando tráfego no DevTools do navegador

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Inspecionar requisições, respostas e tempos no painel de rede do navegador

## Pré-requisitos

[urllib do Python como cliente HTTP](../python-urllib/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais e contadores ainda não usados. Coloque entre aspas as URLs com ? ou &, para o shell repassá-las sem mudanças.

## Conceitos

Todo navegador tem ferramentas de desenvolvedor com um painel Network que registra cada requisição HTTP que uma página faz: método, URL, status, cabeçalhos dos dois lados, corpo, tamanho e um detalhamento do tempo. É o jeito mais rápido de ver o que um front-end web realmente envia para uma API.

```text
Network panel column   What it shows
Name / Path            the request URL
Method, Status         GET, 200, 304 ...
Type / Initiator       fetch, document, script, and who started it
Size                   bytes transferred (small for 304 or compressed)
Time / Waterfall       DNS, connection, waiting (time to first byte), download
```

Dois recursos ligam o navegador ao resto deste módulo: o Console executa chamadas fetch para a mesma origem da página, e o Copy as cURL transforma qualquer requisição registrada em um comando curl, geralmente com muitos cabeçalhos extras que você pode remover até sobrarem só os que importam.

## Exemplos

Siga estes passos em um navegador no seu próprio computador; as verificações deste guia não conseguem executar um navegador.

```text
1. Inicie uma Practice API nova e abra http://127.0.0.1:8080/lab/cache/catalog no Chrome, Edge ou Firefox.
2. Abra o DevTools (F12 ou Ctrl+Shift+I; Cmd+Option+I no macOS) e selecione o painel Network (Rede).
3. Recarregue a página (F5, não um recarregamento forçado). Selecione a requisição do catálogo e leia a aba Headers.
4. No painel Console, rode: fetch('/products?limit=2').then(r => r.json()).then(console.log)
5. Clique com o botão direito em uma requisição no painel Network e escolha Copy e depois Copy as cURL (bash).
```

O Copy as cURL gera comandos como os dois primeiros abaixo, com mais cabeçalhos; o terceiro é o fetch do console em curl. Eles são verificados:

```bash
curl -i 'http://127.0.0.1:8080/lab/cache/catalog'
curl -i 'http://127.0.0.1:8080/lab/cache/catalog' -H 'If-None-Match: "catalog-v1"'
curl -s 'http://127.0.0.1:8080/products?limit=2'
```

## Resultados esperados

O primeiro carregamento mostra status 200, depois a recarga mostra 304 Not Modified com um tamanho transferido pequeno, porque o navegador revalidou a cópia em cache com If-None-Match. O comando copiado da recarga dá a mesma resposta:

```text
HTTP/1.1 304 Not Modified
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Cache-Control: public, max-age=300
ETag: "catalog-v1"
Last-Modified: Tue, 01 Dec 2026 09:00:00 GMT
```

O fetch imprime um objeto com items, count, total, limit e next, o mesmo JSON que o curl imprime como `{"count":2,"items":[{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"},{"category":"cables","id":2,"name":"HDMI cable 2 m","priceCents":2450,"quantity":45,"sku":"CBL-002"}],"limit":2,"next":"/products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19","total":6}`.

## Erros comuns

Testar com recarga forçada ou com Disable cache marcado e esperar 304. Ler a coluna Size sem saber que é o tamanho transferido. Colar um comando Copy as cURL com cookies ou tokens em um chamado. Esquecer que o fetch do console só funciona na origem da página, a menos que a API permita CORS.

## Segurança

O Copy as cURL inclui cookies e cabeçalhos Authorization da sua sessão real. Só compartilhe cópias deste servidor de prática e remova credenciais de qualquer outra antes de compartilhar.

## Atividade guiada

Com o painel Network aberto, peça /lab/report e depois recarregue com Disable cache marcado. Compare as colunas Size e Time com e sem compressão (o navegador sempre pede gzip) e explique o que o Waterfall mostra na fase de espera.

## Resumo

O painel Network mostra cada requisição e resposta de uma página, o Console pode enviar chamadas fetch e o Copy as cURL transforma uma requisição do navegador em um comando reproduzível.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: urllib do Python como cliente HTTP](../python-urllib/README.pt-BR.md) · [Próxima: Lendo um documento OpenAPI](../openapi-reading/README.pt-BR.md)
