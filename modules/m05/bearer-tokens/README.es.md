# Bearer tokens

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Enviar un bearer token y manejar tokens ausentes, inválidos y expirados

## Prerrequisitos

[Autenticación Basic y API keys](../basic-and-api-keys/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales y el límite de solicitudes sin usar. Toda credencial de este módulo es un ejemplo de práctica publicado que solo funciona en este servidor local; nunca la reutilices en otro sitio.

## Conceptos

Un bearer token se envía como Authorization: Bearer seguido del token (RFC 6750). Quien tiene, o porta, el token puede usarlo: el servidor no pide nada más. Por eso los bearer tokens suelen durar poco y los emite un inicio de sesión o un servidor de autorización, en lugar de escribirlos las personas.

Cuando falta el bearer token, el servidor responde 401 con un desafío Bearer. Cuando está presente pero no es válido, ha caducado o se revocó, el desafío añade error="invalid_token"; cuando es válido pero le falta un permiso, el servidor responde 403 con error="insufficient_scope". Los clientes pueden leer esos valores para decidir si vuelven a iniciar sesión o se detienen.

## Ejemplos

Envía un token conocido, un token desconocido, ningún token y, por último, lee un producto, que no necesita credenciales. En Windows, escribe curl.exe y usa comillas dobles en lugar de comillas simples en cada cabecera.

```bash
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/whoami
curl -i -H 'Authorization: Bearer practice-token-unknown' http://127.0.0.1:8080/lab/whoami
curl -i http://127.0.0.1:8080/lab/whoami
curl -i http://127.0.0.1:8080/products/1
```

## Resultados esperados

El token conocido devuelve `{"scheme":"Bearer","scopes":["read"],"subject":"reader"}`. El token desconocido se rechaza con un desafío invalid_token:

```text
HTTP/1.1 401 Unauthorized
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 94
Cache-Control: no-store
WWW-Authenticate: Bearer realm="practice-api", error="invalid_token"

{"detail":"This token is not valid.","status":401,"title":"Unauthorized","type":"about:blank"}
```

Sin token, el desafío lista Basic y Bearer y no lleva error. La lectura del producto funciona sin credenciales: en esta API de práctica solo están protegidos los recursos de laboratorio.

## Errores comunes

Enviar el token en la URL, donde los proxies y los logs lo guardan. Guardar tokens donde otros scripts o páginas pueden leerlos. Repetir un 401 invalid_token con el mismo token en lugar de obtener uno nuevo. Usar tokens que nunca caducan.

## Seguridad

Trata todo bearer token real como una contraseña de vida corta: envíalo solo por HTTPS, nunca lo imprimas en logs y revócalo cuando pueda haberse filtrado. Los tokens de aquí son cadenas fijas de práctica que solo funcionan en tu servidor local.

## Actividad guiada

Escribe la secuencia de solicitudes que debe hacer un cliente cuando una llamada devuelve 401 con error="invalid_token": qué hacer con el token antiguo, cómo obtener uno nuevo y cuándo rendirse. Luego explica por qué un bearer token en la URL es más arriesgado que en una cabecera.

## Resumen

Un bearer token en la cabecera Authorization da acceso a quien lo tenga. 401 con error="invalid_token" significa obtener un token nuevo; 403 con error="insufficient_scope" significa que este token no tiene permiso.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Autenticación Basic y API keys](../basic-and-api-keys/README.es.md) · [Siguiente: JSON Web Tokens: estructura y trampas](../jwt/README.es.md)
