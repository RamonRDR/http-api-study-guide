# HTTPS e certificados

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar o que o HTTPS protege e por que a verificação de certificados deve continuar ligada

## Pré-requisitos

[Conceitos de OAuth 2.0 e OpenID Connect](../oauth-oidc-overview/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais e o limite de requisições ainda não usado. Toda credencial deste módulo é um exemplo de prática publicado, que só funciona neste servidor local; nunca a reutilize em outro lugar.

## Conceitos

HTTPS é HTTP dentro de uma conexão TLS. O TLS dá três garantias: confidencialidade (outros na rede não conseguem ler as mensagens), integridade (não conseguem alterá-las sem que se perceba) e autenticação do servidor (o certificado prova que o cliente chegou ao nome que pediu).

```text
1. DNS finds the server address.
2. TCP connects to port 443.
3. TLS handshake: the server sends its certificate chain;
   the client checks the name, the dates and a trusted issuer;
   both agree on keys.
4. HTTP messages travel encrypted inside the TLS connection.
```

Um certificado associa um nome de host a uma chave pública e é assinado por uma autoridade certificadora em que o cliente já confia. Os clientes rejeitam um certificado cujo nome não bate, cujas datas não são válidas ou cuja cadeia não chega a uma raiz confiável. O TLS esconde o conteúdo e o caminho de uma requisição, mas não o nome do host a que o cliente se conecta nem o tamanho e o ritmo do tráfego.

## Exemplos

A Practice API fala HTTP puro em 127.0.0.1, que nunca sai da sua máquina. Compare a resposta dela com o que você veria em HTTPS: rode o curl com -v em qualquer site HTTPS em que confie, e as linhas extras que começam com asterisco mostram a versão do TLS, o titular do certificado e o emissor. Esse segundo comando não faz parte dos exemplos verificados.

```bash
curl -i http://127.0.0.1:8080/health
```

## Resultados esperados

A requisição local funciona sem TLS:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.6.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 36
Cache-Control: no-store

{"apiVersion":"0.6.0","status":"ok"}
```

Em HTTPS, as mesmas linhas HTTP só aparecem depois das linhas do handshake, e o curl para com erro se o certificado não puder ser verificado.

## Erros comuns

Desligar a verificação de certificado com -k ou uma opção de biblioteca para sumir com um erro. Enviar credenciais para URLs http fora da sua máquina. Achar que HTTPS torna um servidor confiável; ele só prova a qual servidor você chegou. Deixar certificados expirarem sem perceber.

## Segurança

Nunca desative a verificação de certificados em código real, nem temporariamente; corrija o repositório de confiança ou o nome do host. HTTP puro só é aceitável aqui porque a Practice API escuta no endereço de loopback.

## Atividade guiada

Abra um site que você usa no navegador, veja o certificado e anote o nome do titular, o emissor e a data de validade. Depois explique qual das três garantias do TLS se perderia se um cliente aceitasse qualquer certificado.

## Resumo

O HTTPS envolve o HTTP em TLS para ter confidencialidade, integridade e autenticação do servidor; certificados associam nomes a chaves por meio de autoridades confiáveis, e a verificação deles precisa ficar ligada.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Conceitos de OAuth 2.0 e OpenID Connect](../oauth-oidc-overview/README.pt-BR.md) · [Próxima: Cross-Origin Resource Sharing (CORS)](../cors/README.pt-BR.md)
