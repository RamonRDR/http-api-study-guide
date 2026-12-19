# Cross-Origin Resource Sharing (CORS)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ler requisições de preflight e cabeçalhos CORS e explicar o que o CORS não protege

## Pré-requisitos

[HTTPS e certificados](../https-tls/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais e o limite de requisições ainda não usado. Toda credencial deste módulo é um exemplo de prática publicado, que só funciona neste servidor local; nunca a reutilize em outro lugar.

## Conceitos

Navegadores aplicam a política de mesma origem: um script em uma origem (esquema, host e porta) não consegue ler respostas de outra origem, a menos que ela permita. O Cross-Origin Resource Sharing (CORS) é a forma como um servidor dá essa permissão, com cabeçalhos de resposta.

```text
Browser page at http://localhost:3000 calls http://127.0.0.1:8080
simple GET      -> sent with Origin; the browser reads the answer only
                   if Access-Control-Allow-Origin allows that origin
non-simple      -> preflight OPTIONS with Access-Control-Request-Method
                   and Access-Control-Request-Headers first
```

Em um GET simples, o navegador envia a requisição com um cabeçalho Origin e só mostra a resposta ao script se Access-Control-Allow-Origin indicar essa origem. Uma requisição que não é simples, como um PUT ou DELETE, um POST com corpo JSON ou qualquer requisição com um cabeçalho como Authorization, dispara antes uma requisição preflight OPTIONS; a requisição real só segue se a resposta do preflight permitir o método e os cabeçalhos. Vary: Origin avisa os caches que a resposta depende do cabeçalho Origin.

Quem aplica o CORS são os navegadores, não os servidores: curl, scripts e outros servidores o ignoram. Ele protege usuários de um navegador e não substitui a autenticação.

## Exemplos

O curl não envia Origin sozinho, então acrescente-o com -H para ver o que um navegador receberia: uma origem permitida, outra origem, um preflight permitido e um preflight para um método que o servidor não permite. No Windows, digite curl.exe e use aspas duplas em vez de aspas simples em cada cabeçalho.

```bash
curl -i -H 'Origin: http://localhost:3000' http://127.0.0.1:8080/lab/cors
curl -i -H 'Origin: http://localhost:4000' http://127.0.0.1:8080/lab/cors
curl -i -X OPTIONS -H 'Origin: http://localhost:3000' -H 'Access-Control-Request-Method: GET' -H 'Access-Control-Request-Headers: authorization' http://127.0.0.1:8080/lab/cors
curl -i -X OPTIONS -H 'Origin: http://localhost:3000' -H 'Access-Control-Request-Method: DELETE' http://127.0.0.1:8080/lab/cors
```

## Resultados esperados

A origem permitida recebe o cabeçalho de permissão:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 37
Cache-Control: no-store
Vary: Origin
Access-Control-Allow-Origin: http://localhost:3000

{"message":"CORS practice resource."}
```

A outra origem recebe o mesmo corpo, `{"message":"CORS practice resource."}`, mas sem Access-Control-Allow-Origin, então um navegador o esconderia do script. O preflight permitido responde:

```text
HTTP/1.1 204 No Content
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Cache-Control: no-store
Allow: GET, HEAD, OPTIONS
Vary: Origin
Access-Control-Allow-Methods: GET
Access-Control-Allow-Headers: Authorization
Access-Control-Max-Age: 600
Access-Control-Allow-Origin: http://localhost:3000
```

O preflight de DELETE devolve 204 só com Allow e Vary: sem permissão CORS, então um navegador nunca enviaria o DELETE.

## Erros comuns

Responder Access-Control-Allow-Origin: * em recursos que usam cookies ou credenciais. Devolver qualquer valor de Origin sem verificá-lo. Achar que o CORS bloqueia o curl ou servidores de atacantes. Esquecer Vary: Origin quando a resposta depende da origem.

## Segurança

Uma política de CORS aberta demais deixa qualquer site ler respostas com as credenciais do navegador dos seus usuários. Mantenha uma lista explícita de origens confiáveis e teste-a com as origens em que você não confia, como acima.

## Atividade guiada

Um front-end em http://localhost:3000 precisa chamar GET /lab/cors com um cabeçalho Authorization. Escreva a requisição preflight que o navegador envia e os cabeçalhos que a resposta deve ter; depois confira com o resultado do terceiro comando. Explique o que muda se a página for para http://localhost:4000.

## Resumo

O CORS permite que um servidor autorize origens específicas de navegador a ler suas respostas; preflights verificam métodos e cabeçalhos antes. Os navegadores o aplicam, então ele complementa a autenticação, sem substituí-la.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: HTTPS e certificados](../https-tls/README.pt-BR.md) · [Próxima: Riscos comuns de segurança em APIs](../api-security-risks/README.pt-BR.md)
