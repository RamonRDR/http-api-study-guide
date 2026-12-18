# Clientes, servidores e o ciclo requisição–resposta

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Descrever os papéis de cliente e servidor e acompanhar um ciclo de requisição e resposta

## Pré-requisitos

[O que são HTTP e APIs](../what-is-http-and-an-api/README.pt-BR.md).

## Conceitos

O cliente inicia toda troca: abre uma conexão, envia uma requisição e espera. O servidor escuta em um endereço e porta, lê a requisição, decide o que fazer e envia exatamente uma resposta. Navegadores, curl e aplicativos móveis são clientes; a Inventory Practice API é um servidor.

Um ciclo de requisição e resposta tem quatro passos: o cliente conecta, o cliente envia a requisição, o servidor a processa e o servidor devolve a resposta. Com HTTP/1.1 a conexão pode continuar aberta e levar o próximo ciclo, mas cada requisição continua recebendo sua própria resposta.

O servidor nunca envia uma resposta que ninguém pediu. Se o cliente não recebe nenhuma linha de status, nenhuma resposta HTTP chegou: o servidor pode não estar rodando (conexão recusada), a rede pode ter falhado, ou o servidor pode ter recebido e até processado a requisição sem responder antes de o cliente desistir. Por isso a falta de resposta não prova que a requisição não foi processada, o que importa antes de repetir uma requisição que altera dados.

## Exemplos

Um health check é o menor ciclo útil. O cliente pergunta se o serviço está no ar e o servidor responde com um documento JSON curto:

```http
GET /health HTTP/1.1
Host: 127.0.0.1:8080

HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 36
Cache-Control: no-store

{"apiVersion":"0.7.0","status":"ok"}
```

## Resultados esperados

O cliente enviou uma requisição (GET /health) e recebeu uma resposta com status 200 e o corpo `{"apiVersion":"0.7.0","status":"ok"}`. Se a Practice API estivesse parada, o curl informaria que não conseguiu conectar, e não haveria nenhuma linha de status.

## Erros comuns

Esperar que o servidor envie dados sem uma requisição. Confundir um erro de conexão (o servidor não está acessível) com um status de erro HTTP como 404 (o servidor respondeu, mas o recurso não existe). Supor que cliente e servidor precisam estar em computadores diferentes: neste guia os dois rodam na sua máquina.

## Segurança

Seu computador faz os dois papéis neste guia. A Practice API escuta somente em 127.0.0.1, então nenhum outro computador da sua rede consegue enviar requisições a ela.

## Atividade guiada

Desenhe os quatro passos do ciclo acima como caixas e setas. Marque quais passos acontecem no cliente e quais no servidor, e onde um erro de conexão interromperia o ciclo.

## Resumo

O cliente envia uma requisição e o servidor devolve uma resposta; sem linha de status nenhuma resposta HTTP chegou, o que não prova que a requisição nunca foi processada.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: O que são HTTP e APIs](../what-is-http-and-an-api/README.pt-BR.md) · [Próxima: Anatomia de uma URL](../url-anatomy/README.pt-BR.md)
