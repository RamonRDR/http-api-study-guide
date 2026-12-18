# Descrevendo dados com JSON Schema

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ler e escrever um JSON Schema pequeno para um recurso

## Pré-requisitos

[Formulários e uploads multipart](../forms-and-multipart/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais. O recurso /lab/echo existe só para prática: ele informa como o servidor interpretou o corpo enviado e não muda nada.

## Conceitos

O JSON Schema descreve em JSON o formato de um documento JSON. type restringe o tipo do valor, properties descreve cada membro, required lista os membros obrigatórios, additionalProperties como false proíbe qualquer outro membro, e palavras-chave como pattern, minLength, maximum e enum restringem valores.

Um schema é um contrato que clientes, servidores, documentação e testes podem compartilhar. Esta API publica em /schemas/product o schema dos documentos de produto que aceita, escrito no draft 2020-12; o id é atribuído pelo servidor e por isso não faz parte dele.

## Exemplos

Busque o schema e depois envie um documento sem um membro obrigatório e outro com um membro a mais. No Windows, digite curl.exe e envie corpos JSON de um arquivo salvo em UTF-8, como na lição de POST; o Windows PowerShell 5.1 pode remover as aspas internas de argumentos -d.

```bash
curl -s http://127.0.0.1:8080/schemas/product
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990}' http://127.0.0.1:8080/products
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25,"id":7}' http://127.0.0.1:8080/products
```

## Resultados esperados

O schema, formatado aqui para leitura (o servidor o envia em uma linha):

```text
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "category": {
      "enum": [
        "cables",
        "storage",
        "tools"
      ]
    },
    "name": {
      "maxLength": 80,
      "minLength": 1,
      "pattern": "\\S",
      "type": "string"
    },
    "priceCents": {
      "maximum": 100000000,
      "minimum": 0,
      "type": "integer"
    },
    "quantity": {
      "maximum": 100000000,
      "minimum": 0,
      "type": "integer"
    },
    "sku": {
      "pattern": "^[A-Z]{3}-[0-9]{3}$",
      "type": "string"
    }
  },
  "required": [
    "sku",
    "name",
    "category",
    "priceCents",
    "quantity"
  ],
  "title": "Product",
  "type": "object"
}
```

O primeiro documento devolve HTTP/1.1 422 Unprocessable Content com `{"detail":"Missing field: quantity.","status":422,"title":"Unprocessable Content","type":"about:blank"}`, e o segundo devolve 422 com `{"detail":"Unknown field: id.","status":422,"title":"Unprocessable Content","type":"about:blank"}`. Cada um corresponde a uma regra do schema: required e additionalProperties.

## Erros comuns

Esquecer o additionalProperties, deixando erros de digitação passarem em silêncio. Escrever um pattern sem âncoras. Tratar o schema só como documentação, até ele se afastar do código. Colocar campos atribuídos pelo servidor, como id, no schema de entrada.

## Segurança

A verificação por schema é uma camada: o servidor ainda precisa conferir permissões e regras de negócio, como um sku único.

## Atividade guiada

Leia o schema e liste três documentos que ele rejeita e um que aceita. Depois escreva um schema pequeno para um fornecedor fictício com nome obrigatório e email opcional.

## Resumo

O JSON Schema transforma o formato de um documento em um contrato compartilhável: tipos, membros obrigatórios, regras de valor e nenhuma surpresa.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Formulários e uploads multipart](../forms-and-multipart/README.pt-BR.md) · [Próxima: Validando payloads de requisição](../validating-payloads/README.pt-BR.md)
