# Métodos seguros, idempotentes e cacheáveis

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Classificar cada método como seguro, idempotente ou cacheável e explicar as consequências

## Pré-requisitos

[DELETE e OPTIONS](../delete-and-options/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais.

## Conceitos

Um método é seguro quando o cliente não pede nenhuma mudança no servidor: GET, HEAD e OPTIONS. Um método é idempotente quando enviar a mesma requisição várias vezes tem o mesmo efeito pretendido que enviá-la uma vez: todos os métodos seguros, mais PUT e DELETE. POST e PATCH não são idempotentes em geral.

Um método é cacheável quando suas respostas podem ser guardadas e reaproveitadas: GET e HEAD, e POST apenas em casos raros e explícitos. Se uma resposta vai de fato para o cache depende de cabeçalhos como Cache-Control; esta API envia no-store em tudo.

Essas propriedades decidem o que um cliente pode repetir automaticamente. Depois de um timeout, repetir um GET ou um PUT é inofensivo; repetir um POST às cegas pode criar uma duplicata.

## Exemplos

Envie o mesmo merge patch duas vezes; ele define um valor absoluto, então este PATCH em particular é idempotente (macOS e Linux):

```bash
curl -s -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"quantity":10}' http://127.0.0.1:8080/products/2
curl -s -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"quantity":10}' http://127.0.0.1:8080/products/2
```

A classificação em forma de tabela:

```text
Method   Safe  Idempotent  Cacheable
GET      yes   yes         yes
HEAD     yes   yes         yes
OPTIONS  yes   yes         no
PUT      no    yes         no
DELETE   no    yes         no
POST     no    no          rarely
PATCH    no    no          no
```

## Resultados esperados

Os dois comandos imprimem o mesmo corpo, `{"category":"cables","id":2,"name":"HDMI cable 2 m","priceCents":2450,"quantity":10,"sku":"CBL-002"}`, e deixam o mesmo estado: a segunda requisição não muda mais nada. Compare com a lição de POST, em que a segunda requisição idêntica devolveu 409.

## Erros comuns

Chamar um método de idempotente porque a resposta é a mesma: idempotência é sobre o estado, não a resposta, como mostrou o DELETE repetido. Supor que PATCH nunca é idempotente: um patch que define valores é, um patch que incrementa não é. Usar GET para ações com efeitos colaterais, o que quebra repetições seguras e o cache.

## Segurança

Repita automaticamente apenas requisições idempotentes. Para POST, use as chaves de idempotência vistas no módulo de REST ou pergunte ao usuário antes de repetir.

## Atividade guiada

Para cada requisição deste módulo, escreva se repeti-la depois de uma resposta perdida poderia causar dano. Depois explique por que um navegador pergunta antes de reenviar um formulário que usou POST.

## Resumo

Métodos seguros não mudam nada, métodos idempotentes têm o mesmo efeito quando repetidos e respostas cacheáveis podem ser reaproveitadas; essas regras governam as repetições.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: DELETE e OPTIONS](../delete-and-options/README.pt-BR.md) · [Próxima: Query strings e parâmetros](../query-strings/README.pt-BR.md)
