# URLs e parâmetros de query

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar as entradas da categoria URLs e parâmetros de query por intenção, sintaxe, efeito e diferenças entre clientes

## Como ler esta página

Cada entrada traz a intenção, a sintaxe, o efeito e as diferenças entre clientes (curl, PowerShell, urllib do Python e navegadores). Os exemplos rodam na Inventory Practice API local em 127.0.0.1, com seus dados fictícios; inicie um servidor novo antes de testá-los e digite curl.exe no Windows.

## Entradas

### Scheme, host and port

Intenção: Ler as partes de uma URL que escolhem o servidor.

Sintaxe: `http://127.0.0.1:8080/health`

Efeito: O esquema escolhe o protocolo e a porta padrão (80 para http, 443 para https). 127.0.0.1 é loopback, então a requisição nunca sai da máquina.

Diferenças entre clientes: Todos os clientes interpretam URLs da mesma forma; coloque URLs entre aspas no shell para que ? e & não sejam interpretados.

Exemplo na Practice API, status 200:

```bash
curl -i http://127.0.0.1:8080/health
```

### Path

Intenção: Nomear o recurso no servidor.

Sintaxe: `/products/3`

Efeito: Paths diferenciam maiúsculas e são exatos: /products/ com barra final e /product/3 são recursos diferentes, e a Practice API responde 404 aos dois.

Diferenças entre clientes: Clientes enviam o path como foi escrito; alguns frameworks acrescentam ou removem a barra final com um redirecionamento.

Exemplo na Practice API, status 404:

```bash
curl -i http://127.0.0.1:8080/products/
```

### Query string

Intenção: Passar filtros e opções como pares nome=valor depois de ?.

Sintaxe: `?category=storage&sort=name`

Efeito: Os pares são unidos por &. Cada API decide quais nomes aceita; a Practice API responde 400 a valores desconhecidos.

Diferenças entre clientes: O curl -G a monta a partir de valores -d; o PowerShell a partir de uma hashtable em -Body no GET; o urllib a partir de urlencode.

Exemplo na Practice API, status 200:

```bash
curl 'http://127.0.0.1:8080/products?category=storage'
```

### Percent-encoding

Intenção: Escrever caracteres reservados ou não ASCII com segurança em uma URL.

Sintaxe: `?q=box%20large`

Efeito: Cada byte vira % e dois dígitos hexadecimais; usa-se UTF-8 para texto não ASCII. Um espaço, & ou # crus mudariam o sentido da URL.

Diferenças entre clientes: O curl --data-urlencode e o urllib.parse.quote codificam por você; um + significa espaço só na codificação de formulário.

Exemplo na Practice API, status 200:

```bash
curl 'http://127.0.0.1:8080/products?q=box%20large'
```

### Repeated parameters

Intenção: Saber que o mesmo nome pode aparecer mais de uma vez.

Sintaxe: `?category=tools&category=cables`

Efeito: Não há significado padrão: algumas APIs pegam o primeiro, o último ou todos os valores. A Practice API recusa repetições com 400.

Diferenças entre clientes: O urllib.parse.parse_qs devolve listas; leia a documentação da API antes de depender de repetições.

Exemplo na Practice API, status 400:

```bash
curl -i 'http://127.0.0.1:8080/products?category=tools&category=cables'
```

### Pagination parameters

Intenção: Pedir uma página de uma coleção por vez.

Sintaxe: `?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19`

Efeito: O limit define o tamanho da página dentro do máximo da API; o cursor continua de onde a última página parou. Trate o cursor como opaco.

Diferenças entre clientes: Pegue a próxima URL do cabeçalho Link ou do corpo; não mude os outros filtros entre páginas.

Exemplo na Practice API, status 200:

```bash
curl -i 'http://127.0.0.1:8080/products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19'
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Opções do curl](../curl-options/README.pt-BR.md) · [Próxima: Formatos de erro e problem details](../problem-details/README.pt-BR.md)
