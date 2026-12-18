# Formulários e uploads multipart

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Enviar formulários URL-encoded e uploads multipart com curl

## Pré-requisitos

[Content types e negociação](../content-negotiation/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais. O recurso /lab/echo existe só para prática: ele informa como o servidor interpretou o corpo enviado e não muda nada.

## Conceitos

Formulários HTML enviam application/x-www-form-urlencoded por padrão: pares nome=valor unidos por &, com caracteres reservados e fora do ASCII em percent-encoding. Um nome pode se repetir, então os servidores leem cada campo como uma lista. O curl -d envia esse tipo e une vários valores -d com &; o --data-urlencode codifica o valor para você.

O multipart/form-data envia cada campo como uma parte separada com cabeçalhos próprios, separadas por uma string de fronteira (boundary) escolhida pelo cliente; é o tipo para upload de arquivos. O curl -F monta esse corpo: nome=valor para texto, nome=@arquivo para um arquivo e ;type= para definir o media type do arquivo.

Um endpoint de API aceita apenas os tipos que documenta: o recurso de produtos lê JSON, então um corpo de formulário recebe 415.

## Exemplos

Ecoe um formulário com campo repetido, um campo codificado e um upload multipart, depois envie um formulário ao recurso de produtos. O arquivo notes.txt contém a linha Cable test notes.

```bash
curl -i -d 'name=Cable' -d 'qty=2' -d 'qty=3' http://127.0.0.1:8080/lab/echo
curl -i --data-urlencode 'name=Cabo de força' http://127.0.0.1:8080/lab/echo
curl -i -F 'sku=CAB-010' -F 'upload=@notes.txt;type=text/plain' http://127.0.0.1:8080/lab/echo
curl -i -d 'sku=TOL-003' http://127.0.0.1:8080/products
```

No Windows, digite curl.exe, por exemplo:

```powershell
curl.exe -i -F "sku=CAB-010" -F "upload=@notes.txt;type=text/plain" http://127.0.0.1:8080/lab/echo
```

## Resultados esperados

O primeiro formulário devolve `{"fields":{"name":["Cable"],"qty":["2","3"]},"mediaType":"application/x-www-form-urlencoded"}`, e o campo codificado devolve `{"fields":{"name":["Cabo de força"]},"mediaType":"application/x-www-form-urlencoded"}`. O upload devolve:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 153
Cache-Control: no-store

{"fields":{"sku":["CAB-010"]},"files":[{"contentType":"text/plain","field":"upload","filename":"notes.txt","size":17}],"mediaType":"multipart/form-data"}
```

O eco não informa length para formulários: versões do curl codificam espaços e escolhem fronteiras de jeitos diferentes, então a contagem de bytes varia. O formulário enviado a /products devolve 415 com `{"detail":"Send the body as application/json.","status":415,"title":"Unsupported Media Type","type":"about:blank"}`.

## Erros comuns

Montar corpos de formulário à mão sem codificar. Esquecer que um campo pode se repetir. Definir Content-Type: multipart/form-data por conta própria sem boundary. Enviar arquivos para um endpoint que espera JSON.

## Segurança

Envie apenas arquivos fictícios para endpoints de prática. Endpoints reais de upload precisam limitar tamanho e tipo e nunca confiar no nome de arquivo enviado pelo cliente.

## Atividade guiada

Envie a /lab/echo uma requisição multipart com dois campos de texto e dois arquivos e confira a ordem dos arquivos. Depois envie os mesmos campos de texto como formulário URL-encoded e compare os relatórios.

## Resumo

Formulários são pares nome=valor URL-encoded; uploads usam partes multipart separadas por uma boundary, e o curl monta os dois com -d e -F.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Content types e negociação](../content-negotiation/README.pt-BR.md) · [Próxima: Descrevendo dados com JSON Schema](../json-schema/README.pt-BR.md)
