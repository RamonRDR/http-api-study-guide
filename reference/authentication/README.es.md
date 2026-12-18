# Esquemas de autenticación

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar las entradas de la categoría Esquemas de autenticación por intención, sintaxis, efecto y diferencias entre clientes

## Cómo leer esta página

Cada entrada indica su intención, su sintaxis, su efecto y las diferencias entre clientes (curl, PowerShell, urllib de Python y navegadores). Los ejemplos se ejecutan en la Inventory Practice API local en 127.0.0.1, con sus datos ficticios; inicia un servidor nuevo antes de probarlos y escribe curl.exe en Windows.

## Entradas

### Basic

Intención: Enviar usuario y contraseña en cada solicitud.

Sintaxis: `Authorization: Basic bGVhcm5lcjpwcmFjdGljZS1vbmx5`

Efecto: El valor es base64 de usuario:contraseña, que es codificación, no cifrado. Úsalo solo sobre HTTPS, o en loopback para practicar.

Diferencias entre clientes: curl -u construye la cabecera; PowerShell 7 necesita -Authentication Basic con -Credential, más -AllowUnencryptedAuthentication en HTTP plano; urllib tiene HTTPBasicAuthHandler, que espera primero un desafío 401.

Ejemplo en la Practice API, estado 200:

```bash
curl -i -u learner:practice-only http://127.0.0.1:8080/lab/whoami
```

### Bearer

Intención: Enviar un token que demuestra que el cliente recibió acceso.

Sintaxis: `Authorization: Bearer practice-token-reader`

Efecto: Quien tiene el token puede usarlo, así que mantenlo fuera de URL, logs y código fuente. Los tokens deben expirar y llevar solo los scopes necesarios.

Diferencias entre clientes: curl usa -H o --oauth2-bearer; PowerShell 7 tiene -Authentication Bearer con -Token como SecureString, más -AllowUnencryptedAuthentication en HTTP plano; urllib necesita la cabecera.

Ejemplo en la Practice API, estado 200:

```bash
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/whoami
```

### API key

Intención: Identificar la aplicación que llama con una clave estática.

Sintaxis: `X-API-Key: practice-key-0001`

Efecto: Simple de usar pero de larga duración; rota las claves y envíalas en una cabecera, nunca en la query string. El nombre de la cabecera lo elige cada API.

Diferencias entre clientes: Una cabecera normal en todo cliente; los navegadores no pueden ocultarla, así que no va en código front-end.

Ejemplo en la Practice API, estado 200:

```bash
curl -i -H 'X-API-Key: practice-key-0001' http://127.0.0.1:8080/lab/whoami
```

### JWT

Intención: Llevar claims firmadas, como subject, audience y expiración, dentro de un token Bearer.

Sintaxis: `Authorization: Bearer header.payload.signature`

Efecto: El payload es solo base64url, así que cualquiera puede leerlo. El servidor debe comprobar la firma, el algoritmo, exp, iss y aud antes de confiar en él.

Diferencias entre clientes: Los clientes lo envían como cualquier token Bearer y no deben decidir el acceso a partir de sus claims; eso es tarea del servidor.

Ejemplo en la Practice API, estado 200:

```bash
curl -i -H 'Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhdWQiOiJpbnZlbnRvcnkiLCJleHAiOjQxMDI0NDQ4MDAsImlzcyI6InByYWN0aWNlLWFwaSIsInNjb3BlIjoicmVhZCIsInN1YiI6ImxlYXJuZXIifQ.qTgCauDlLfIG50-jb-UKhdrl5VZejALcF_XTWpS9vBY' http://127.0.0.1:8080/lab/jwt
```

### 401 Unauthorized

Intención: Informar que la solicitud no tiene credenciales válidas.

Sintaxis: `HTTP/1.1 401 Unauthorized`

Efecto: Significa no autenticado, pese al nombre. Llega con WWW-Authenticate; envía credenciales y vuelve a intentarlo.

Diferencias entre clientes: Los navegadores muestran un diálogo de acceso para un desafío Basic; los demás clientes solo informan el estado.

Ejemplo en la Practice API, estado 401:

```bash
curl -i http://127.0.0.1:8080/lab/whoami
```

### 403 and scopes

Intención: Informar que el cliente es conocido pero no tiene permiso para esto.

Sintaxis: `WWW-Authenticate: Bearer error="insufficient_scope", scope="admin"`

Efecto: Falló la autorización, no la autenticación: reintentar con las mismas credenciales no sirve. El token necesita un scope mayor, o la cuenta necesita otro rol.

Diferencias entre clientes: Todo cliente lo trata como error; Invoke-RestMethod lanza una excepción.

Ejemplo en la Practice API, estado 403:

```bash
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/admin
```

### One scheme per request

Intención: Enviar exactamente un tipo de credencial.

Sintaxis: `Authorization: Basic ... or X-API-Key: ..., never both`

Efecto: Dos credenciales hacen ambigua la identidad. La Practice API responde 400 en vez de adivinar cuál vale.

Diferencias entre clientes: Cuidado con clientes o proxies que añaden una cabecera propia, como un -u guardado en un archivo de configuración de curl.

Ejemplo en la Practice API, estado 400:

```bash
curl -i -u learner:practice-only -H 'X-API-Key: practice-key-0001' http://127.0.0.1:8080/lab/whoami
```

### Credentials in URLs

Intención: Reconocer credenciales puestas en una URL y moverlas a una cabecera.

Sintaxis: `http://user:password@host/ or ?token=...`

Efecto: Las URL terminan en logs, historial del navegador y cabeceras Referer, así que un secreto ahí se filtra. Usa la cabecera Authorization.

Diferencias entre clientes: curl convierte usuario:contraseña en una URL en Basic; los navegadores bloquean credenciales en muchas URL; urllib no las admite y las trata como parte del nombre del host.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Media types](../media-types/README.es.md) · [Siguiente: Directivas de caché](../caching/README.es.md)
