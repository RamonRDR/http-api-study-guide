# ETags e requisições condicionais

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar ETag, If-None-Match e If-Match para revalidação e proteção contra atualização perdida

## Pré-requisitos

[Diretivas Cache-Control](../cache-control/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais e contadores ainda não usados. Coloque entre aspas as URLs com ? ou &, para o shell repassá-las sem mudanças.

## Conceitos

Um ETag é um rótulo opaco de versão de uma representação, enviado como texto entre aspas ("settings-v1"); o prefixo W/ marca um ETag fraco, que só promete conteúdo equivalente. Os clientes o devolvem em cabeçalhos condicionais, e o servidor avalia a condição antes de fazer o trabalho.

```text
Request header       Compared with     Used for                  When it fails
If-None-Match        ETag (weak)       revalidating a cache      304 Not Modified (GET)
If-Modified-Since    Last-Modified     revalidating a cache      304 Not Modified (GET)
If-Match             ETag (strong)     safe updates              412 Precondition Failed
(none on a write)    -                 servers that require one  428 Precondition Required
```

Leituras usam If-None-Match (ou If-Modified-Since com a data de Last-Modified): se a versão ainda corresponde, a resposta é 304 Not Modified sem corpo. Escritas usam If-Match para evitar atualizações perdidas: se alguém mudou o recurso depois da sua leitura, o ETag não corresponde mais e o servidor recusa com 412 Precondition Failed em vez de sobrescrever a mudança. Um servidor pode exigir a condição e responder 428 Precondition Required quando ela falta.

## Exemplos

Revalide o catálogo por ETag e por data. Depois leia as configurações, tente uma escrita sem condição, escreva com o ETag lido e repita essa escrita como se um segundo cliente ainda tivesse o ETag antigo. Estes comandos foram escritos para bash. O PowerShell 7.3 ou mais novo repassa ao curl.exe os valores entre aspas simples com as aspas duplas internas intactas; o Windows PowerShell 5.1 remove essas aspas internas, então use Git Bash ou WSL nele.

```bash
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
curl -i -H 'If-Modified-Since: Tue, 01 Dec 2026 09:00:00 GMT' http://127.0.0.1:8080/lab/cache/catalog
curl -i http://127.0.0.1:8080/lab/settings
curl -i -X PUT -H 'Content-Type: application/json' -d '{"lowStockThreshold":8}' http://127.0.0.1:8080/lab/settings
curl -i -X PUT -H 'Content-Type: application/json' -H 'If-Match: "settings-v1"' -d '{"lowStockThreshold":8}' http://127.0.0.1:8080/lab/settings
curl -i -X PUT -H 'Content-Type: application/json' -H 'If-Match: "settings-v1"' -d '{"lowStockThreshold":10}' http://127.0.0.1:8080/lab/settings
```

## Resultados esperados

As duas revalidações devolvem 304 sem corpo. As configurações devolvem `{"lowStockThreshold":5}` com ETag: "settings-v1" e Cache-Control: no-cache. A escrita sem condição é recusada:

```text
HTTP/1.1 428 Precondition Required
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 126
Cache-Control: no-store

{"detail":"Send If-Match with the ETag from your last GET.","status":428,"title":"Precondition Required","type":"about:blank"}
```

A escrita condicional devolve `{"lowStockThreshold":8}` com o novo ETag "settings-v2". A segunda escrita ainda leva "settings-v1", então é recusada e nada muda:

```text
HTTP/1.1 412 Precondition Failed
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 130
Cache-Control: no-store
ETag: "settings-v2"

{"detail":"The settings changed since that ETag; GET them again.","status":412,"title":"Precondition Failed","type":"about:blank"}
```

## Erros comuns

Enviar o ETag sem as aspas duplas. Usar um ETag fraco com If-Match, que exige correspondência forte. Tratar o 412 como bug em vez de ler o recurso de novo, combinar as mudanças e tentar outra vez. Gerar ETags a partir de dados que mudam a cada requisição, como um horário, e nada nunca corresponde.

## Segurança

Atualizações perdidas destroem em silêncio o trabalho de outras pessoas. Todo recurso editado por mais de uma pessoa ou processo merece If-Match; leia de novo e decida, nunca repita um 412 às cegas com o novo ETag.

## Atividade guiada

Dois administradores abrem as configurações ao mesmo tempo e ambos partem de "settings-v1". Escreva a sequência de requisições e respostas quando o primeiro salva 8 e o segundo salva 12, e diga o que o segundo administrador deveria ver. Depois explique por que o If-None-Match usa comparação fraca e o If-Match usa comparação forte.

## Resumo

ETags identificam versões. If-None-Match e If-Modified-Since permitem revalidações baratas com 304; If-Match torna as escritas seguras, com 412 para uma versão velha e 428 quando falta a condição.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Diretivas Cache-Control](../cache-control/README.pt-BR.md) · [Próxima: Compressão e tamanho do payload](../compression/README.pt-BR.md)
