# Autenticación frente a autorización

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Distinguir autenticación de autorización y 401 de 403

## Prerrequisitos

[Mapear operaciones a métodos](../../m04/crud-mapping/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales y el límite de solicitudes sin usar. Toda credencial de este módulo es un ejemplo de práctica publicado que solo funciona en este servidor local; nunca la reutilices en otro sitio.

## Conceptos

La autenticación responde quién llama. La autorización responde qué puede hacer ese llamador. Son comprobaciones separadas: una solicitud puede estar perfectamente autenticada y aun así no estar permitida.

HTTP informa cada una con un estado distinto. 401 Unauthorized significa que el servidor no pudo autenticar la solicitud: faltan credenciales o no son válidas. Llega con una cabecera WWW-Authenticate que indica los esquemas aceptados. 403 Forbidden significa que el servidor sabe quién eres y aun así rechaza la acción; enviar las mismas credenciales otra vez no sirve.

```text
Situation                                   Status
no credentials, or credentials not valid     401 Unauthorized + WWW-Authenticate
valid credentials, action not allowed        403 Forbidden
valid credentials, resource hidden from you  404 Not Found (does not reveal it exists)
```

## Ejemplos

Llama a un recurso protegido sin credenciales, luego con un token de lectura, y después prueba el recurso de administración con el token de lectura y con el de administrador. En Windows, escribe curl.exe y usa comillas dobles en lugar de comillas simples en cada cabecera.

```bash
curl -i http://127.0.0.1:8080/lab/whoami
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/whoami
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/admin
curl -i -H 'Authorization: Bearer practice-token-admin' http://127.0.0.1:8080/lab/admin
```

## Resultados esperados

Sin credenciales, el servidor desafía al cliente:

```text
HTTP/1.1 401 Unauthorized
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 108
Cache-Control: no-store
WWW-Authenticate: Basic realm="practice-api", Bearer realm="practice-api"

{"detail":"Send credentials to use this resource.","status":401,"title":"Unauthorized","type":"about:blank"}
```

El token de lectura se autentica y devuelve `{"scheme":"Bearer","scopes":["read"],"subject":"reader"}`. El mismo token en el recurso de administración recibe 403, con un desafío que indica el alcance que falta:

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

El token de administrador devuelve `{"scheme":"Bearer","scopes":["read","admin"],"subject":"admin"}`.

## Errores comunes

Devolver 403 cuando faltan credenciales, o 401 cuando el llamador es conocido pero no tiene permiso. Tratar un inicio de sesión válido como permiso para todo. Comprobar la autorización solo en la interfaz en lugar de en el servidor en cada solicitud.

## Seguridad

Estos tokens son ejemplos de práctica impresos en esta guía; cualquiera puede leerlos, así que no protegen nada. Los tokens reales son secretos: mantenlos fuera del código, los logs, las capturas de pantalla y las URLs.

## Actividad guiada

Para cada una de las cuatro respuestas anteriores, escribe una frase que diga si la autenticación pasó, si la autorización pasó y qué estado lo demuestra. Luego decide qué estado debería devolver una API bancaria cuando un cliente conocido pide la cuenta de otro cliente, y justifícalo.

## Resumen

La autenticación identifica al llamador; la autorización decide qué puede hacer. 401 con WWW-Authenticate significa no autenticado; 403 significa autenticado pero sin permiso.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Autenticación Basic y API keys](../basic-and-api-keys/README.es.md)
