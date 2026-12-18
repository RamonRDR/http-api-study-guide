# curl a fondo

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Combinar opciones de curl para cabeceras, cuerpos, salida, verbosidad y manejo de fallas

## Prerrequisitos

[Mapear operaciones a métodos](../../m04/crud-mapping/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales y contadores sin usar. Pon entre comillas las URLs con ? o &, para que el shell las pase sin cambios.

## Conceptos

Hasta ahora las lecciones usaron sobre todo curl -i para ver la respuesta completa. En scripts normalmente quieres otra cosa: solo el cuerpo, solo el estado, un archivo guardado, un fallo claro cuando el servidor devuelve un error, o todos los detalles cuando algo va mal. Las opciones de curl se combinan para hacer cada una de estas cosas.

```text
Option                        Effect
-i                            print the status line and headers before the body
-s, -S (together: -sS)        hide the progress meter; -S still shows errors
-o file                       save the body to a file instead of printing it
-w '%{http_code}\n'           print chosen details after the transfer
--fail                        exit with code 22 on 4xx/5xx and print no error body
--json 'data'                 send JSON with Content-Type and Accept set (curl 7.82+)
-v                            show the request and response headers and connection steps
-X METHOD, -H 'Name: value'   choose the method, add a header
--max-time, --connect-timeout limit how long curl waits
```

Dos detalles importan en la automatización. Por defecto curl termina con código 0 incluso ante un 404 o un 500, porque la transferencia en sí funcionó; --fail convierte los errores HTTP en el código de salida 22 para que un script pueda detenerse. Y -o, -w y -s solo cambian lo que curl imprime o guarda, nunca la solicitud que envía.

## Ejemplos

Imprime solo un cuerpo; guarda un cuerpo e imprime su estado y su tipo; falla con un producto inexistente y muestra el código de salida; actualiza con --json; y observa una solicitud en modo verbose. Estos comandos están escritos para bash. PowerShell 7.3 o posterior pasa a curl.exe los valores entre comillas simples con sus comillas dobles internas intactas; Windows PowerShell 5.1 elimina esas comillas internas, así que usa Git Bash o WSL en él.

```bash
curl -s http://127.0.0.1:8080/products/1
curl -sS -o product.json -w '%{http_code} %{content_type}\n' http://127.0.0.1:8080/products/1
curl -sS --fail http://127.0.0.1:8080/products/99
echo $?
curl -s -X PATCH --json '{"quantity":30}' http://127.0.0.1:8080/products/1
curl -v http://127.0.0.1:8080/health
```

## Resultados esperados

El primer comando imprime solo `{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"}`. El segundo imprime 200 application/json y deja el mismo JSON en product.json. El tercero no imprime cuerpo, solo la línea de error, y echo $? muestra el código de salida:

```text
curl: (22) The requested URL returned error: 404
22
```

El PATCH imprime `{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":30,"sku":"CBL-001"}`. En modo verbose, las líneas que empiezan con `>` son lo que curl envió y las que empiezan con `<` son lo que recibió; las líneas que empiezan con `*` (detalles de la conexión) y la versión de curl cambian de un sistema a otro:

```text
> GET /health HTTP/1.1
> Host: 127.0.0.1:8080
> User-Agent: curl/8.x.y
> Accept: */*
>
< HTTP/1.1 200 OK
< Server: InventoryPracticeAPI/0.8.0
< Date: Fri, 18 Dec 2026 12:00:00 GMT
< Content-Type: application/json
< Content-Length: 36
< Cache-Control: no-store
<
{"apiVersion":"0.8.0","status":"ok"}
```

## Errores comunes

Esperar que curl falle ante un 404 sin --fail. Combinar --fail con -i y no saber dónde fue el cuerpo del error. Usar solo -s en scripts, lo que también oculta errores reales; usa -sS. Dejar salidas de -v con cabeceras Authorization en logs compartidos.

## Seguridad

La salida verbose imprime todas las cabeceras de la solicitud, incluidas las credenciales. Úsala libremente en este servidor local y oculta los datos antes de compartir resultados de servicios reales.

## Actividad guiada

Escribe un comando de una línea que compruebe si el producto 6 existe: no debe imprimir nada si tiene éxito, debe fallar con un código de salida distinto de cero si no existe y debe guardar el cuerpo en product6.json. Luego explica qué mostraría $? después de borrar el producto y ejecutarlo otra vez.

## Resumen

Las opciones de curl controlan lo que se imprime (-i, -s, -S, -o, -w, -v) y cómo se informan los fallos (--fail); --json y -X dan forma a la solicitud, y el código de salida es lo que deben comprobar los scripts.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Clientes HTTP de PowerShell](../powershell-clients/README.es.md)
