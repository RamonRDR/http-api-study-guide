# Autenticación Basic y API keys

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Enviar credenciales Basic y API keys y explicar sus riesgos

## Prerrequisitos

[Autenticación frente a autorización](../authn-vs-authz/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales y el límite de solicitudes sin usar. Toda credencial de este módulo es un ejemplo de práctica publicado que solo funciona en este servidor local; nunca la reutilices en otro sitio.

## Conceptos

La autenticación Basic envía usuario y contraseña en la cabecera Authorization como Basic seguido del base64 de usuario:contraseña. Base64 es una codificación, no un cifrado: cualquiera que vea la cabecera puede decodificarla, así que Basic solo es aceptable sobre HTTPS, y la contraseña viaja en cada solicitud.

Una clave de API es una cadena larga y aleatoria que identifica a un programa que llama. Esta API la lee de la cabecera X-API-Key. Las claves son sencillas para scripts entre servidores, pero normalmente no tienen caducidad ni identidad de usuario, así que deben guardarse como contraseñas, rotarse y limitarse a lo que el script necesita.

```text
Credential        Sent as                                   Typical use
user and password Authorization: Basic base64(user:password) simple internal tools, over HTTPS only
API key           X-API-Key: key (a custom header)          server-to-server scripts
bearer token      Authorization: Bearer token               users and apps, short-lived tokens
```

## Ejemplos

curl construye la cabecera Basic por ti con -u usuario:contraseña; el segundo comando envía la misma cabecera a mano. Luego prueba una contraseña incorrecta, la clave de API, una clave desconocida y dos credenciales a la vez. En Windows, escribe curl.exe y usa comillas dobles en lugar de comillas simples en cada cabecera.

```bash
curl -i -u learner:practice-only http://127.0.0.1:8080/lab/whoami
curl -i -H 'Authorization: Basic bGVhcm5lcjpwcmFjdGljZS1vbmx5' http://127.0.0.1:8080/lab/whoami
curl -i -u learner:wrong-password http://127.0.0.1:8080/lab/whoami
curl -i -H 'X-API-Key: practice-key-0001' http://127.0.0.1:8080/lab/whoami
curl -i -H 'X-API-Key: practice-key-9999' http://127.0.0.1:8080/lab/whoami
curl -i -u learner:practice-only -H 'X-API-Key: practice-key-0001' http://127.0.0.1:8080/lab/whoami
```

## Resultados esperados

Los dos primeros comandos envían solicitudes idénticas y ambos devuelven `{"scheme":"Basic","scopes":["read"],"subject":"learner"}`. La contraseña incorrecta se rechaza con un desafío Basic:

```text
HTTP/1.1 401 Unauthorized
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 105
Cache-Control: no-store
WWW-Authenticate: Basic realm="practice-api"

{"detail":"User name or password is not valid.","status":401,"title":"Unauthorized","type":"about:blank"}
```

La clave de API devuelve `{"scheme":"ApiKey","scopes":["read"],"subject":"inventory-script"}`, la clave desconocida recibe 401, y enviar una clave junto con una contraseña recibe 400 con `{"detail":"Send exactly one credential.","status":400,"title":"Bad Request","type":"about:blank"}`: el servidor no adivinará qué credencial querías usar.

## Errores comunes

Creer que base64 oculta la contraseña. Poner claves de API en la query string, donde acaban en logs y en el historial del navegador. Hacer commit de claves en un repositorio. Aceptar varias credenciales en una solicitud y elegir una en silencio.

## Seguridad

Sobre HTTP sin cifrar, las credenciales Basic y las claves de API pueden leerse por cualquiera en el camino de red; este servidor local es el único lugar donde eso es inofensivo. Las claves reales van en variables de entorno o en un gestor de secretos, nunca en scripts compartidos.

## Actividad guiada

Decodifica el valor bGVhcm5lcjpwcmFjdGljZS1vbmx5 con cualquier herramienta de base64 y explica qué aprendería un atacante de una cabecera Basic capturada. Luego escribe tres reglas para guardar y rotar la clave de API de un script nocturno de exportación del inventario.

## Resumen

Basic envía el base64 de usuario:contraseña y exige HTTPS; una clave de API identifica a un programa y debe guardarse y rotarse como una contraseña. Envía exactamente una credencial por solicitud.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Autenticación frente a autorización](../authn-vs-authz/README.es.md) · [Siguiente: Bearer tokens](../bearer-tokens/README.es.md)
