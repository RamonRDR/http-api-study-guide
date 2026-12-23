# Paginated Sync Client: solução de referência

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Como usar esta página

Termine primeiro o seu sync.py. Esta é uma resposta completa, não a única: compare os fatos e os motivos, não as palavras.

## As páginas à mão

| Requisição | Produtos | Próxima |
| --- | --- | --- |
| /products?limit=2 | 1, 2 | next traz uma URL com um cursor |
| a URL em next | 3, 4 | next traz outra URL |
| a URL em next | 5, 6 | next é null: pare |

O cursor pertence ao servidor. Hoje ele parece um texto codificado, mas o formato pode mudar a qualquer momento, então o cliente copia a URL e nunca monta uma.

## Por que a segunda resposta do catálogo não tem corpo

A primeira resposta traz o catálogo e ETag: "catalog-v1". O cliente guarda os dois. A segunda requisição envia esse valor em If-None-Match. O servidor vê que nada mudou e responde 304 sem corpo, e o cliente continua usando a cópia que guardou.

## O script

O mesmo código está em [sync.py](sync.py):

```python
"""Reference solution: follow the product pages, then revalidate the catalog."""
import json
import sys
from urllib.error import HTTPError, URLError
from urllib.request import ProxyHandler, Request, build_opener

BASE = "http://127.0.0.1:8080"
TIMEOUT = 5  # seconds, for every request
# The server is local, so any proxy configured on this computer is ignored.
opener = build_opener(ProxyHandler({}))


def get(path, etag=None):
    """Return (status, headers, body); stop on anything but 200 or an expected 304."""
    headers = {"If-None-Match": etag} if etag else {}
    try:
        with opener.open(Request(BASE + path, headers=headers), timeout=TIMEOUT) as response:
            status, received, body = response.status, response.headers, response.read()
    except HTTPError as error:
        # urllib raises an error for 304 too, although here it is good news.
        with error:
            status, received, body = error.code, error.headers, b""
    except (URLError, TimeoutError) as error:
        sys.exit("no answer for %s: %s" % (path, error))
    if status != 200 and not (status == 304 and etag):
        sys.exit("unexpected status %d for %s" % (status, path))
    return status, received, body


def product_ids():
    """Follow next until it is null; return (number of pages, ids)."""
    pages, ids, path = 0, [], "/products?limit=2"
    while path:
        page = json.loads(get(path)[2])
        pages += 1
        ids += [item["id"] for item in page["items"]]
        path = page["next"]
    return pages, ids


def main():
    pages, ids = product_ids()
    catalog = "/lab/cache/catalog"
    _, headers, stored = get(catalog)
    status, _, body = get(catalog, headers["ETag"])
    if status == 200:
        stored = body  # it changed: replace the copy; after a 304, keep it
    print("pages: %d" % pages)
    print("products: " + ", ".join(str(number) for number in ids))
    print("catalog: " + ("not modified (304)" if status == 304 else "changed (200)"))


if __name__ == "__main__":
    main()
```

Rode na pasta do repositório, com um servidor recém-iniciado:

```bash
python projects/paginated-sync-client/solution/sync.py
```

```text
pages: 3
products: 1, 2, 3, 4, 5, 6
catalog: not modified (304)
```

## Decisões no código

- O laço termina quando next é null, então funciona com qualquer número de páginas.
- Um 304 só é aceito quando a requisição enviou um ETag. Em qualquer outro lugar ele é inesperado e encerra a execução.
- Todo erro termina com uma mensagem curta e um código de saída diferente de zero, então outro programa consegue perceber.
- Nada é impresso até todas as requisições funcionarem, então uma falha nunca deixa um relatório que parece completo.

## Outras respostas boas

Ler o cabeçalho Link em vez de next é igualmente bom. Um script sem funções também serve, se ainda seguir os links, usar timeout em toda requisição e parar em status inesperados.

## Navegação

[Voltar ao projeto](../README.pt-BR.md)
