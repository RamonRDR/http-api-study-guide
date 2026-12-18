# Testes de contrato e mocks

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Conferir respostas contra um contrato e explicar contratos orientados ao consumidor e mocks

## Pré-requisitos

[Escrevendo um contrato OpenAPI](../openapi-writing/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais e contadores ainda não usados. Coloque entre aspas as URLs com ? ou &, para o shell repassá-las sem mudanças.

## Conceitos

Um teste de contrato envia requisições reais e verifica se cada resposta está documentada: o status, o media type e o corpo comparado ao schema. Ele encontra a divergência, o afastamento lento entre o que um documento promete e o que o código faz, antes que os clientes a encontrem.

```text
Approach                    Who writes the expectations   Catches
provider contract test      the API team (OpenAPI)        the API breaking its published contract
consumer-driven contract    each client team              changes that break a specific client
mock / stub from contract   generated from the contract   lets clients work before the API exists
end-to-end test             anyone                        integration problems, slowly and late
```

Os contratos guiados pelo consumidor invertem isso: cada cliente registra as requisições que faz e os campos de que precisa, e o provedor roda essas expectativas na própria pipeline, então descobre qual mudança quebraria qual cliente. Mocks gerados a partir de um contrato deixam um front-end ou um parceiro começar a trabalhar com respostas falsas mas no formato do contrato, desde que o contrato seja mantido honesto por testes como este.

## Exemplos

O repositório inclui um pequeno verificador de contrato escrito com a biblioteca padrão do Python. Ele envia nove requisições fixas que nunca mudam dados, então pode ser rodado a qualquer momento, e compara cada resposta com o practice-api/openapi.json. Rode os comandos Python a partir da raiz do repositório; no Windows, digite py se python não for encontrado.

```bash
python practice-api/contract_check.py
```

Agora simule uma divergência: copie practice-api/openapi.json para drifted.json, mude o tipo de priceCents no schema Product de integer para string e verifique de novo. O comando curl mostra o que o servidor realmente envia.

```bash
python practice-api/contract_check.py --contract drifted.json
curl -s http://127.0.0.1:8080/products/1
```

## Resultados esperados

Com o contrato real, tudo o que está documentado passa, e o recurso de configurações, que o documento não descreve, é pulado:

```text
PASS GET /health -> 200 application/json
PASS GET /products -> 200 application/json
PASS GET /products?limit=2 -> 200 application/json
PASS GET /products/1 -> 200 application/json
PASS GET /products/99 -> 404 application/problem+json
PASS GET /products?sort=price -> 400 application/problem+json
PASS POST /products -> 422 application/problem+json
SKIP GET /lab/settings: not in the contract
SKIP PUT /lab/settings: not in the contract
Checked 9 requests: 7 passed, 0 failed, 2 skipped.
```

Com a cópia divergente, toda resposta que contém um produto falha, com o local do problema, e o verificador termina com código 1:

```text
PASS GET /health -> 200 application/json
FAIL GET /products -> 200: $: matches none of 2 oneOf schemas; closest: $.items[0].priceCents: expected string
FAIL GET /products?limit=2 -> 200: $: matches none of 2 oneOf schemas; closest: $.items[0].priceCents: expected string
FAIL GET /products/1 -> 200: $.priceCents: expected string
PASS GET /products/99 -> 404 application/problem+json
PASS GET /products?sort=price -> 400 application/problem+json
PASS POST /products -> 422 application/problem+json
SKIP GET /lab/settings: not in the contract
SKIP PUT /lab/settings: not in the contract
Checked 9 requests: 4 passed, 3 failed, 2 skipped.
```

O curl confirma que o servidor envia priceCents como número: `{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"}`. Aqui quem divergiu foi o contrato; em projetos reais normalmente é o código, e a correção é uma decisão consciente sobre qual dos dois está certo.

## Erros comuns

Testar só os status e nunca os corpos. Rodar testes de contrato à mão em vez de no CI. Deixar os mocks se afastarem do contrato, e os clientes são construídos sobre um comportamento que a API nunca teve. Enviar, em um teste de contrato, requisições que mudam dados compartilhados.

## Segurança

Rode testes de contrato em ambientes locais ou de teste dedicados, com dados fictícios, nunca em produção com contas reais. Este verificador recusa qualquer servidor que não seja 127.0.0.1 ou localhost.

## Atividade guiada

Faça mais duas cópias divergentes: uma que remove o 404 do getProduct e outra que marca um novo campo color como obrigatório em Product. Preveja a saída do verificador para cada uma, rode-o e compare. Depois descreva qual expectativa guiada pelo consumidor teria pegado primeiro a mudança do color.

## Resumo

Testes de contrato comparam respostas reais com o status, o media type e o schema documentados; rode-os automaticamente, trate as falhas como divergências a resolver e use expectativas dos consumidores e mocks para manter clientes e provedores alinhados.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Escrevendo um contrato OpenAPI](../openapi-writing/README.pt-BR.md) · [Próxima: GraphQL, gRPC e WebSockets comparados](../other-api-styles/README.pt-BR.md)
