# Conceptos de OAuth 2.0 y OpenID Connect

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar los principales flujos de OAuth 2.0, los scopes y el papel de OpenID Connect

## Prerrequisitos

[JSON Web Tokens: estructura y trampas](../jwt/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales y el límite de solicitudes sin usar. Toda credencial de este módulo es un ejemplo de práctica publicado que solo funciona en este servidor local; nunca la reutilices en otro sitio.

## Conceptos

OAuth 2.0 permite que una app cliente obtenga acceso limitado a una API en nombre de una persona sin ver nunca su contraseña. La persona inicia sesión en un servidor de autorización, acepta los alcances pedidos y el cliente recibe un access token que la API, el servidor de recursos, acepta.

```text
Role                  In a typical web login
resource owner        the person who owns the data
client                the app that wants access
authorization server  issues tokens after the person agrees
resource server       the API that accepts the access token
```

Las apps web y móviles usan el flujo authorization code con PKCE: el navegador trae de vuelta un código de un solo uso, y el cliente lo canjea por tokens junto con una prueba que creó al principio. Las tareas entre servidores, sin persona implicada, usan el flujo client credentials. OpenID Connect añade un ID token, un JWT que dice al cliente quién inició sesión; el access token es para la API, el ID token es para el cliente.

Los alcances limitan lo que puede hacer un token. La API comprueba el alcance de cada solicitud: un token de lectura no puede borrar.

## Ejemplos

Esta API de práctica no tiene servidor de autorización, así que trae tokens fijos en su lugar. Compara un token sin el alcance admin, uno con él y las claims dentro de un JWT de práctica. En Windows, escribe curl.exe y usa comillas dobles en lugar de comillas simples en cada cabecera.

```bash
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/admin
curl -i -H 'Authorization: Bearer practice-token-admin' http://127.0.0.1:8080/lab/admin
curl -i -H 'Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhdWQiOiJpbnZlbnRvcnkiLCJleHAiOjQxMDI0NDQ4MDAsImlzcyI6InByYWN0aWNlLWFwaSIsInNjb3BlIjoicmVhZCIsInN1YiI6ImxlYXJuZXIifQ.qTgCauDlLfIG50-jb-UKhdrl5VZejALcF_XTWpS9vBY' http://127.0.0.1:8080/lab/jwt
```

## Resultados esperados

El token de lectura recibe 403 y el desafío indica el alcance que le falta:

```text
HTTP/1.1 403 Forbidden
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 113
Cache-Control: no-store
WWW-Authenticate: Bearer realm="practice-api", error="insufficient_scope", scope="admin"

{"detail":"This credential does not have the admin scope.","status":403,"title":"Forbidden","type":"about:blank"}
```

El token de administrador devuelve `{"scheme":"Bearer","scopes":["read","admin"],"subject":"admin"}`, y el JWT muestra las claims que un servidor de autorización pondría en un access token: `{"claims":{"aud":"inventory","exp":4102444800,"iss":"practice-api","scope":"read","sub":"learner"}}`.

## Errores comunes

Usar un ID token para llamar a una API. Pedir todos los alcances por si acaso. Usar el flujo implicit o el password grant en apps nuevas. Construir tu propio servidor de autorización en lugar de usar uno revisado.

## Seguridad

Los flujos OAuth reales implican redirecciones, secretos de cliente y pantallas de consentimiento en proveedores reales; esta guía no llama a ninguno. Practica los flujos solo con cuentas y aplicaciones de prueba que un proveedor crea para desarrolladores.

## Actividad guiada

Dibuja el flujo authorization code con PKCE para una app móvil de inventario como una lista numerada de solicitudes, indicando el rol que envía y el que recibe cada una. Luego enumera los alcances que la app debe pedir para mostrar el stock y nada más.

## Resumen

OAuth 2.0 emite access tokens con alcance a las apps cliente sin compartir contraseñas; usa authorization code con PKCE para apps y client credentials para tareas. OpenID Connect añade un ID token que dice quién inició sesión.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: JSON Web Tokens: estructura y trampas](../jwt/README.es.md) · [Siguiente: HTTPS y certificados](../https-tls/README.es.md)
