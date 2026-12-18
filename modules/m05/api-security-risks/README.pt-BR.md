# Riscos comuns de segurança em APIs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reconhecer autorização de objeto quebrada, exposição excessiva de dados e riscos de injeção em uma API

## Pré-requisitos

[Cross-Origin Resource Sharing (CORS)](../cors/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais e o limite de requisições ainda não usado. Toda credencial deste módulo é um exemplo de prática publicado, que só funciona neste servidor local; nunca a reutilize em outro lugar.

## Conceitos

A maioria das violações de APIs vem de uma lista curta de erros, reunida no OWASP API Security Top 10. O mais comum é a autorização quebrada no nível de objeto: a API verifica que o chamador está logado, mas não que o objeto pedido pertence a ele.

```text
Risk                                    Example in an inventory API
broken object level authorization        reading /orders/42 of another customer
broken authentication                    tokens that never expire, weak passwords
excessive data exposure                  returning internal cost fields to everyone
missing rate limits                      unlimited login attempts
broken function level authorization      a reader calling an admin endpoint
injection                                building SQL from the sort parameter
security misconfiguration                verbose stack traces, CORS allowing any origin
```

As defesas são, em grande parte, decisões de design: verificar a autorização de cada objeto e de cada função no servidor; devolver só os campos de que cada chamador precisa; validar e usar listas permitidas para toda entrada, inclusive nomes de ordenação e filtro; limitar taxa e tamanho das requisições; e responder erros sem detalhes internos, como fazem os problem details.

## Exemplos

Veja como a Practice API responde a quatro requisições arriscadas: uma chave de API só de leitura no recurso de administração, um produto inexistente, um método não suportado e um token com um caractere a mais. No Windows, digite curl.exe e use aspas duplas em vez de aspas simples em cada cabeçalho.

```bash
curl -i -H 'X-API-Key: practice-key-0001' http://127.0.0.1:8080/lab/admin
curl -i http://127.0.0.1:8080/products/99
curl -i -X DELETE http://127.0.0.1:8080/lab/whoami
curl -i -H 'Authorization: Bearer practice-token-readerx' http://127.0.0.1:8080/lab/whoami
```

## Resultados esperados

A chave de API é autenticada mas não tem permissão, então a resposta é 403 sem desafio Bearer:

```text
HTTP/1.1 403 Forbidden
Server: InventoryPracticeAPI/0.6.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 113
Cache-Control: no-store

{"detail":"This credential does not have the admin scope.","status":403,"title":"Forbidden","type":"about:blank"}
```

O produto inexistente devolve `{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}`, o DELETE recebe 405 com Allow, e o token alterado recebe 401 com error="invalid_token". Nenhum dos erros revela stack traces, caminhos de arquivo ou qual parte do token estava errada.

## Erros comuns

Confiar em ids enviados pelo cliente sem verificar o dono. Devolver linhas inteiras do banco e filtrá-las no cliente. Montar consultas a partir de nomes de parâmetros. Mensagens de erro detalhadas que ajudam atacantes. Verificações de segurança só no front-end.

## Segurança

Teste esses riscos apenas em sistemas que são seus ou que você tem autorização explícita para testar, como este servidor local. Sondar outras APIs sem permissão é ilegal em muitos países, mesmo com boas intenções.

## Atividade guiada

Escolha três riscos da tabela e, para cada um, escreva uma requisição contra uma API fictícia de pedidos que o exporia e a resposta que uma API segura daria no lugar. Use status e problem details dos módulos anteriores.

## Resumo

Verifique a autorização por objeto e por função, exponha só os campos necessários, use listas permitidas nas entradas, limite a taxa e mantenha os detalhes de erro genéricos; o OWASP API Security Top 10 lista o que mais dá errado.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Cross-Origin Resource Sharing (CORS)](../cors/README.pt-BR.md) · [Próxima: Rate limiting e proteção contra abuso](../rate-limiting/README.pt-BR.md)
