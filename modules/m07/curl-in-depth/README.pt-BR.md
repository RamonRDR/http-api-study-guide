# curl a fundo

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Combinar opções do curl para cabeçalhos, corpos, saída, verbosidade e tratamento de falhas

## Pré-requisitos

[Mapeando operações para métodos](../../m04/crud-mapping/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais e contadores ainda não usados. Coloque entre aspas as URLs com ? ou &, para o shell repassá-las sem mudanças.

## Conceitos

Até aqui as lições usaram principalmente curl -i para ver a resposta inteira. Em scripts você costuma querer outra coisa: só o corpo, só o status, um arquivo salvo, uma falha clara quando o servidor devolve erro, ou todos os detalhes quando algo dá errado. As opções do curl se combinam para fazer cada uma dessas coisas.

```text
Option                        Effect
-i                            print the status line and headers before the body
-s, -S (together: -sS)        hide the progress meter; -S still shows errors
-o file                       save the body to a file instead of printing it
-w '%{http_code}\n'           print chosen details after the transfer
--fail                        exit with code 22 on 4xx/5xx and print no error body
--json 'data'                 send JSON with Content-Type and Accept set (curl 7.82+)
-v                            show the request and response headers and connection steps
-X METHOD, -H 'Name: value'   choose the method, add a header
--max-time, --connect-timeout limit how long curl waits
```

Dois detalhes importam na automação. Por padrão o curl termina com código 0 mesmo para um 404 ou 500, porque a transferência em si funcionou; --fail transforma erros HTTP em código de saída 22 para um script poder parar. E -o, -w e -s mudam só o que o curl imprime ou salva, nunca a requisição que ele envia.

## Exemplos

Imprima só um corpo; salve um corpo e imprima o status e o tipo; falhe em um produto inexistente e mostre o código de saída; atualize com --json; e observe uma requisição em modo verbose. Estes comandos foram escritos para bash. O PowerShell 7.3 ou mais novo repassa ao curl.exe os valores entre aspas simples com as aspas duplas internas intactas; o Windows PowerShell 5.1 remove essas aspas internas, então use Git Bash ou WSL nele.

```bash
curl -s http://127.0.0.1:8080/products/1
curl -sS -o product.json -w '%{http_code} %{content_type}\n' http://127.0.0.1:8080/products/1
curl -sS --fail http://127.0.0.1:8080/products/99
echo $?
curl -s -X PATCH --json '{"quantity":30}' http://127.0.0.1:8080/products/1
curl -v http://127.0.0.1:8080/health
```

## Resultados esperados

O primeiro comando imprime só `{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"}`. O segundo imprime 200 application/json e deixa o mesmo JSON em product.json. O terceiro não imprime corpo, só a linha de erro, e echo $? mostra o código de saída:

```text
curl: (22) The requested URL returned error: 404
22
```

O PATCH imprime `{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":30,"sku":"CBL-001"}`. No modo verbose, linhas que começam com `>` são o que o curl enviou e linhas que começam com `<` são o que ele recebeu; linhas que começam com `*` (detalhes da conexão) e a versão do curl mudam de um sistema para outro:

```text
> GET /health HTTP/1.1
> Host: 127.0.0.1:8080
> User-Agent: curl/8.x.y
> Accept: */*
>
< HTTP/1.1 200 OK
< Server: InventoryPracticeAPI/0.8.0
< Date: Fri, 18 Dec 2026 12:00:00 GMT
< Content-Type: application/json
< Content-Length: 36
< Cache-Control: no-store
<
{"apiVersion":"0.8.0","status":"ok"}
```

## Erros comuns

Esperar que o curl falhe em um 404 sem --fail. Combinar --fail com -i e não entender onde foi parar o corpo do erro. Usar só -s em scripts, o que também esconde erros reais; use -sS. Deixar saídas de -v com cabeçalhos Authorization em logs compartilhados.

## Segurança

A saída verbose imprime todos os cabeçalhos da requisição, inclusive credenciais. Use à vontade neste servidor local e mascare a saída antes de compartilhar resultados de serviços reais.

## Atividade guiada

Escreva um comando de uma linha que verifique se o produto 6 existe: ele não deve imprimir nada em caso de sucesso, deve falhar com código de saída diferente de zero se o produto não existir e deve salvar o corpo em product6.json. Depois explique o que $? mostraria depois de apagar o produto e rodar o comando de novo.

## Resumo

As opções do curl controlam o que é impresso (-i, -s, -S, -o, -w, -v) e como as falhas são informadas (--fail); --json e -X moldam a requisição, e o código de saída é o que os scripts devem verificar.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Clientes HTTP do PowerShell](../powershell-clients/README.pt-BR.md)
