# urllib de Python como cliente HTTP

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Enviar solicitudes y manejar respuestas de error con urllib de Python

## Prerrequisitos

[Clientes HTTP de PowerShell](../powershell-clients/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales y contadores sin usar. Pon entre comillas las URLs con ? o &, para que el shell las pase sin cambios.

## Conceptos

La biblioteca estándar de Python puede llamar a APIs HTTP sin instalar nada: urllib.request construye y envía solicitudes, json convierte los cuerpos y urllib.error.HTTPError lleva las respuestas 4xx y 5xx. Las bibliotecas de terceros populares son más cómodas, pero urllib siempre está disponible, y por eso las propias comprobaciones de esta guía lo usan.

Tres hábitos hacen fiable a un cliente: pasar siempre un timeout, enviar Accept y Content-Type explícitamente y manejar HTTPError, que se lanza para todo 4xx y 5xx pero aún tiene el estado, las cabeceras y el cuerpo con los detalles del problema. El opener de abajo también ignora la configuración de proxy, porque un proxy no puede llegar a tu 127.0.0.1.

## Ejemplos

Guarda este programa como client.py y ejecútalo con una Practice API nueva en marcha. Lee un producto, lee uno inexistente, crea uno y lo borra de nuevo. Ejecuta los comandos de Python desde la raíz del repositorio; en Windows, escribe py si no se encuentra python.

```python
import json
from urllib.error import HTTPError
from urllib.request import ProxyHandler, Request, build_opener

BASE = "http://127.0.0.1:8080"
opener = build_opener(ProxyHandler({}))  # local practice: ignore proxy settings


def call(method, path, body=None):
    data = None if body is None else json.dumps(body).encode("utf-8")
    headers = {"Accept": "application/json"}
    if data is not None:
        headers["Content-Type"] = "application/json"
    request = Request(BASE + path, data=data, method=method, headers=headers)
    try:
        with opener.open(request, timeout=5) as response:
            raw = response.read()
            return response.status, json.loads(raw) if raw else None
    except HTTPError as error:  # 4xx and 5xx arrive as exceptions
        with error:
            return error.code, json.loads(error.read())


status, product = call("GET", "/products/1")
print(status, product["name"], product["quantity"])
status, problem = call("GET", "/products/99")
print(status, problem["detail"])
status, created = call("POST", "/products", {"sku": "TOL-003", "name": "Cable crimper",
                                             "category": "tools", "priceCents": 2990, "quantity": 25})
print(status, created["id"], created["name"])
status, _ = call("DELETE", "/products/%d" % created["id"])
print(status)
```

```bash
python client.py
```

## Resultados esperados

Cada línea muestra el estado y algunos campos:

```text
200 USB-C cable 1 m 120
404 No product has this id.
201 7 Cable crimper
204
```

El 404 no detuvo el programa: HTTPError se capturó y su cuerpo se leyó como detalles del problema. El DELETE responde 204 sin cuerpo, así que call devuelve None para él.

## Errores comunes

Olvidar el timeout, de modo que un servidor bloqueado detiene el programa para siempre. Tratar HTTPError como fatal en lugar de leer su estado y su cuerpo. Leer el cuerpo dos veces. Codificar el cuerpo como str en lugar de bytes. Dejar que un proxy del sistema intercepte solicitudes destinadas a 127.0.0.1.

## Seguridad

Mantén los tokens fuera del código fuente: léelos de variables de entorno y nunca imprimas la cabecera Authorization. Cuando pases de esta API local a servicios reales, verifica los certificados HTTPS; nunca desactives la verificación para que desaparezca un error.

## Actividad guiada

Amplía client.py con una función que liste productos con limit=2 y siga next hasta que sea null, imprimiendo cada id; luego haz que call reintente una vez tras un segundo cuando reciba 503. Prueba el reintento con /lab/flaky.

## Resumen

urllib.request, json y HTTPError bastan para un cliente JSON completo: define un timeout, envía cabeceras explícitas, captura HTTPError para 4xx y 5xx y maneja cuerpos vacíos como el del 204.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Clientes HTTP de PowerShell](../powershell-clients/README.es.md) · [Siguiente: Inspeccionar tráfico en las DevTools del navegador](../browser-devtools/README.es.md)
