# Lendo uma troca HTTP crua

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ler linha a linha a transcrição detalhada de uma requisição e de uma resposta

## Pré-requisitos

[Suas primeiras requisições com curl](../first-requests/README.pt-BR.md), com a Practice API rodando na porta 8080.

## Conceitos

A opção -v (verbose) faz o curl mostrar a troca inteira. Linhas que começam com asterisco são notas do próprio curl sobre a conexão; linhas que começam com o sinal de maior são a requisição que o curl enviou; linhas que começam com o sinal de menor são os cabeçalhos da resposta recebida. O corpo vem em seguida, sem prefixo.

A opção -I envia uma requisição HEAD: o servidor devolve a mesma linha de status e os mesmos cabeçalhos do GET, mas sem corpo. É uma forma barata de verificar se um recurso existe e de ler seus cabeçalhos.

Toda mensagem tem o mesmo formato: uma linha inicial, campos de cabeçalho como Nome: valor, uma linha vazia e um corpo opcional. O Content-Length diz a quem recebe quantos bytes de corpo ler.

## Exemplos

Um GET verboso e uma requisição HEAD (curl.exe no Windows):

```bash
curl -v http://127.0.0.1:8080/products/2
curl -I http://127.0.0.1:8080/health
```

## Resultados esperados

O comando verboso imprime uma transcrição como a de baixo. Suas linhas Date e a versão no User-Agent serão diferentes; o curl escreve as notas de progresso na saída de erro e o corpo na saída padrão.

```text
*   Trying 127.0.0.1:8080...
* Connected to 127.0.0.1 (127.0.0.1) port 8080
> GET /products/2 HTTP/1.1
> Host: 127.0.0.1:8080
> User-Agent: curl/8.5.0
> Accept: */*
>
< HTTP/1.1 200 OK
< Server: InventoryPracticeAPI/0.6.0
< Date: Fri, 18 Dec 2026 12:00:00 GMT
< Content-Type: application/json
< Content-Length: 100
< Cache-Control: no-store
<
{"category":"cables","id":2,"name":"HDMI cable 2 m","priceCents":2450,"quantity":45,"sku":"CBL-002"}
```

A requisição HEAD imprime só a linha de status e os cabeçalhos, com Content-Length: 36 anunciando o tamanho do corpo que um GET devolveria:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.6.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 36
Cache-Control: no-store
```

## Erros comuns

Copiar os prefixos de maior e menor para uma requisição: eles são apenas marcadores da transcrição. Usar -I e esperar um corpo. Usar -X HEAD em vez de -I: o curl fica esperando um corpo que nunca chega. Ler as notas do curl que começam com asterisco como parte da mensagem HTTP.

## Segurança

Transcrições verbosas podem conter cabeçalhos sensíveis como Authorization ou cookies. Aqui elas têm só dados fictícios; com serviços reais, remova credenciais antes de compartilhar uma transcrição.

## Atividade guiada

Rode curl -v contra /products/999 e identifique a linha de requisição, a linha de status, o valor de Content-Type e o corpo de problem details. Depois rode curl -I contra /products e compare o Content-Length com o tamanho do corpo de um GET normal.

## Resumo

curl -v mostra a requisição, os cabeçalhos da resposta e o corpo; curl -I envia HEAD e mostra só a linha de status e os cabeçalhos.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Suas primeiras requisições com curl](../first-requests/README.pt-BR.md)
