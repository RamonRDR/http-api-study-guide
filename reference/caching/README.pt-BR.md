# Diretivas de cache

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar as entradas da categoria Diretivas de cache por intenção, sintaxe, efeito e diferenças entre clientes

## Como ler esta página

Cada entrada traz a intenção, a sintaxe, o efeito e as diferenças entre clientes (curl, PowerShell, urllib do Python e navegadores). Os exemplos rodam na Inventory Practice API local em 127.0.0.1, com seus dados fictícios; inicie um servidor novo antes de testá-los e digite curl.exe no Windows.

## Entradas

### max-age

Intenção: Dizer por quantos segundos uma resposta guardada continua fresca.

Sintaxe: `Cache-Control: public, max-age=300`

Efeito: Enquanto fresca, um cache pode responder sem consultar o servidor. Depois disso a cópia fica obsoleta e precisa ser revalidada.

Diferenças entre clientes: Navegadores e CDNs o aplicam; curl, PowerShell e urllib não mantêm cache, então sempre vão ao servidor.

Exemplo na Practice API, status 200:

```bash
curl -i http://127.0.0.1:8080/lab/cache/catalog
```

### public and private

Intenção: Escolher quem pode guardar uma resposta: qualquer cache, ou só o navegador do próprio usuário.

Sintaxe: `Cache-Control: private, no-cache`

Efeito: private mantém dados pessoais fora de caches compartilhados, como proxies e CDNs. public permite cache compartilhado mesmo quando a requisição foi autenticada.

Diferenças entre clientes: Só caches agem sobre ele; clientes de linha de comando o mostram, mas não guardam nada.

Exemplo na Practice API, status 200:

```bash
curl -i http://127.0.0.1:8080/lab/cache/profile
```

### no-cache

Intenção: Permitir guardar, mas exigir revalidação antes de cada reuso.

Sintaxe: `Cache-Control: no-cache`

Efeito: Apesar do nome, não proíbe o cache. Junto com um ETag, o reuso custa uma ida e volta com 304 em vez de um corpo inteiro.

Diferenças entre clientes: Navegadores revalidam a cada uso; curl -H 'Cache-Control: no-cache' só pede aos intermediários que façam o mesmo.

Exemplo na Practice API, status 200:

```bash
curl -i http://127.0.0.1:8080/lab/settings
```

### no-store

Intenção: Proibir qualquer cache de guardar a resposta.

Sintaxe: `Cache-Control: no-store`

Efeito: A escolha certa para dados sensíveis ou que mudam sempre. Toda resposta de produto da Practice API o envia.

Diferenças entre clientes: Navegadores não guardam cópia, na maioria dos casos nem para o botão voltar; clientes de linha de comando não são afetados.

Exemplo na Practice API, status 200:

```bash
curl -i http://127.0.0.1:8080/products/1
```

### Revalidation with ETag

Intenção: Conferir se uma cópia guardada ainda está atual pelo seu ETag.

Sintaxe: `If-None-Match: "catalog-v1"`

Efeito: Uma resposta 304 não tem corpo e atualiza os cabeçalhos guardados; um 200 envia a nova versão e um novo ETag.

Diferenças entre clientes: Navegadores fazem isso automaticamente; scripts guardam o ETag e o enviam, e reutilizam a cópia no 304.

Exemplo na Practice API, status 304:

```bash
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

### Revalidation with dates

Intenção: Conferir se uma cópia guardada mudou desde a data Last-Modified.

Sintaxe: `If-Modified-Since: Tue, 01 Dec 2026 09:00:00 GMT`

Efeito: Funciona com precisão de um segundo e só para GET e HEAD. Quando um ETag também é enviado, o servidor usa o ETag.

Diferenças entre clientes: Envie a data exata que o servidor deu, no formato IMF-fixdate; o curl -z pode montá-la a partir da data de um arquivo local.

Exemplo na Practice API, status 304:

```bash
curl -i -H 'If-Modified-Since: Tue, 01 Dec 2026 09:00:00 GMT' http://127.0.0.1:8080/lab/cache/catalog
```

### s-maxage

Intenção: Dar aos caches compartilhados um tempo de frescor diferente do dos navegadores.

Sintaxe: `Cache-Control: public, max-age=60, s-maxage=600`

Efeito: Proxies e CDNs usam s-maxage e ignoram max-age; navegadores ignoram s-maxage. A Practice API não o envia.

Diferenças entre clientes: Importa só atrás de um cache compartilhado; nenhum cliente de linha de comando o aplica.

### Invalidation

Intenção: Saber quando um cache descarta uma cópia guardada.

Sintaxe: `PUT, PATCH, POST or DELETE on a cached URL`

Efeito: Uma requisição insegura bem-sucedida que passa por um cache invalida a resposta guardada daquela URL, mas não a de outras URLs que mostram os mesmos dados.

Diferenças entre clientes: Navegadores fazem isso no próprio cache; caches compartilhados podem precisar de uma limpeza explícita.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Esquemas de autenticação](../authentication/README.pt-BR.md) · [Próxima: Cabeçalhos CORS](../cors/README.pt-BR.md)
