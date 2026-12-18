# Media types

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar as entradas da categoria Media types por intenção, sintaxe, efeito e diferenças entre clientes

## Como ler esta página

Cada entrada traz a intenção, a sintaxe, o efeito e as diferenças entre clientes (curl, PowerShell, urllib do Python e navegadores). Os exemplos rodam na Inventory Practice API local em 127.0.0.1, com seus dados fictícios; inicie um servidor novo antes de testá-los e digite curl.exe no Windows.

## Entradas

### application/json

Intenção: Transportar dados estruturados como texto JSON em UTF-8.

Sintaxe: `Content-Type: application/json`

Efeito: O padrão para corpos de API. JSON não tem parâmetro charset; é UTF-8. Números não têm precisão fixa, então envie dinheiro como centavos inteiros.

Diferenças entre clientes: O curl --json define este tipo e o Accept; o Invoke-RestMethod converte objetos com ConvertTo-Json; o urllib precisa de json.dumps e do cabeçalho.

Exemplo na Practice API, status 201:

```bash
curl -s --json '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### application/problem+json

Intenção: Transportar um relatório de erro legível por máquina, definido pela RFC 9457.

Sintaxe: `Content-Type: application/problem+json`

Efeito: Um objeto JSON com type, title, status e detail. Clientes detectam erros por este tipo em vez de interpretar texto.

Diferenças entre clientes: O Invoke-RestMethod lança exceção em 4xx e 5xx, a menos que se use -SkipHttpErrorCheck do PowerShell 7, então leia o corpo a partir do registro de erro; o curl entrega o corpo normalmente e o urllib, a partir do HTTPError que lança.

Exemplo na Practice API, status 404:

```bash
curl -i http://127.0.0.1:8080/products/999
```

### application/merge-patch+json

Intenção: Descrever uma atualização parcial como um objeto JSON a mesclar, definido pela RFC 7396.

Sintaxe: `Content-Type: application/merge-patch+json`

Efeito: Campos presentes substituem os guardados, campos ausentes ficam, e null remove um campo. A Practice API rejeita null em campos obrigatórios com 422.

Diferenças entre clientes: Nenhum cliente o define por você: passe-o com -H, -ContentType ou no cabeçalho do urllib.

Exemplo na Practice API, status 200:

```bash
curl -s -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"quantity":10}' http://127.0.0.1:8080/products/2
```

### application/x-www-form-urlencoded

Intenção: Enviar campos de formulário HTML como pares nome=valor unidos por e comercial.

Sintaxe: `Content-Type: application/x-www-form-urlencoded`

Efeito: Valores são codificados com percent-encoding e um nome pode se repetir. Só cabem campos de texto planos; APIs JSON costumam responder 415.

Diferenças entre clientes: O curl -d o usa por padrão; o PowerShell o usa para um -Body em hashtable no POST; o urllib o envia quando você passa a saída de urlencode.

Exemplo na Practice API, status 200:

```bash
curl -i -d name=Cable -d qty=2 -d qty=3 http://127.0.0.1:8080/lab/echo
```

### multipart/form-data

Intenção: Enviar campos de formulário e arquivos em partes separadas de um corpo.

Sintaxe: `Content-Type: multipart/form-data; boundary=----practice`

Efeito: Uma string boundary separa as partes, e cada parte tem seus próprios cabeçalhos, como nome e tipo do arquivo. Deixe o cliente montar o boundary.

Diferenças entre clientes: O curl -F o monta; o PowerShell 7 tem -Form; o urllib não tem montador, então você monta as partes.

Exemplo na Practice API, status 200:

Crie notes.txt na pasta atual com este conteúdo:

```text
Cable test notes
```

```bash
curl -i -F sku=CAB-010 -F 'upload=@notes.txt;type=text/plain' http://127.0.0.1:8080/lab/echo
```

### application/schema+json

Intenção: Transportar um documento JSON Schema.

Sintaxe: `Content-Type: application/schema+json`

Efeito: Diz às ferramentas que o corpo é um schema, não dados. A Practice API serve o schema de produto com este tipo e responde 406 a Accept: application/json.

Diferenças entre clientes: curl e urllib devolvem o texto, então interprete-o com json.loads; confira se sua versão do PowerShell interpreta tipos +json, ou use ConvertFrom-Json.

Exemplo na Practice API, status 200:

```bash
curl -i http://127.0.0.1:8080/schemas/product
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Cabeçalhos de resposta](../response-headers/README.pt-BR.md) · [Próxima: Esquemas de autenticação](../authentication/README.pt-BR.md)
