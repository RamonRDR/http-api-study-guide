# DNS, TCP e TLS em visão geral

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Resumir como a resolução de nomes, a conexão TCP e o TLS antecedem uma requisição HTTP

## Pré-requisitos

[Anatomia de uma URL](../url-anatomy/README.pt-BR.md).

## Conceitos

Antes do primeiro byte de HTTP, três coisas acontecem. O DNS (Domain Name System) transforma um nome de host como api.example.com em um endereço IP; um endereço IP como 127.0.0.1 não precisa de consulta, e localhost é resolvido localmente pelo sistema operacional.

Em seguida o TCP (Transmission Control Protocol) abre uma conexão confiável com esse endereço e porta. As mensagens HTTP/1.1 trafegam por essa conexão em ordem e sem perdas.

Com https, o TLS (Transport Layer Security) roda sobre o TCP antes de qualquer HTTP: o cliente confere o certificado do servidor e os dois lados combinam chaves de criptografia. O http simples pula o TLS, então qualquer um no caminho poderia ler as mensagens; isso só é aceitável no endereço de loopback do seu próprio computador.

## Exemplos

As primeiras linhas de uma transcrição verbosa do curl contra a Practice API mostram o passo TCP; não há consulta DNS porque o host é um endereço IP, nem TLS porque o esquema é http:

```text
*   Trying 127.0.0.1:8080...
* Connected to 127.0.0.1 (127.0.0.1) port 8080
> GET /health HTTP/1.1
> Host: 127.0.0.1:8080
```

## Resultados esperados

Trying 127.0.0.1:8080 é a tentativa de conexão TCP, Connected a confirma, e as linhas que começam com o sinal de maior são a requisição HTTP. Contra uma URL https, linhas extras sobre o handshake TLS e o certificado apareceriam entre Connected e a requisição.

## Erros comuns

Culpar a API por uma falha de DNS como Could not resolve host: a consulta do nome falhou antes de o HTTP começar. Ler Connection refused como erro HTTP: nada estava escutando naquela porta. Desligar a verificação de certificado com -k para calar um erro de TLS em vez de corrigir a causa.

## Segurança

A Practice API usa http simples só porque nunca sai de 127.0.0.1. APIs reais precisam usar https; nunca envie credenciais por http simples para outro computador e nunca desligue a verificação de certificado fora de um teste descartável.

## Atividade guiada

Para a URL https://api.example.com/products, liste em ordem os passos DNS, TCP, TLS e HTTP e escreva qual porta o TCP usaria. Depois explique por que http://127.0.0.1:8080/health precisa apenas de TCP e HTTP.

## Resumo

O DNS encontra o endereço, o TCP abre a conexão, o TLS a protege no https e só então o HTTP envia a requisição.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Anatomia de uma URL](../url-anatomy/README.pt-BR.md) · [Próxima: Instalando e conferindo o curl](../installing-curl/README.pt-BR.md)
