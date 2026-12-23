# API Review & Versioning Plan: solução de referência

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Como usar esta página

Termine primeiro o seu review.md. Esta é uma resposta completa, não a única: compare os fatos e os motivos, não as palavras.

## O que a API faz bem

- Os preços são inteiros em centavos, e o nome diz isso: priceCents. Não há erros de arredondamento.
- Todo erro usa problem details, então o cliente precisa de um só leitor de erros.
- As páginas trazem next no corpo e no cabeçalho Link.
- O POST aceita uma Idempotency-Key, e /health informa a versão.

## Achados

| Gravidade | Achado e evidência | Mudança sugerida |
| --- | --- | --- |
| Alta | O contrato não declara nenhum esquema de segurança, mas permite POST, PUT, PATCH e DELETE em products. | Antes de qualquer uso fora deste computador, acrescente um esquema de segurança e exija um scope de escrita. |
| Alta | PUT e PATCH em um produto não têm o parâmetro If-Match. Se duas pessoas editam ao mesmo tempo, a última apaga o trabalho da primeira. | Envie um ETag no GET e aceite If-Match, como /lab/settings faz. |
| Média | GET /products sem limit devolve todos os produtos, e o tamanho da resposta cresce com o catálogo. | Use um limit padrão na próxima versão principal. |
| Média | O mesmo GET tem dois formatos de resposta, ProductList e ProductPage, então cada cliente precisa de dois caminhos no código. | Responda sempre com ProductPage na próxima versão principal. |
| Média | Product tem additionalProperties igual a false. Um cliente que valida as respostas com este schema falha quando aparece um campo novo. | Mantenha a regra nos corpos de requisição, mas retire-a das respostas, e oriente os clientes a ignorar campos desconhecidos. |
| Baixa | Os erros observados usam type about:blank. O cliente não consegue separar dois erros 422 sem ler detail. | Publique uma URI de type para cada problema que os clientes precisam tratar. |
| Baixa | Um produto responde com Cache-Control: no-store, então cada leitura baixa tudo de novo. | Use no-cache com um ETag, para o cliente poder revalidar e receber um 304. |

## Compatível ou incompatível

| Mudança | Classe | Motivo |
| --- | --- | --- |
| Acrescentar um campo opcional a Product | Compatível, com uma condição | Clientes que ignoram campos desconhecidos continuam funcionando. Antes, afrouxe additionalProperties e avise quem valida com o schema atual. |
| Renomear priceCents para unitPriceCents | Incompatível | Clientes que leem priceCents deixam de encontrar o preço. |
| Mudar priceCents de inteiro para um texto como 12.90 | Incompatível | O tipo e o significado mudam, e os cálculos falham. |

## Plano de versões

O plano trata da troca de priceCents por unitPriceCents. Os caminhos atuais, como /products, são a versão 1 e não mudam. A versão 2 fica em /v2/products, então o cliente escolhe a versão pelo caminho. As duas versões leem e gravam os mesmos dados por seis meses. As datas são um exemplo.

| Data | Etapa | O que os clientes veem |
| --- | --- | --- |
| 2027-02-01 | Publicar a versão 2 e o contrato dela | As duas versões funcionam. O changelog mostra o novo nome e um exemplo de migração. |
| 2027-03-01 | Marcar a versão 1 como obsoleta | A versão 1 responde com os cabeçalhos Deprecation e Sunset, e as operações dela aparecem como deprecated no contrato. |
| 2027-06-01 | Falar com os clientes que ainda usam a versão 1 | Uma mensagem direta com a data e a mudança necessária. |
| 2027-08-02 | Remover a versão 1 | A versão 1 responde 410 Gone com um link para as notas de migração. |

A partir de 2027-03-01, a versão 1 envia estes cabeçalhos. Deprecation leva a data em segundos desde 1970, e Sunset usa a data comum do HTTP:

```http
Deprecation: @1803859200
Sunset: Mon, 02 Aug 2027 00:00:00 GMT
```

## Testes de contrato

- Mantenha um arquivo de contrato para cada versão e rode o verificador nos dois a cada mudança.
- Teste se a versão 1 ainda tem priceCents como inteiro e se a versão 2 tem unitPriceCents.
- Crie um produto em uma versão e leia na outra: o valor deve ser o mesmo.
- Remova os testes da versão 1 só na mesma mudança que remove a versão 1.

## Checklist da release

- Contratos das duas versões publicados e conferidos.
- Changelog e exemplo de migração publicados.
- Deprecation e Sunset testados em todos os caminhos da versão 1.
- Uso da versão 1 medido por cliente, sem dados pessoais.
- Uma pessoa definida para aprovar a remoção, e um caminho de volta se algum cliente ainda usar a versão 1.

## Outras respostas boas

Uma versão em um cabeçalho ou no media type também vale, se você explicar como o cliente a escolhe. Outros achados contam quando têm evidência no contrato ou em uma resposta. O plano precisa de datas, das duas versões funcionando juntas, de um aviso aos clientes e de testes para as duas.

## Navegação

[Voltar ao projeto](../README.pt-BR.md)
