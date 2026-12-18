# Compressão e tamanho do payload

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Negociar compressão e reduzir o tamanho do payload

## Pré-requisitos

[ETags e requisições condicionais](../conditional-requests/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais e contadores ainda não usados. Coloque entre aspas as URLs com ? ou &, para o shell repassá-las sem mudanças.

## Conceitos

Formatos de texto como JSON se comprimem bem. O cliente lista em Accept-Encoding as codificações que sabe decodificar; o servidor pode comprimir o corpo e diz como em Content-Encoding. Como a mesma URL passa a ter várias representações, o servidor manda Vary: Accept-Encoding para que os caches não entreguem um corpo comprimido a um cliente que não consegue lê-lo.

```text
Content-Encoding   Notes
gzip               supported almost everywhere
br                 Brotli: smaller text, common in browsers and CDNs
zstd               fast, newer; check client support
identity           no compression (the default)
```

Um servidor que comprime na hora muitas vezes não sabe o tamanho final antes, então em vez de Content-Length ele manda o corpo em pedaços com Transfer-Encoding: chunked. A compressão gasta CPU e ajuda pouco em corpos pequenos ou já comprimidos (imagens, arquivos compactados). O payload também diminui quando se manda menos: paginação, seleção de campos e omissão de campos não usados.

## Exemplos

Peça o relatório de estoque de três jeitos: sem pedir compressão, com a opção --compressed do curl (o curl manda Accept-Encoding e descomprime a resposta para você) e recusando o gzip explicitamente com q=0. No Windows, digite curl.exe e use aspas duplas nas URLs e nos cabeçalhos.

```bash
curl -i http://127.0.0.1:8080/lab/report
curl -i --compressed http://127.0.0.1:8080/lab/report
curl -i -H 'Accept-Encoding: gzip;q=0' http://127.0.0.1:8080/lab/report
```

## Resultados esperados

A primeira e a terceira respostas são idênticas e sem compressão, com Content-Length e Vary; o relatório JSON vem depois destes cabeçalhos e não é repetido aqui:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 415
Cache-Control: no-store
Vary: Accept-Encoding
```

Com --compressed o servidor manda gzip em pedaços; o curl imprime os cabeçalhos recebidos e depois o corpo descomprimido, o mesmo relatório de 415 bytes:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Encoding: gzip
Transfer-Encoding: chunked
Cache-Control: no-store
Vary: Accept-Encoding
```

## Erros comuns

Mandar Accept-Encoding: gzip à mão sem --compressed e depois imprimir dados binários no terminal. Esquecer o Vary: Accept-Encoding, e um cache entrega gzip a um cliente que não pediu. Comprimir respostas minúsculas ou imagens JPEG. Medir o tamanho do payload antes da compressão e tirar conclusões sobre a rede.

## Segurança

Comprimir respostas que misturam segredos com texto controlado por um atacante pode vazar o segredo pelo tamanho comprimido (o ataque BREACH sobre HTTPS). Evite comprimir essas respostas ou mantenha os segredos fora delas.

## Atividade guiada

Compare os dois downloads com curl -s -o report.json -w '%{size_download}' e o mesmo acrescentando --compressed, e calcule a economia em porcentagem. Depois liste três maneiras de reduzir o tamanho da listagem /products sem compressão.

## Resumo

Accept-Encoding e Content-Encoding negociam a compressão, Vary: Accept-Encoding mantém os caches corretos, e payloads menores também vêm de mandar só os dados de que o cliente precisa.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: ETags e requisições condicionais](../conditional-requests/README.pt-BR.md) · [Próxima: Timeouts](../timeouts/README.pt-BR.md)
