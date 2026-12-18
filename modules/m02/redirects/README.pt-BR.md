# 3xx Redirecionamento

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Seguir redirecionamentos com segurança e diferenciar 301, 302, 303, 307, 308 e 304

## Pré-requisitos

[2xx Sucesso](../success-codes/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais. O recurso /lab/status existe só para prática: ele responde com o código de status do caminho.

## Conceitos

Uma resposta 3xx diz ao cliente para procurar em outro lugar; o cabeçalho Location traz a nova URL, que pode ser relativa, como /products aqui. 301 Moved Permanently e 308 Permanent Redirect dizem que a mudança é permanente; 302 Found e 307 Temporary Redirect dizem que é temporária; 303 See Other manda o cliente a outro recurso com GET, normalmente depois de um POST.

307 e 308 exigem que o cliente repita o mesmo método e corpo; com 301 e 302, muitos clientes transformam POST em GET. 304 Not Modified é diferente: responde a uma requisição condicional e diz ao cliente para reaproveitar sua cópia em cache, como mostra o módulo de cache.

O curl não segue redirecionamentos a menos que você acrescente -L. Seguir às cegas é arriscado: um redirecionamento pode enviar credenciais ou um corpo para outro host, e laços precisam de limite.

## Exemplos

Inspecione um redirecionamento, siga-o e inspecione um temporário (curl.exe no Windows):

```bash
curl -i http://127.0.0.1:8080/lab/status/301
curl -L http://127.0.0.1:8080/lab/status/301
curl -i http://127.0.0.1:8080/lab/status/307
```

## Resultados esperados

A primeira requisição mostra o próprio redirecionamento:

```text
HTTP/1.1 301 Moved Permanently
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Length: 0
Cache-Control: no-store
Location: /products
```

Com -L, o curl pede /products e imprime a lista de produtos, que começa com:

```text
{"count":6,"items":[{"category":"cables","id":1,"name":"USB-C cable 1 m",...]}
```

A resposta 307 é igual, exceto pela linha de status, HTTP/1.1 307 Temporary Redirect.

## Erros comuns

Esperar que o curl siga redirecionamentos por padrão. Atualizar favoritos ou URLs guardadas depois de um redirecionamento temporário. Usar 302 quando o método precisa ser mantido: use 307. Seguir redirecionamentos para outro host enviando um cabeçalho Authorization.

## Segurança

Aqui todo Location aponta de volta para 127.0.0.1. Com serviços reais, confira para onde um redirecionamento leva antes de segui-lo com credenciais; o curl descarta o Authorization quando o host muda, a menos que você peça outra coisa.

## Atividade guiada

Peça /lab/status/303 com -i e depois com -L, e explique o que um navegador faria depois de enviar um formulário que recebe 303. Depois liste quais entre 301, 302, 303, 307 e 308 um cliente pode guardar como permanentes.

## Resumo

Respostas 3xx apontam para outro lugar pelo Location; 301 e 308 são permanentes, 302 e 307 temporários, 303 troca para GET e o curl só segue com -L.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: 2xx Sucesso](../success-codes/README.pt-BR.md) · [Próxima: 4xx Erros do cliente](../client-errors/README.pt-BR.md)
