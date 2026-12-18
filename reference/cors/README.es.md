# Cabeceras CORS

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar las entradas de la categoría Cabeceras CORS por intención, sintaxis, efecto y diferencias entre clientes

## Cómo leer esta página

Cada entrada indica su intención, su sintaxis, su efecto y las diferencias entre clientes (curl, PowerShell, urllib de Python y navegadores). Los ejemplos se ejecutan en la Inventory Practice API local en 127.0.0.1, con sus datos ficticios; inicia un servidor nuevo antes de probarlos y escribe curl.exe en Windows.

## Entradas

### Origin

Intención: Indicar al servidor de qué origen de página viene una solicitud del navegador.

Sintaxis: `Origin: http://localhost:3000`

Efecto: Un origen es esquema, host y puerto. Los navegadores la ponen en solicitudes entre orígenes y los scripts no pueden cambiarla; otros clientes pueden enviar cualquier valor.

Diferencias entre clientes: Solo los navegadores aplican CORS. curl, PowerShell y urllib lo ignoran, y por eso CORS no es un control de acceso para las API.

Ejemplo en la Practice API, estado 200:

```bash
curl -i -H 'Origin: http://localhost:3000' http://127.0.0.1:8080/lab/cors
```

### Access-Control-Allow-Origin

Intención: Permitir que las páginas de un origen lean la respuesta.

Sintaxis: `Access-Control-Allow-Origin: http://localhost:3000`

Efecto: Sin ella el navegador igual envía la solicitud pero oculta la respuesta a la página. Devolver orígenes exige Vary: Origin; el valor comodín no puede usarse con credenciales.

Diferencias entre clientes: Visible en curl -i; la consola del navegador muestra un error de CORS cuando falta.

Ejemplo en la Practice API, estado 200:

```bash
curl -i -H 'Origin: http://localhost:4000' http://127.0.0.1:8080/lab/cors
```

### Preflight

Intención: Pedir permiso antes de una solicitud que no sea un GET, HEAD o POST de formulario simple.

Sintaxis: `OPTIONS /lab/cors with Origin and Access-Control-Request-Method`

Efecto: El navegador envía OPTIONS primero y solo envía la solicitud real si la respuesta permite su método y cabeceras.

Diferencias entre clientes: Los navegadores lo envían por su cuenta; con curl lo construyes a mano para ver lo que recibiría el navegador.

Ejemplo en la Practice API, estado 204:

```bash
curl -i -X OPTIONS -H 'Origin: http://localhost:3000' -H 'Access-Control-Request-Method: GET' -H 'Access-Control-Request-Headers: authorization' http://127.0.0.1:8080/lab/cors
```

### Access-Control-Allow-Methods

Intención: Enumerar los métodos que puede usar una página de otro origen.

Sintaxis: `Access-Control-Allow-Methods: GET`

Efecto: Responde a Access-Control-Request-Method en un preflight. La Practice API omite las cabeceras CORS cuando el método no está permitido, y el navegador lo bloquea.

Diferencias entre clientes: Solo los navegadores actúan sobre ella.

Ejemplo en la Practice API, estado 204:

```bash
curl -i -X OPTIONS -H 'Origin: http://localhost:3000' -H 'Access-Control-Request-Method: DELETE' http://127.0.0.1:8080/lab/cors
```

### Access-Control-Allow-Headers

Intención: Enumerar las cabeceras de solicitud que puede enviar una página de otro origen.

Sintaxis: `Access-Control-Allow-Headers: Authorization`

Efecto: Responde a Access-Control-Request-Headers. Cabeceras como Authorization o un Content-Type JSON siempre la necesitan.

Diferencias entre clientes: Solo los navegadores actúan sobre ella.

Ejemplo en la Practice API, estado 204:

```bash
curl -i -X OPTIONS -H 'Origin: http://localhost:3000' -H 'Access-Control-Request-Method: GET' -H 'Access-Control-Request-Headers: authorization' http://127.0.0.1:8080/lab/cors
```

### Access-Control-Max-Age

Intención: Permitir que el navegador reutilice la respuesta de un preflight durante unos segundos.

Sintaxis: `Access-Control-Max-Age: 600`

Efecto: Ahorra un viaje extra por solicitud. Los navegadores limitan el valor; los basados en Chromium, a dos horas.

Diferencias entre clientes: Solo los navegadores actúan sobre ella.

Ejemplo en la Practice API, estado 204:

```bash
curl -i -X OPTIONS -H 'Origin: http://localhost:3000' -H 'Access-Control-Request-Method: GET' -H 'Access-Control-Request-Headers: authorization' http://127.0.0.1:8080/lab/cors
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Directivas de caché](../caching/README.es.md) · [Siguiente: Opciones de curl](../curl-options/README.es.md)
