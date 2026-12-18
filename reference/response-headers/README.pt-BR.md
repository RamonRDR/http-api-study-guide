# Cabeçalhos de resposta

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar as entradas da categoria Cabeçalhos de resposta por intenção, sintaxe, efeito e diferenças entre clientes

## Como ler esta página

Cada entrada traz a intenção, a sintaxe, o efeito e as diferenças entre clientes (curl, PowerShell, urllib do Python e navegadores). Os exemplos rodam na Inventory Practice API local em 127.0.0.1, com seus dados fictícios; inicie um servidor novo antes de testá-los e digite curl.exe no Windows.

## Entradas

### Content-Type

Intenção: Declarar o media type do corpo da resposta.

Sintaxe: `Content-Type: application/problem+json`

Efeito: Diz ao cliente como interpretar o corpo; confira-o antes de interpretar. Os erros da Practice API sempre usam application/problem+json.

Diferenças entre clientes: O Invoke-RestMethod interpreta JSON e XML automaticamente a partir dele; curl e urllib entregam bytes crus; navegadores exibem ou baixam com base nele.

Exemplo na Practice API, status 404:

```bash
curl -i http://127.0.0.1:8080/products/99
```

### Content-Length

Intenção: Informar o tamanho do corpo da resposta em bytes.

Sintaxe: `Content-Length: 96`

Efeito: Ausente quando o corpo vem em chunks. Em uma resposta HEAD ele informa o tamanho que o corpo do GET teria.

Diferenças entre clientes: Clientes o usam para ler o corpo e mostrar progresso; o urllib o expõe em response.headers, o PowerShell nos cabeçalhos da resposta.

Exemplo na Practice API, status 200:

```bash
curl -I http://127.0.0.1:8080/products/6
```

### Location

Intenção: Apontar para outra URL: o recurso criado depois de um 201, ou o destino de um redirecionamento.

Sintaxe: `Location: /products`

Efeito: Pode ser relativo à URL da requisição. Com 307 e 308 o cliente precisa repetir o mesmo método e corpo na nova URL.

Diferenças entre clientes: O curl só o segue com -L; PowerShell e navegadores seguem redirecionamentos automaticamente; o urllib faz isso só em GET e HEAD, transforma um POST em GET de 301 a 303 e lança HTTPError nas demais escritas redirecionadas. Nenhum cliente segue o Location de um 201.

Exemplo na Practice API, status 307:

```bash
curl -i http://127.0.0.1:8080/lab/status/307
```

### Allow

Intenção: Listar os métodos que o recurso suporta.

Sintaxe: `Allow: GET, HEAD, POST, OPTIONS`

Efeito: Obrigatório com 405 Method Not Allowed e devolvido pelo OPTIONS, para que os clientes corrijam o método.

Diferenças entre clientes: Apenas informativo: nenhum cliente troca o método por você.

Exemplo na Practice API, status 405:

```bash
curl -i -X DELETE http://127.0.0.1:8080/products
```

### ETag

Intenção: Fornecer um validador opaco da versão atual da representação.

Sintaxe: `ETag: "catalog-v1"`

Efeito: Clientes o devolvem no If-None-Match para revalidar um cache ou no If-Match para proteger uma atualização. Um prefixo W/ marca um validador fraco.

Diferenças entre clientes: Navegadores o guardam e reenviam automaticamente; curl, PowerShell e urllib deixam isso com você. Mantenha as aspas, elas fazem parte do valor.

Exemplo na Practice API, status 200:

```bash
curl -i http://127.0.0.1:8080/lab/cache/catalog
```

### Last-Modified

Intenção: Informar a data da última mudança da representação.

Sintaxe: `Last-Modified: Tue, 01 Dec 2026 09:00:00 GMT`

Efeito: Um validador mais fraco que o ETag, com precisão de um segundo; clientes o devolvem no If-Modified-Since. O ETag prevalece quando os dois são enviados.

Diferenças entre clientes: Navegadores o usam automaticamente; outros clientes precisam que você copie a data exata.

Exemplo na Practice API, status 304:

```bash
curl -i -H 'If-Modified-Since: Tue, 01 Dec 2026 09:00:00 GMT' http://127.0.0.1:8080/lab/cache/catalog
```

### Retry-After

Intenção: Dizer quanto esperar antes de tentar de novo, em segundos ou como data.

Sintaxe: `Retry-After: 1`

Efeito: Enviado com 429, 503 e alguns redirecionamentos. Respeite-o e limite-o; tentar antes só aumenta a carga.

Diferenças entre clientes: O curl --retry o respeita; o PowerShell 7 tem -MaximumRetryCount e -RetryIntervalSec; o urllib deixa a espera para o seu código.

Exemplo na Practice API, status 503:

```bash
curl -i http://127.0.0.1:8080/lab/flaky
```

### WWW-Authenticate

Intenção: Descrever como se autenticar, enviado com 401 e às vezes com 403.

Sintaxe: `WWW-Authenticate: Bearer realm="practice-api", error="invalid_token"`

Efeito: Lista os esquemas aceitos e, no Bearer, um erro como invalid_token ou insufficient_scope com o scope necessário.

Diferenças entre clientes: Navegadores pedem login em desafios Basic; o curl pode respondê-los com --anyauth; PowerShell e urllib só informam o erro, a menos que haja um handler de autenticação.

Exemplo na Practice API, status 401:

```bash
curl -i -H 'Authorization: Bearer practice-token-unknown' http://127.0.0.1:8080/lab/whoami
```

### Vary

Intenção: Listar os cabeçalhos da requisição que mudaram a resposta.

Sintaxe: `Vary: Accept-Encoding`

Efeito: Caches precisam guardar uma cópia por valor desses cabeçalhos, para que um corpo gzip nunca seja servido a um cliente que não o lê.

Diferenças entre clientes: Importa para navegadores, proxies e CDNs; clientes de linha de comando sem cache o ignoram.

Exemplo na Practice API, status 200:

```bash
curl -i --compressed http://127.0.0.1:8080/lab/report
```

### Link

Intenção: Apontar para recursos relacionados, como a próxima página.

Sintaxe: `Link: </products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19>; rel="next"`

Efeito: O parâmetro rel nomeia a relação. Siga a URL como veio; nunca monte o próximo cursor por conta própria.

Diferenças entre clientes: O PowerShell 7 pode seguir o rel next com -FollowRelLink; curl e urllib deixam a leitura com você.

Exemplo na Practice API, status 200:

```bash
curl -i 'http://127.0.0.1:8080/products?limit=2'
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Cabeçalhos de requisição](../request-headers/README.pt-BR.md) · [Próxima: Media types](../media-types/README.pt-BR.md)
