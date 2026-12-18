# Media types

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar las entradas de la categoría Media types por intención, sintaxis, efecto y diferencias entre clientes

## Cómo leer esta página

Cada entrada indica su intención, su sintaxis, su efecto y las diferencias entre clientes (curl, PowerShell, urllib de Python y navegadores). Los ejemplos se ejecutan en la Inventory Practice API local en 127.0.0.1, con sus datos ficticios; inicia un servidor nuevo antes de probarlos y escribe curl.exe en Windows.

## Entradas

### application/json

Intención: Transportar datos estructurados como texto JSON en UTF-8.

Sintaxis: `Content-Type: application/json`

Efecto: El valor por defecto para cuerpos de API. JSON no tiene parámetro charset; es UTF-8. Los números no tienen precisión fija, así que envía el dinero como céntimos enteros.

Diferencias entre clientes: curl --json pone este tipo y Accept; Invoke-RestMethod convierte objetos con ConvertTo-Json; urllib necesita json.dumps y la cabecera.

Ejemplo en la Practice API, estado 201:

```bash
curl -s --json '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### application/problem+json

Intención: Transportar un informe de error legible por máquina, definido por la RFC 9457.

Sintaxis: `Content-Type: application/problem+json`

Efecto: Un objeto JSON con type, title, status y detail. Los clientes detectan errores por este tipo en vez de interpretar texto.

Diferencias entre clientes: Invoke-RestMethod lanza una excepción en 4xx y 5xx salvo que se use -SkipHttpErrorCheck de PowerShell 7, así que lee el cuerpo desde el registro de error; curl te da el cuerpo como siempre y urllib, desde el HTTPError que lanza.

Ejemplo en la Practice API, estado 404:

```bash
curl -i http://127.0.0.1:8080/products/999
```

### application/merge-patch+json

Intención: Describir una actualización parcial como un objeto JSON que se fusiona, definido por la RFC 7396.

Sintaxis: `Content-Type: application/merge-patch+json`

Efecto: Los campos presentes reemplazan a los guardados, los ausentes se quedan, y null elimina un campo. La Practice API rechaza null en campos obligatorios con 422.

Diferencias entre clientes: Ningún cliente lo pone por ti: pásalo con -H, -ContentType o la cabecera de urllib.

Ejemplo en la Practice API, estado 200:

```bash
curl -s -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"quantity":10}' http://127.0.0.1:8080/products/2
```

### application/x-www-form-urlencoded

Intención: Enviar campos de formulario HTML como pares nombre=valor unidos por ampersand.

Sintaxis: `Content-Type: application/x-www-form-urlencoded`

Efecto: Los valores se codifican con percent-encoding y un nombre puede repetirse. Solo caben campos de texto planos; las API JSON suelen responder 415.

Diferencias entre clientes: curl -d lo usa por defecto; PowerShell lo usa para un -Body de tipo hashtable en POST; urllib lo envía cuando pasas la salida de urlencode.

Ejemplo en la Practice API, estado 200:

```bash
curl -i -d name=Cable -d qty=2 -d qty=3 http://127.0.0.1:8080/lab/echo
```

### multipart/form-data

Intención: Enviar campos de formulario y archivos en partes separadas de un cuerpo.

Sintaxis: `Content-Type: multipart/form-data; boundary=----practice`

Efecto: Una cadena boundary separa las partes, y cada parte tiene sus propias cabeceras, como el nombre y el tipo del archivo. Deja que el cliente construya el boundary.

Diferencias entre clientes: curl -F lo construye; PowerShell 7 tiene -Form; urllib no tiene constructor, así que montas las partes tú.

Ejemplo en la Practice API, estado 200:

Crea notes.txt en la carpeta actual con este contenido:

```text
Cable test notes
```

```bash
curl -i -F sku=CAB-010 -F 'upload=@notes.txt;type=text/plain' http://127.0.0.1:8080/lab/echo
```

### application/schema+json

Intención: Transportar un documento JSON Schema.

Sintaxis: `Content-Type: application/schema+json`

Efecto: Indica a las herramientas que el cuerpo es un schema, no datos. La Practice API sirve el schema de producto con este tipo y responde 406 a Accept: application/json.

Diferencias entre clientes: curl y urllib devuelven el texto, así que interprétalo con json.loads; comprueba si tu versión de PowerShell interpreta tipos +json, o usa ConvertFrom-Json.

Ejemplo en la Practice API, estado 200:

```bash
curl -i http://127.0.0.1:8080/schemas/product
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Cabeceras de respuesta](../response-headers/README.es.md) · [Siguiente: Esquemas de autenticación](../authentication/README.es.md)
