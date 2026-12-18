# Recursos e design de URIs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Modelar recursos e coleções com URIs consistentes e previsíveis

## Pré-requisitos

[Princípios e restrições do REST](../rest-principles/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais. Coloque entre aspas as URLs com ? ou &, para o shell repassá-las sem mudanças.

## Conceitos

Um recurso é qualquer coisa que valha um nome: um produto, a coleção de produtos, um schema. Nomeie recursos com substantivos, use nomes de coleção no plural, ponha o identificador do item no caminho e deixe os verbos para o método HTTP. Parâmetros de query refinam uma coleção; eles não nomeiam outro recurso.

Mantenha as URIs previsíveis e estáveis: minúsculas, hífens entre palavras, sem extensão de arquivo e com uma forma canônica. Esta API trata /products/ com barra final como outro caminho, desconhecido.

## Exemplos

Leia a coleção, um item e uma visão filtrada, depois duas URIs que não são recursos aqui. No Windows, digite curl.exe, use aspas duplas nas URLs e envie corpos JSON de um arquivo, como na lição de POST.

```bash
curl -i http://127.0.0.1:8080/products
curl -i http://127.0.0.1:8080/products/3
curl -i 'http://127.0.0.1:8080/products?category=storage'
curl -i http://127.0.0.1:8080/products/
curl -i http://127.0.0.1:8080/product/3
```

Os recursos desta API:

```text
/products               collection of products
/products/3             one product, identified by id
/products?category=x    the same collection, filtered
/schemas/product        a related resource: the product schema
/product/3, /products/  not resources here: 404
```

## Resultados esperados

As três primeiras requisições devolvem 200 com os seis produtos, o produto 3 e os dois produtos de storage. As duas últimas devolvem HTTP/1.1 404 Not Found com `{"detail":"No resource matches this path.","status":404,"title":"Not Found","type":"about:blank"}`.

## Erros comuns

Verbos nos caminhos, como /createProduct. Misturar singular e plural. Expor nomes de tabelas ou ids internos que podem mudar. Tratar /products e /products/ como iguais sem redirecionar um para o outro.

## Segurança

Identificadores em URIs acabam em logs e no histórico do navegador; nunca coloque segredos ou dados pessoais em um caminho ou query string.

## Atividade guiada

Projete URIs para fornecedores fictícios e suas listas de preços, incluindo um fornecedor, todas as listas de um fornecedor e listas filtradas por moeda. Explique cada escolha.

## Resumo

URIs nomeiam recursos com substantivos e identificadores estáveis; os métodos levam a ação e os parâmetros de query refinam coleções.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Princípios e restrições do REST](../rest-principles/README.pt-BR.md) · [Próxima: Mapeando operações para métodos](../crud-mapping/README.pt-BR.md)
