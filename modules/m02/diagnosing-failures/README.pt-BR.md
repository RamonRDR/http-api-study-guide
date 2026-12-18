# Diagnosticando requisições com falha

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Separar falhas de rede, do cliente e do servidor usando status, cabeçalhos e saída detalhada

## Pré-requisitos

[Problem Details (RFC 9457)](../problem-details/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais. O recurso /lab/status existe só para prática: ele responde com o código de status do caminho.

## Conceitos

Diagnostique uma requisição com falha em camadas. Nenhuma linha de status quer dizer que nenhuma resposta HTTP chegou: DNS, conexão, TLS, proxy ou timeout, e a requisição pode ter sido processada ou não. Um 4xx quer dizer que o servidor respondeu e culpa a requisição. Um 5xx quer dizer que o servidor ou um gateway falhou.

Depois leia as evidências: a URL e o método exatos nas linhas de requisição verbosas, o código de status, os cabeçalhos da resposta (Allow, Retry-After, WWW-Authenticate, Content-Type) e o problem details. Duas respostas 404 podem significar coisas diferentes: um caminho desconhecido é erro de digitação na URL, um id desconhecido é um recurso ausente.

Em problemas de conexão, o curl imprime o próprio erro em vez de uma resposta, por exemplo Failed to connect quando nada escuta na porta. Experimente `curl http://127.0.0.1:8099/health` com nada rodando na porta 8099.

## Exemplos

Um erro de digitação no caminho, um produto inexistente e um erro de gateway verboso (curl.exe no Windows):

```bash
curl -i http://127.0.0.1:8080/product/1
curl -i http://127.0.0.1:8080/products/99
curl -v http://127.0.0.1:8080/lab/status/502
```

No Windows, digite curl.exe, por exemplo:

```powershell
curl.exe -v http://127.0.0.1:8080/lab/status/502
```

## Resultados esperados

A primeira requisição devolve 404 com `{"detail":"No resource matches this path.","status":404,"title":"Not Found","type":"about:blank"}` porque /product não é um recurso; a segunda devolve 404 com `{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}` porque o caminho está certo, mas o produto 99 não existe. A requisição verbosa mostra a linha de requisição GET /lab/status/502 HTTP/1.1 e a resposta HTTP/1.1 502 Bad Gateway, então a falha está do lado do servidor e a requisição em si estava correta.

## Erros comuns

Mudar várias coisas de uma vez ao depurar. Ler só o corpo e não ver a linha de status. Supor que um 404 sempre significa registro ausente. Tratar as mensagens de erro do próprio curl como respostas HTTP, ou o contrário.

## Segurança

Transcrições verbosas podem expor credenciais; remova cabeçalhos Authorization e cookies antes de compartilhá-las. Nunca desligue a verificação de TLS para fazer um erro sumir.

## Atividade guiada

Pare a Practice API e rode curl -v contra /health; anote qual camada falhou. Inicie-a de novo e produza uma falha de cada tipo (404 de caminho, 404 de id, 405, 415), descrevendo como você as distinguiu.

## Resumo

Diagnostique por camadas: sem resposta, erro do cliente ou erro do servidor; depois use a linha de requisição, o status, os cabeçalhos e o problem details para achar a causa.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Problem Details (RFC 9457)](../problem-details/README.pt-BR.md)
