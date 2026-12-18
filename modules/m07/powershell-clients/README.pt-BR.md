# Clientes HTTP do PowerShell

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Enviar as mesmas requisições com Invoke-RestMethod e Invoke-WebRequest e compará-las com o curl

## Pré-requisitos

[curl a fundo](../curl-in-depth/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais e contadores ainda não usados. Coloque entre aspas as URLs com ? ou &, para o shell repassá-las sem mudanças.

## Conceitos

O PowerShell tem dois comandos HTTP nativos. O Invoke-RestMethod envia uma requisição e converte uma resposta JSON em objetos que você usa diretamente. O Invoke-WebRequest devolve a resposta inteira: StatusCode, Headers e o Content bruto. No PowerShell 7, -SkipHttpErrorCheck mantém respostas 4xx e 5xx como resultados normais em vez de erros, e -StatusCodeVariable guarda o status.

```text
Task                    curl                         PowerShell 7                        Python urllib
read JSON               curl -s URL                  Invoke-RestMethod URL               urlopen + json.loads
status and headers      curl -i URL                  Invoke-WebRequest URL               response.status, .headers
send JSON               --json 'data'                -Body (ConvertTo-Json) -ContentType Request(data=..., headers=...)
4xx/5xx                 printed (or --fail)          error, or -SkipHttpErrorCheck       HTTPError exception
```

O Windows PowerShell 5.1 é diferente: não tem essas duas opções, lança um erro para todo 4xx e 5xx e nele curl é um alias de Invoke-WebRequest, então digite curl.exe para usar o curl de verdade. As duas versões podem mandar requisições locais por um proxy configurado; acrescente -NoProxy no PowerShell 7 se um proxy atrapalhar.

## Exemplos

Estas são as versões em PowerShell 7 de três requisições. As verificações deste guia não executam PowerShell; os comandos curl abaixo enviam as mesmas requisições e são verificados.

```powershell
Invoke-RestMethod http://127.0.0.1:8080/products/1
$response = Invoke-WebRequest http://127.0.0.1:8080/products/1
$response.StatusCode
$response.Headers['Content-Type']
Invoke-RestMethod http://127.0.0.1:8080/products/99 -SkipHttpErrorCheck -StatusCodeVariable status
$status
$body = @{ sku = 'TOL-003'; name = 'Cable crimper'; category = 'tools'; priceCents = 2990; quantity = 25 } | ConvertTo-Json
Invoke-RestMethod http://127.0.0.1:8080/products -Method Post -ContentType 'application/json' -Body $body
```

```bash
curl -s http://127.0.0.1:8080/products/1
curl -i http://127.0.0.1:8080/products/99
curl -s --json '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

## Resultados esperados

O Invoke-RestMethod imprime o produto como uma lista de propriedades (category, id, name, priceCents, quantity, sku), os mesmos dados que o curl imprime como `{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"}`. O Invoke-WebRequest dá StatusCode 200 e o Content-Type application/json. O produto inexistente deixa 404 em $status em vez de lançar erro, como o curl mostra:

```text
HTTP/1.1 404 Not Found
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 90
Cache-Control: no-store

{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}
```

O POST cria o produto 7 e o imprime como propriedades; o curl mostra `{"category":"tools","id":7,"name":"Cable crimper","priceCents":2990,"quantity":25,"sku":"TOL-003"}`.

## Erros comuns

Digitar curl no Windows PowerShell 5.1 e receber o Invoke-WebRequest. Montar JSON concatenando texto em vez de usar ConvertTo-Json. Esquecer -ContentType 'application/json'. Esperar o mesmo tratamento de erros no 5.1 e no 7. Esquecer que o ConvertTo-Json para em dois níveis de aninhamento se você não passar -Depth.

## Segurança

O histórico e as transcrições do PowerShell guardam os comandos digitados; não coloque tokens reais na linha de comando. Leia-os de um cofre de segredos ou de uma variável de ambiente.

## Atividade guiada

Escreva um script em PowerShell 7 que leia o produto 1, diminua a quantidade em 5 com um PATCH e imprima a nova quantidade, e que pare com uma mensagem clara se alguma requisição não devolver 200. Se você tiver PowerShell, rode-o na sua Practice API local e compare o resultado com os mesmos passos no curl.

## Resumo

O Invoke-RestMethod devolve o JSON já convertido, o Invoke-WebRequest a resposta inteira; o PowerShell 7 acrescenta -SkipHttpErrorCheck, e curl.exe é sempre o curl de verdade no Windows.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: curl a fundo](../curl-in-depth/README.pt-BR.md) · [Próxima: urllib do Python como cliente HTTP](../python-urllib/README.pt-BR.md)
