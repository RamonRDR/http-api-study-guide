# Clientes HTTP de PowerShell

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Enviar las mismas solicitudes con Invoke-RestMethod e Invoke-WebRequest y compararlas con curl

## Prerrequisitos

[curl a fondo](../curl-in-depth/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales y contadores sin usar. Pon entre comillas las URLs con ? o &, para que el shell las pase sin cambios.

## Conceptos

PowerShell tiene dos comandos HTTP integrados. Invoke-RestMethod envía una solicitud y convierte una respuesta JSON en objetos que puedes usar directamente. Invoke-WebRequest devuelve la respuesta completa: StatusCode, Headers y el Content en bruto. En PowerShell 7, -SkipHttpErrorCheck mantiene las respuestas 4xx y 5xx como resultados normales en lugar de errores, y -StatusCodeVariable guarda el estado.

```text
Task                    curl                         PowerShell 7                        Python urllib
read JSON               curl -s URL                  Invoke-RestMethod URL               urlopen + json.loads
status and headers      curl -i URL                  Invoke-WebRequest URL               response.status, .headers
send JSON               --json 'data'                -Body (ConvertTo-Json) -ContentType Request(data=..., headers=...)
4xx/5xx                 printed (or --fail)          error, or -SkipHttpErrorCheck       HTTPError exception
```

Windows PowerShell 5.1 es distinto: no tiene esas dos opciones, lanza un error para todo 4xx y 5xx y en él curl es un alias de Invoke-WebRequest, así que escribe curl.exe para usar el curl real. Ambas versiones pueden enviar solicitudes locales por un proxy configurado; añade -NoProxy en PowerShell 7 si un proxy molesta.

## Ejemplos

Estas son las versiones en PowerShell 7 de tres solicitudes. Las comprobaciones de esta guía no ejecutan PowerShell; los comandos curl de abajo envían las mismas solicitudes y sí se comprueban.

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

Invoke-RestMethod imprime el producto como una lista de propiedades (category, id, name, priceCents, quantity, sku), los mismos datos que curl imprime como `{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"}`. Invoke-WebRequest da StatusCode 200 y el Content-Type application/json. El producto inexistente deja 404 en $status en lugar de lanzar un error, como muestra curl:

```text
HTTP/1.1 404 Not Found
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 90
Cache-Control: no-store

{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}
```

El POST crea el producto 7 y lo imprime como propiedades; curl muestra `{"category":"tools","id":7,"name":"Cable crimper","priceCents":2990,"quantity":25,"sku":"TOL-003"}`.

## Errores comunes

Escribir curl en Windows PowerShell 5.1 y obtener Invoke-WebRequest. Construir JSON concatenando texto en lugar de usar ConvertTo-Json. Olvidar -ContentType 'application/json'. Esperar el mismo manejo de errores en 5.1 y en 7. Olvidar que ConvertTo-Json se detiene en dos niveles de anidamiento si no pasas -Depth.

## Seguridad

El historial y las transcripciones de PowerShell guardan los comandos que escribes; no pongas tokens reales en la línea de comandos. Léelos de un almacén de secretos o de una variable de entorno.

## Actividad guiada

Escribe un script de PowerShell 7 que lea el producto 1, reduzca su cantidad en 5 con un PATCH e imprima la nueva cantidad, y que se detenga con un mensaje claro si alguna solicitud no devuelve 200. Si tienes PowerShell, ejecútalo contra tu Practice API local y compara el resultado con los mismos pasos en curl.

## Resumen

Invoke-RestMethod devuelve el JSON ya convertido, Invoke-WebRequest la respuesta completa; PowerShell 7 añade -SkipHttpErrorCheck, y curl.exe es siempre el curl real en Windows.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: curl a fondo](../curl-in-depth/README.es.md) · [Siguiente: urllib de Python como cliente HTTP](../python-urllib/README.es.md)
