# Versionamento e evolução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Classificar mudanças incompatíveis e escolher uma estratégia de versionamento e descontinuação

## Pré-requisitos

[Projetando erros consistentes](../error-design/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais. Coloque entre aspas as URLs com ? ou &, para o shell repassá-las sem mudanças.

## Conceitos

Uma API é um contrato: depois que clientes dependem dela, mudá-la pode quebrá-los. Mudanças aditivas costumam ser seguras; remover, renomear ou mudar o significado de algo é uma quebra. Os clientes devem ignorar campos desconhecidos para que acréscimos continuem seguros.

```text
Change                                     Breaking?
add an optional field to a response        no
add a new resource or query parameter      no
add a new error status for invalid input   usually no
remove or rename a field                   yes
change a field's type or meaning           yes
make an optional request field required    yes
```

Estratégias comuns são a versão no caminho (/v2/products), a versão em um cabeçalho ou media type, ou uma evolução cuidadosa sem versões. Anuncie quebras com antecedência; os cabeçalhos Deprecation e Sunset (RFC 9745 e RFC 8594) dizem aos clientes quando um recurso vai parar de funcionar. Esta Practice API cresceu de 0.1.0 a 0.8.0 só com acréscimos e informa sua versão em /health.

## Exemplos

Leia a versão informada pelo servidor e depois um produto que mantém o mesmo formato desde a 0.1.0. No Windows, digite curl.exe, use aspas duplas nas URLs e envie corpos JSON de um arquivo, como na lição de POST.

```bash
curl -i http://127.0.0.1:8080/health
curl -i http://127.0.0.1:8080/products/1
```

## Resultados esperados

O health check devolve `{"apiVersion":"0.8.0","status":"ok"}`, e o produto 1 devolve `{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"}`: os mesmos campos que todas as lições anteriores mostraram.

## Erros comuns

Subir a versão a cada mudança aditiva. Fazer quebras sem nova versão ou período de descontinuação. Clientes que falham com campos desconhecidos. Manter versões antigas para sempre sem data de sunset.

## Segurança

Versões antigas ainda precisam de correções de segurança enquanto rodarem; uma data de sunset limita quantas versões você precisa proteger.

## Atividade guiada

Classifique cinco mudanças no recurso de produtos como quebra ou não: acrescentar um campo weightGrams, renomear name para title, permitir sort=category, tornar quantity opcional no POST, devolver 422 em vez de 400 para um limit ruim. Justifique cada uma.

## Resumo

Evolua APIs por acréscimo, trate remoções e renomeações como quebras, versione de propósito e anuncie descontinuações com datas.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Projetando erros consistentes](../error-design/README.pt-BR.md) · [Próxima: Chaves de idempotência e retries seguros](../idempotency-keys/README.pt-BR.md)
