# Codificação de caracteres e UTF-8

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Enviar e ler corretamente texto não ASCII em UTF-8

## Pré-requisitos

[Números, datas e null em JSON](../json-pitfalls/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais. O recurso /lab/echo existe só para prática: ele informa como o servidor interpretou o corpo enviado e não muda nada.

## Conceitos

O JSON trocado entre sistemas deve ser UTF-8 (RFC 8259). O UTF-8 guarda caracteres ASCII em um byte e os demais em dois a quatro, então o Content-Length conta bytes, não caracteres: força tem cinco caracteres e seis bytes.

O media type application/json não tem parâmetro charset; um parâmetro charset=utf-8 é tolerado, mas esta API recusa qualquer outro charset com 415. Bytes que não são UTF-8 válido, como texto salvo em Latin-1, deixam o corpo como JSON inválido, e a API responde 400.

Em um formulário URL-encoded, caracteres fora do ASCII vão como bytes UTF-8 em percent-encoding: ç vira %C3%A7.

## Exemplos

Ecoe um documento UTF-8 e um campo de formulário, depois envie um arquivo salvo em Latin-1 com e sem charset. O arquivo latin1.json tem o mesmo documento do primeiro comando, salvo em Latin-1. No Windows, digite curl.exe e envie corpos JSON de um arquivo salvo em UTF-8, como na lição de POST; o Windows PowerShell 5.1 pode remover as aspas internas de argumentos -d. Salve esse arquivo em UTF-8 sem marca de ordem de bytes (BOM): esta API rejeita um BOM no início como JSON inválido.

```bash
curl -i -H 'Content-Type: application/json' -d '{"name":"Cabo de força"}' http://127.0.0.1:8080/lab/echo
curl -i --data-urlencode 'name=Cabo de força' http://127.0.0.1:8080/lab/echo
curl -i -H 'Content-Type: application/json' --data-binary @latin1.json http://127.0.0.1:8080/lab/echo
curl -i -H 'Content-Type: application/json; charset=iso-8859-1' --data-binary @latin1.json http://127.0.0.1:8080/lab/echo
```

## Resultados esperados

O eco JSON mostra 24 caracteres enviados como 25 bytes:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 77
Cache-Control: no-store

{"json":{"name":"Cabo de força"},"length":25,"mediaType":"application/json"}
```

O eco do formulário devolve `{"fields":{"name":["Cabo de força"]},"mediaType":"application/x-www-form-urlencoded"}`. O arquivo em Latin-1 devolve HTTP/1.1 400 Bad Request com `{"detail":"Request body is not valid JSON.","status":400,"title":"Bad Request","type":"about:blank"}`, e com charset=iso-8859-1 devolve 415 com `{"detail":"Send text as UTF-8.","status":415,"title":"Unsupported Media Type","type":"about:blank"}`.

## Erros comuns

Calcular o Content-Length pelo número de caracteres. Salvar arquivos de requisição na codificação antiga do editor. Acrescentar um BOM. Declarar um charset que não corresponde aos bytes. Fazer percent-encoding do texto duas vezes.

## Segurança

Defeitos de codificação podem corromper nomes e endereços em silêncio; teste com dados fictícios fora do ASCII, nunca com registros reais.

## Atividade guiada

Envie para /lab/echo um nome de produto fictício com uma letra acentuada e preveja o length antes de olhar. Depois salve o mesmo documento em outra codificação no seu editor, envie com --data-binary e explique o status.

## Resumo

Envie JSON em UTF-8 sem BOM; o Content-Length conta bytes, e outras codificações fazem esta API responder 400 ou 415.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Números, datas e null em JSON](../json-pitfalls/README.pt-BR.md) · [Próxima: Content types e negociação](../content-negotiation/README.pt-BR.md)
