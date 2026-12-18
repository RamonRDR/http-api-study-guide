# JSON Web Tokens: estructura y trampas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Decodificar un JWT con seguridad y listar las verificaciones que el servidor debe hacer

## Prerrequisitos

[Bearer tokens](../bearer-tokens/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales y el límite de solicitudes sin usar. Toda credencial de este módulo es un ejemplo de práctica publicado que solo funciona en este servidor local; nunca la reutilices en otro sitio.

## Conceptos

Un JSON Web Token (JWT, RFC 7519) es un bearer token que lleva sus propios datos. Tiene tres partes en base64url separadas por puntos: una cabecera que indica el algoritmo de firma, un payload de claims y una firma sobre las dos primeras partes.

```text
header.payload.signature
header     {"alg":"HS256","typ":"JWT"}  base64url
payload    the claims: iss, aud, sub, scope, exp  base64url
signature  HMAC-SHA256(header + "." + payload, key)  base64url
```

El payload solo está codificado, no cifrado: cualquiera puede leerlo, así que no debe contener secretos. La firma permite al servidor detectar cualquier cambio. El servidor debe verificar la firma con un algoritmo que él mismo eligió y, después, las claims en las que confía: iss (quién lo emitió), aud (para quién es) y exp (cuándo caduca, en segundos desde 1970).

## Ejemplos

Envía un JWT de práctica válido, uno caducado, uno cuya cabecera dice alg none y no lleva firma, y uno cuyo payload se editó de scope read a scope admin conservando la firma antigua. Los tokens son largos; copia cada línea entera. En Windows, escribe curl.exe y usa comillas dobles en lugar de comillas simples en cada cabecera.

```bash
curl -i -H 'Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhdWQiOiJpbnZlbnRvcnkiLCJleHAiOjQxMDI0NDQ4MDAsImlzcyI6InByYWN0aWNlLWFwaSIsInNjb3BlIjoicmVhZCIsInN1YiI6ImxlYXJuZXIifQ.qTgCauDlLfIG50-jb-UKhdrl5VZejALcF_XTWpS9vBY' http://127.0.0.1:8080/lab/jwt
curl -i -H 'Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhdWQiOiJpbnZlbnRvcnkiLCJleHAiOjk0NjY4NDgwMCwiaXNzIjoicHJhY3RpY2UtYXBpIiwic2NvcGUiOiJyZWFkIiwic3ViIjoibGVhcm5lciJ9.-Yteg6YAYw-N7VdqzIwNcv_twnpIeIvLKRXAcd2801M' http://127.0.0.1:8080/lab/jwt
curl -i -H 'Authorization: Bearer eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJhdWQiOiJpbnZlbnRvcnkiLCJleHAiOjQxMDI0NDQ4MDAsImlzcyI6InByYWN0aWNlLWFwaSIsInNjb3BlIjoicmVhZCIsInN1YiI6ImxlYXJuZXIifQ.' http://127.0.0.1:8080/lab/jwt
curl -i -H 'Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhdWQiOiJpbnZlbnRvcnkiLCJleHAiOjQxMDI0NDQ4MDAsImlzcyI6InByYWN0aWNlLWFwaSIsInNjb3BlIjoiYWRtaW4iLCJzdWIiOiJsZWFybmVyIn0.qTgCauDlLfIG50-jb-UKhdrl5VZejALcF_XTWpS9vBY' http://127.0.0.1:8080/lab/jwt
```

## Resultados esperados

El token válido devuelve sus claims: `{"claims":{"aud":"inventory","exp":4102444800,"iss":"practice-api","scope":"read","sub":"learner"}}`. El token caducado, que dice exp 946684800 (el año 2000), se rechaza:

```text
HTTP/1.1 401 Unauthorized
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 88
Cache-Control: no-store
WWW-Authenticate: Bearer realm="practice-api", error="invalid_token"

{"detail":"Token has expired.","status":401,"title":"Unauthorized","type":"about:blank"}
```

El token alg none se rechaza con `{"detail":"Token algorithm must be HS256.","status":401,"title":"Unauthorized","type":"about:blank"}`, y el token editado con `{"detail":"Token signature is not valid.","status":401,"title":"Unauthorized","type":"about:blank"}`: cambiar una sola claim rompe la firma.

## Errores comunes

Confiar en el valor alg del token, lo que permite a un atacante elegir none. Leer las claims sin verificar la firma. Olvidar comprobar exp, aud o iss. Poner datos personales o secretos en el payload porque parece cifrado.

## Seguridad

La clave de firma de este servidor de práctica está publicada en su código fuente a propósito, así que estos JWT no prueban nada fuera de tu máquina. Nunca pegues un token real en un decodificador en línea: es una credencial válida hasta que caduque.

## Actividad guiada

Separa el token válido por los puntos y decodifica las dos primeras partes con una herramienta de base64url. Anota cada claim y qué comprueba el servidor en ella. Luego explica en dos frases por qué el token editado falla aunque su payload sea JSON válido.

## Resumen

Un JWT es cabecera.payload.firma en base64url. Cualquiera lee las claims; solo la firma, verificada con un algoritmo elegido por el servidor, más iss, aud y exp, lo hacen confiable.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Bearer tokens](../bearer-tokens/README.es.md) · [Siguiente: Conceptos de OAuth 2.0 y OpenID Connect](../oauth-oidc-overview/README.es.md)
