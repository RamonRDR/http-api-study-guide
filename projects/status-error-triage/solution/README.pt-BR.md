# Status & Error Triage: solução de referência

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Como usar esta página

Termine primeiro o seu triage.md. Esta é uma resposta completa, não a única: compare os fatos e os motivos, não as palavras.

## As sete falhas

| Passo | Status | Classe | Causa e evidência | Quem age |
| --- | --- | --- | --- | --- |
| 1 | 404 | Erro do cliente | O caminho /product/1 não existe: a coleção é /products. O detail diz que nenhum recurso corresponde ao caminho. | Cliente |
| 2 | 400 | Erro do cliente | category foi enviado duas vezes. O detail diz que ele só pode aparecer uma vez. | Cliente |
| 3 | 415 | Erro do cliente | O corpo foi enviado como text/plain. O detail pede application/json. | Cliente |
| 4 | 422 | Erro do cliente | O JSON é válido, mas o PUT substitui o produto inteiro e o corpo só tem quantity. O detail cita o primeiro campo que falta, sku. | Cliente |
| 5 | 405 | Erro do cliente | A coleção não aceita DELETE. O cabeçalho Allow lista o que ela aceita. | Cliente |
| 6 | 401 | Erro do cliente | A requisição não tem credenciais. O cabeçalho WWW-Authenticate pede que elas sejam enviadas. | Cliente |
| 7 | 503 | Erro do servidor | O serviço está indisponível por enquanto. O cabeçalho Retry-After informa a espera: 30 segundos. | O cliente espera; quem opera o servidor investiga se continuar |

## Requisições corrigidas

As correções dos passos 1, 2 e 6 são os três últimos comandos do projeto. Todas respondem 200:

```bash
curl -i http://127.0.0.1:8080/products/1
curl -i 'http://127.0.0.1:8080/products?category=tools'
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/whoami
```

O passo 3 precisa do media type certo e de um produto completo. Ele responde 201 com Location: /products/7:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

O passo 4 tem duas correções. Para mudar só a quantidade, use PATCH. Para substituir o produto, envie PUT com todos os campos. As duas respondem 200:

```bash
curl -i -X PATCH -H 'Content-Type: application/json' -d '{"quantity":1}' http://127.0.0.1:8080/products/1
curl -i -X PUT -H 'Content-Type: application/json' -d '{"sku":"CBL-001","name":"USB-C cable 1 m","category":"cables","priceCents":1290,"quantity":1}' http://127.0.0.1:8080/products/1
```

O passo 5 não pode apagar a coleção inteira. Se o parceiro queria remover um produto, a requisição precisa do id dele. Ela responde 204, sem corpo:

```bash
curl -i -X DELETE http://127.0.0.1:8080/products/1
```

## Os cabeçalhos que decidem o próximo passo

- 401, WWW-Authenticate: lista os esquemas aceitos, Basic e Bearer. O cliente envia credenciais em um deles; repetir a mesma requisição não muda nada.
- 405, Allow: lista GET, HEAD, POST e OPTIONS. O cliente escolhe um deles ou outro recurso.
- 503, Retry-After: o cliente espera pelo menos 30 segundos e envia a mesma requisição de novo, com um limite de tentativas. A requisição não estava errada.

## Outras respostas boas

Outra correção serve, se você a rodou e ela funcionou. Reinicie o servidor antes de testar, porque POST, PUT, PATCH e DELETE mudam os dados. Toda causa deve apontar para um cabeçalho ou para o problem details, não para um palpite.

## Navegação

[Voltar ao projeto](../README.pt-BR.md)
