# HTTP Message Inspector: solução de referência

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Como usar esta página

Termine primeiro o seu exchanges.md. Esta é uma resposta completa, não a única: compare os fatos e os motivos, não as palavras.

O cabeçalho Date ficou fora dos blocos abaixo porque muda a cada execução.

## Troca 1: GET com corpo

```bash
curl -i http://127.0.0.1:8080/products/3
```

```http
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.8.0
Content-Type: application/json
Content-Length: 104
Cache-Control: no-store

{"category":"storage","id":3,"name":"Storage box small","priceCents":890,"quantity":300,"sku":"STO-001"}
```

- HTTP/1.1 200 OK: a linha de status, com a versão do protocolo, o código e o texto curto. A requisição funcionou.
- Server e Date: qual programa respondeu, e quando. Mudam de um ambiente para outro e não fazem parte do contrato.
- Content-Type: o corpo é JSON.
- Content-Length: o corpo tem 104 bytes, então o cliente sabe onde ele termina.
- Cache-Control: no-store quer dizer que nenhum cache pode guardar esta resposta.
- A linha vazia encerra os cabeçalhos. O corpo vem depois.

## Troca 2: HEAD

```bash
curl -I http://127.0.0.1:8080/products/6
```

```http
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.8.0
Content-Type: application/json
Content-Length: 96
Cache-Control: no-store
```

HEAD pede os mesmos cabeçalhos do GET, sem o corpo. Content-Length: 96 é o tamanho que o corpo do GET teria, não o tamanho do que foi enviado. Por isso o cabeçalho aparece e nada vem depois da linha vazia. Os outros cabeçalhos significam o mesmo que na troca 1.

## Troca 3: OPTIONS

```bash
curl -i -X OPTIONS http://127.0.0.1:8080/products
```

```http
HTTP/1.1 204 No Content
Server: InventoryPracticeAPI/0.8.0
Cache-Control: no-store
Allow: GET, HEAD, POST, OPTIONS
```

- 204 No Content: a requisição funcionou e não há corpo, então não há Content-Type nem Content-Length.
- Allow: os métodos que este recurso aceita. O cliente descobre que pode listar e criar aqui, mas não pode enviar DELETE para a coleção inteira.

## Troca 4: redirecionamento

```bash
curl -i http://127.0.0.1:8080/lab/status/301
```

```http
HTTP/1.1 301 Moved Permanently
Server: InventoryPracticeAPI/0.8.0
Content-Length: 0
Cache-Control: no-store
Location: /products
```

- 301 Moved Permanently: o recurso tem um novo endereço, e a mudança é permanente.
- Location: o novo endereço. Ele é relativo, então o cliente o junta ao host atual e envia uma segunda requisição para http://127.0.0.1:8080/products. O curl só faz isso com -L.
- Content-Length: 0 diz que não vem corpo.

## Troca 5: revalidação

```bash
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

```http
HTTP/1.1 304 Not Modified
Server: InventoryPracticeAPI/0.8.0
Cache-Control: public, max-age=300
ETag: "catalog-v1"
Last-Modified: Tue, 01 Dec 2026 09:00:00 GMT
```

- 304 Not Modified: a cópia que o cliente já tem ainda serve, então enviar o corpo de novo seria desperdício.
- O cabeçalho If-None-Match da requisição tornou isso possível: ele levou o ETag da cópia guardada, e o servidor encontrou o mesmo valor.
- Cache-Control: qualquer cache pode guardar a cópia e usá-la por 300 segundos sem perguntar de novo.
- ETag e Last-Modified: a versão do recurso e a data da última mudança.

## A requisição que o curl enviou

Rode curl -v http://127.0.0.1:8080/products/3 e leia as linhas que começam com o sinal de maior. A versão do curl em User-Agent será a sua.

```http
> GET /products/3 HTTP/1.1
> Host: 127.0.0.1:8080
> User-Agent: curl/8.5.0
> Accept: */*
>
```

- GET /products/3 HTTP/1.1: a linha da requisição, com o método, o caminho e a versão do protocolo.
- Host: o servidor e a porta de destino. O HTTP/1.1 exige este cabeçalho.
- User-Agent: o programa cliente e a versão dele.
- Accept: o cliente aceita qualquer media type.
- A última linha é vazia: ela encerra os cabeçalhos, e este GET não tem corpo.

## Outras respostas boas

As suas palavras são melhores do que estas. Uma boa resposta explica cada linha, diz em cada troca se vem um corpo e por quê, e liga o HEAD, o 301 e o 304 ao cabeçalho que os explica.

## Navegação

[Voltar ao projeto](../README.pt-BR.md)
