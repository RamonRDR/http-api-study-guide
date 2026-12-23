# Paginated Sync Client: solución de referencia

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Cómo usar esta página

Termina primero tu sync.py. Esta es una respuesta completa, no la única: compara los hechos y los motivos, no las palabras.

## Las páginas a mano

| Solicitud | Productos | Siguiente |
| --- | --- | --- |
| /products?limit=2 | 1, 2 | next trae una URL con un cursor |
| la URL de next | 3, 4 | next trae otra URL |
| la URL de next | 5, 6 | next es null: detente |

El cursor pertenece al servidor. Hoy parece un texto codificado, pero su formato puede cambiar en cualquier momento, así que el cliente copia la URL y nunca construye una.

## Por qué la segunda respuesta del catálogo no tiene cuerpo

La primera respuesta trae el catálogo y ETag: "catalog-v1". El cliente guarda ambos. La segunda solicitud envía ese valor en If-None-Match. El servidor ve que nada cambió y responde 304 sin cuerpo, y el cliente sigue usando la copia que guardó.

## El script

El mismo código está en [sync.py](sync.py):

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

Ejecútalo desde la carpeta del repositorio, con un servidor recién iniciado:

```bash
python projects/paginated-sync-client/solution/sync.py
```

```text
pages: 3
products: 1, 2, 3, 4, 5, 6
catalog: not modified (304)
```

## Decisiones en el código

- El bucle termina cuando next es null, así que funciona con cualquier número de páginas.
- Un 304 se acepta solo cuando la solicitud envió un ETag. En cualquier otro lugar es inesperado y detiene la ejecución.
- Todo error termina con un mensaje corto y un código de salida distinto de cero, así que otro programa puede notarlo.
- No se imprime nada hasta que todas las solicitudes funcionan, así que un fallo nunca deja un informe que parece completo.

## Otras respuestas buenas

Leer la cabecera Link en lugar de next es igual de bueno. Un script sin funciones también sirve, si sigue los enlaces, usa un timeout en cada solicitud y se detiene ante estados inesperados.

## Navegación

[Volver al proyecto](../README.es.md)
