# Representações e nomes de campos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Projetar representações JSON, identificadores e nomes de campos consistentes

## Pré-requisitos

[Mapeando operações para métodos](../crud-mapping/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais. Coloque entre aspas as URLs com ? ou &, para o shell repassá-las sem mudanças.

## Conceitos

Uma representação é o documento que um cliente recebe ou envia para um recurso. Escolha um estilo de nomes e mantenha-o em todo lugar; esta API usa camelCase, como priceCents. Ponha a unidade no nome ou no tipo (priceCents, não price), mantenha identificadores opacos e estáveis e use o mesmo campo para o mesmo significado em todos os recursos.

Envolva coleções em um objeto, como items e count, em vez de um array solto: o envelope pode ganhar depois campos como total ou next sem quebrar clientes. Mantenha idênticas as representações do mesmo recurso onde quer que apareçam, em listas e em leituras individuais.

## Exemplos

Compare um produto individual, o mesmo tipo de produto dentro de uma lista e outro recurso. No Windows, digite curl.exe, use aspas duplas nas URLs e envie corpos JSON de um arquivo, como na lição de POST.

```bash
curl -i http://127.0.0.1:8080/products/2
curl -i 'http://127.0.0.1:8080/products?q=box'
curl -i http://127.0.0.1:8080/health
```

## Resultados esperados

O produto 2 devolve `{"category":"cables","id":2,"name":"HDMI cable 2 m","priceCents":2450,"quantity":45,"sku":"CBL-002"}`. A lista devolve os mesmos campos para cada item dentro de um envelope com items e count, e /health devolve `{"apiVersion":"0.7.0","status":"ok"}`.

## Erros comuns

Misturar camelCase e snake_case. Devolver um array solto no topo. Representar dinheiro como float ou sem unidade. Devolver campos diferentes para o mesmo recurso em endpoints diferentes. Expor por acidente campos internos, como versões de linha do banco.

## Segurança

Projete representações com apenas o que os clientes precisam; campos internos a mais são uma fonte comum de vazamento de dados.

## Atividade guiada

Escreva a representação JSON de um fornecedor fictício e de uma lista de fornecedores no estilo desta API. Liste três decisões de nomes e o motivo de cada uma.

## Resumo

Nomes consistentes, unidades explícitas, identificadores estáveis e envelopes para coleções tornam as representações fáceis de usar e de evoluir.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Mapeando operações para métodos](../crud-mapping/README.pt-BR.md) · [Próxima: Paginação](../pagination/README.pt-BR.md)
