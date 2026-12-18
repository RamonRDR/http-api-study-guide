# Opciones de curl

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar las entradas de la categoría Opciones de curl por intención, sintaxis, efecto y diferencias entre clientes

## Cómo leer esta página

Cada entrada indica su intención, su sintaxis, su efecto y las diferencias entre clientes (curl, PowerShell, urllib de Python y navegadores). Los ejemplos se ejecutan en la Inventory Practice API local en 127.0.0.1, con sus datos ficticios; inicia un servidor nuevo antes de probarlos y escribe curl.exe en Windows.

## Entradas

### -i

Intención: Mostrar la línea de estado y las cabeceras de la respuesta antes del cuerpo.

Sintaxis: `curl -i URL`

Efecto: La forma más rápida de ver el estado, Content-Type y las cabeceras de caché. Usa -I para enviar HEAD y recibir solo cabeceras.

Diferencias entre clientes: PowerShell muestra cabeceras con Invoke-WebRequest; urllib expone response.status y response.headers.

Ejemplo en la Practice API, estado 200:

```bash
curl -i http://127.0.0.1:8080/products/4
```

### -v

Intención: Mostrar la conexión, la solicitud enviada y la respuesta recibida.

Sintaxis: `curl -v URL`

Efecto: Las líneas marcadas con signo mayor se enviaron, con signo menor se recibieron, y con asterisco son notas de curl. Imprime las cabeceras Authorization, así que ocúltalas antes de compartir.

Diferencias entre clientes: PowerShell tiene -Verbose con menos detalle; urllib puede imprimir el intercambio con el nivel de debug de http.client.

Ejemplo en la Practice API, estado 200:

```bash
curl -v http://127.0.0.1:8080/health
```

### -X

Intención: Definir el método de la solicitud.

Sintaxis: `curl -X DELETE URL`

Efecto: Solo cambia la palabra del método; no añade cuerpo. -d ya implica POST, así que -X POST con -d es redundante.

Diferencias entre clientes: PowerShell usa -Method; urllib usa Request(method=...).

Ejemplo en la Practice API, estado 204:

```bash
curl -i -X DELETE http://127.0.0.1:8080/products/6
```

### -H

Intención: Añadir o reemplazar una cabecera de la solicitud.

Sintaxis: `curl -H 'Name: value' URL`

Efecto: Repítelo para varias cabeceras. Pon la cabecera entera entre comillas para que el shell conserve espacios y comillas dentro del valor.

Diferencias entre clientes: PowerShell usa una hashtable en -Headers; urllib usa Request(headers=...).

Ejemplo en la Practice API, estado 200:

```bash
curl -i -H 'Accept: application/json' http://127.0.0.1:8080/products/1
```

### -d

Intención: Enviar un cuerpo de solicitud; el método pasa a ser POST.

Sintaxis: `curl -d 'name=value' URL`

Efecto: Envía codificación de formulario salvo que indiques Content-Type. -d quita los saltos de línea de archivos leídos con @; usa --data-binary para mantener los bytes exactos.

Diferencias entre clientes: PowerShell usa -Body; urllib usa data= con bytes.

Ejemplo en la Practice API, estado 415:

```bash
curl -i -d sku=TOL-003 http://127.0.0.1:8080/products
```

### --json

Intención: Enviar un cuerpo JSON con las cabeceras Content-Type y Accept de JSON.

Sintaxis: `curl --json '{...}' URL`

Efecto: Un atajo para -d con dos opciones -H; disponible desde curl 7.82. Combínalo con -X PATCH o -X PUT para otros métodos.

Diferencias entre clientes: PowerShell necesita -ContentType 'application/json'; urllib necesita las dos cabeceras a mano.

Ejemplo en la Practice API, estado 200:

```bash
curl -s -X PATCH --json '{"quantity":30}' http://127.0.0.1:8080/products/1
```

### -G

Intención: Mover los valores de -d y --data-urlencode a la query string de un GET.

Sintaxis: `curl -G --data-urlencode 'q=box large' URL`

Efecto: --data-urlencode hace el percent-encoding del valor por ti, así que espacios y acentos quedan seguros.

Diferencias entre clientes: PowerShell codifica una hashtable en -Body en la query en un GET; urllib usa urllib.parse.urlencode.

Ejemplo en la Practice API, estado 200:

```bash
curl -G --data-urlencode 'q=box large' http://127.0.0.1:8080/products
```

### -F

Intención: Enviar un cuerpo multipart/form-data con campos y archivos.

Sintaxis: `curl -F 'field=value' -F 'file=@notes.txt;type=text/plain' URL`

Efecto: @ lee un archivo en una parte y ;type define su media type. Usa --form-string para valores que puedan empezar con @ o signo menor.

Diferencias entre clientes: PowerShell 7 usa -Form; urllib no tiene constructor de multipart.

Ejemplo en la Practice API, estado 200:

Crea notes.txt en la carpeta actual con este contenido:

```text
Cable test notes
```

```bash
curl -i -F sku=CAB-010 -F 'upload=@notes.txt;type=text/plain' http://127.0.0.1:8080/lab/echo
```

### -u

Intención: Enviar credenciales Basic.

Sintaxis: `curl -u user:password URL`

Efecto: Omite :contraseña y curl la pide, lo que la mantiene fuera del historial del shell. El valor es solo base64, así que usa HTTPS fuera del loopback.

Diferencias entre clientes: PowerShell 7 usa -Authentication Basic con -Credential, más -AllowUnencryptedAuthentication en HTTP plano; urllib usa HTTPBasicAuthHandler.

Ejemplo en la Practice API, estado 200:

```bash
curl -i -u learner:practice-only http://127.0.0.1:8080/lab/whoami
```

### -L

Intención: Seguir redirecciones.

Sintaxis: `curl -L URL`

Efecto: Sin -L, curl imprime el 3xx y se detiene. curl cambia POST por GET tras 301, 302 y 303 como los navegadores, y mantiene el método tras 307 y 308.

Diferencias entre clientes: PowerShell sigue por defecto, y -MaximumRedirection 0 lo desactiva; urllib sigue por defecto solo en GET y HEAD, convierte un POST en GET de 301 a 303 y lanza HTTPError en las demás escrituras redirigidas.

Ejemplo en la Practice API, estado 200:

```bash
curl -L http://127.0.0.1:8080/lab/status/301
```

### --max-time

Intención: Detener toda la transferencia después de unos segundos.

Sintaxis: `curl --max-time 5 URL`

Efecto: Cuando se alcanza el límite curl sale con código 28 y sin estado HTTP. --connect-timeout limita solo la fase de conexión.

Diferencias entre clientes: PowerShell usa -TimeoutSec; urllib usa urlopen(timeout=...), que se aplica por operación de socket, no a toda la transferencia.

Ejemplo en la Practice API, estado 200:

```bash
curl -i --max-time 5 'http://127.0.0.1:8080/lab/slow?delayMs=2500'
```

### -o and -w

Intención: Guardar el cuerpo en un archivo e imprimir detalles elegidos, como el código de estado.

Sintaxis: `curl -sS -o file -w '%{http_code}' URL`

Efecto: Útil para scripts: -s oculta el progreso, -S sigue mostrando errores, y --fail hace que 4xx y 5xx salgan con código 22.

Diferencias entre clientes: PowerShell usa -OutFile y el StatusCode de Invoke-WebRequest; urllib escribe response.read() en un archivo.

Ejemplo en la Practice API, estado 200:

```bash
curl -sS -o product.json -w '%{http_code} %{content_type}\n' http://127.0.0.1:8080/products/1
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Cabeceras CORS](../cors/README.es.md) · [Siguiente: URLs y parámetros de query](../urls-and-queries/README.es.md)
