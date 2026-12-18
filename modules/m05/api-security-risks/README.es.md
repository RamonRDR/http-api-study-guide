# Riesgos comunes de seguridad en APIs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reconocer autorización de objetos rota, exposición excesiva de datos y riesgos de inyección en una API

## Prerrequisitos

[Cross-Origin Resource Sharing (CORS)](../cors/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales y el límite de solicitudes sin usar. Toda credencial de este módulo es un ejemplo de práctica publicado que solo funciona en este servidor local; nunca la reutilices en otro sitio.

## Conceptos

La mayoría de las brechas en APIs vienen de una lista corta de errores, recogida en el OWASP API Security Top 10. La más común es la autorización rota a nivel de objeto: la API comprueba que quien llama ha iniciado sesión, pero no que el objeto pedido le pertenezca.

```text
Risk                                    Example in an inventory API
broken object level authorization        reading /orders/42 of another customer
broken authentication                    tokens that never expire, weak passwords
excessive data exposure                  returning internal cost fields to everyone
missing rate limits                      unlimited login attempts
broken function level authorization      a reader calling an admin endpoint
injection                                building SQL from the sort parameter
security misconfiguration                verbose stack traces, CORS allowing any origin
```

Las defensas son sobre todo decisiones de diseño: comprobar la autorización de cada objeto y cada función en el servidor; devolver solo los campos que cada llamador necesita; validar y usar listas permitidas para toda entrada, incluidos los nombres de ordenación y filtro; limitar la tasa y el tamaño de las solicitudes; y responder los errores sin detalles internos, como hacen los problem details.

## Ejemplos

Mira cómo responde la Practice API a cuatro solicitudes arriesgadas: una clave de API de solo lectura en el recurso de administración, un producto inexistente, un método no admitido y un token con un carácter de más. En Windows, escribe curl.exe y usa comillas dobles en lugar de comillas simples en cada cabecera.

```bash
curl -i -H 'X-API-Key: practice-key-0001' http://127.0.0.1:8080/lab/admin
curl -i http://127.0.0.1:8080/products/99
curl -i -X DELETE http://127.0.0.1:8080/lab/whoami
curl -i -H 'Authorization: Bearer practice-token-readerx' http://127.0.0.1:8080/lab/whoami
```

## Resultados esperados

La clave de API está autenticada pero sin permiso, así que la respuesta es 403 sin desafío Bearer:

```text
HTTP/1.1 403 Forbidden
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 113
Cache-Control: no-store

{"detail":"This credential does not have the admin scope.","status":403,"title":"Forbidden","type":"about:blank"}
```

El producto inexistente devuelve `{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}`, el DELETE recibe 405 con Allow, y el token alterado recibe 401 con error="invalid_token". Ninguno de los errores revela trazas de pila, rutas de archivo ni qué parte del token estaba mal.

## Errores comunes

Confiar en ids enviados por el cliente sin comprobar el propietario. Devolver filas completas de la base de datos y filtrarlas en el cliente. Construir consultas a partir de nombres de parámetros. Mensajes de error detallados que ayudan a los atacantes. Comprobaciones de seguridad solo en el front-end.

## Seguridad

Prueba estos riesgos solo en sistemas que sean tuyos o que tengas permiso explícito para probar, como este servidor local. Sondear otras APIs sin permiso es ilegal en muchos países, incluso con buenas intenciones.

## Actividad guiada

Elige tres riesgos de la tabla y, para cada uno, escribe una solicitud contra una API ficticia de pedidos que lo expondría y la respuesta que daría en su lugar una API segura. Usa estados y problem details de los módulos anteriores.

## Resumen

Comprueba la autorización por objeto y por función, expón solo los campos necesarios, usa listas permitidas en las entradas, limita la tasa y mantén genéricos los detalles de error; el OWASP API Security Top 10 recoge lo que más falla.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Cross-Origin Resource Sharing (CORS)](../cors/README.es.md) · [Siguiente: Rate limiting y protección contra abusos](../rate-limiting/README.es.md)
