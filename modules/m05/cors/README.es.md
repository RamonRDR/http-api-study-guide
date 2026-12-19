# Cross-Origin Resource Sharing (CORS)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Leer solicitudes de preflight y cabeceras CORS y explicar lo que CORS no protege

## Prerrequisitos

[HTTPS y certificados](../https-tls/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales y el límite de solicitudes sin usar. Toda credencial de este módulo es un ejemplo de práctica publicado que solo funciona en este servidor local; nunca la reutilices en otro sitio.

## Conceptos

Los navegadores aplican la política del mismo origen: un script en un origen (esquema, host y puerto) no puede leer respuestas de otro origen salvo que este lo permita. Cross-Origin Resource Sharing (CORS) es la forma en que un servidor da ese permiso, con cabeceras de respuesta.

```text
Browser page at http://localhost:3000 calls http://127.0.0.1:8080
simple GET      -> sent with Origin; the browser reads the answer only
                   if Access-Control-Allow-Origin allows that origin
non-simple      -> preflight OPTIONS with Access-Control-Request-Method
                   and Access-Control-Request-Headers first
```

En un GET simple, el navegador envía la solicitud con una cabecera Origin y solo muestra la respuesta al script si Access-Control-Allow-Origin indica ese origen. Una solicitud que no es simple, como un PUT o un DELETE, un POST con cuerpo JSON o cualquier solicitud con una cabecera como Authorization, provoca antes una solicitud preflight OPTIONS; la solicitud real solo sigue si la respuesta del preflight permite el método y las cabeceras. Vary: Origin avisa a las cachés de que la respuesta depende de la cabecera Origin.

CORS lo aplican los navegadores, no los servidores: curl, los scripts y otros servidores lo ignoran. Protege a los usuarios de un navegador y no sustituye a la autenticación.

## Ejemplos

curl no envía Origin por sí mismo, así que añádelo con -H para ver lo que recibiría un navegador: un origen permitido, otro origen, un preflight permitido y un preflight para un método que el servidor no permite. En Windows, escribe curl.exe y usa comillas dobles en lugar de comillas simples en cada cabecera.

```bash
curl -i -H 'Origin: http://localhost:3000' http://127.0.0.1:8080/lab/cors
curl -i -H 'Origin: http://localhost:4000' http://127.0.0.1:8080/lab/cors
curl -i -X OPTIONS -H 'Origin: http://localhost:3000' -H 'Access-Control-Request-Method: GET' -H 'Access-Control-Request-Headers: authorization' http://127.0.0.1:8080/lab/cors
curl -i -X OPTIONS -H 'Origin: http://localhost:3000' -H 'Access-Control-Request-Method: DELETE' http://127.0.0.1:8080/lab/cors
```

## Resultados esperados

El origen permitido recibe la cabecera de permiso:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 37
Cache-Control: no-store
Vary: Origin
Access-Control-Allow-Origin: http://localhost:3000

{"message":"CORS practice resource."}
```

El otro origen recibe el mismo cuerpo, `{"message":"CORS practice resource."}`, pero sin Access-Control-Allow-Origin, así que un navegador se lo ocultaría al script. El preflight permitido responde:

```text
HTTP/1.1 204 No Content
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Cache-Control: no-store
Allow: GET, HEAD, OPTIONS
Vary: Origin
Access-Control-Allow-Methods: GET
Access-Control-Allow-Headers: Authorization
Access-Control-Max-Age: 600
Access-Control-Allow-Origin: http://localhost:3000
```

El preflight de DELETE devuelve 204 solo con Allow y Vary: sin permiso CORS, así que un navegador nunca enviaría el DELETE.

## Errores comunes

Responder Access-Control-Allow-Origin: * en recursos que usan cookies o credenciales. Devolver cualquier valor de Origin sin comprobarlo. Creer que CORS bloquea curl o los servidores de un atacante. Olvidar Vary: Origin cuando la respuesta depende del origen.

## Seguridad

Una política CORS demasiado abierta permite a cualquier sitio leer respuestas con las credenciales del navegador de tus usuarios. Mantén una lista explícita de orígenes de confianza y pruébala con los orígenes en los que no confías, como arriba.

## Actividad guiada

Un front-end en http://localhost:3000 debe llamar a GET /lab/cors con una cabecera Authorization. Escribe la solicitud preflight que envía el navegador y las cabeceras que debe tener la respuesta; luego compáralas con el resultado del tercer comando. Explica qué cambia si la página se mueve a http://localhost:4000.

## Resumen

CORS permite que un servidor autorice orígenes concretos de navegador a leer sus respuestas; los preflights comprueban antes los métodos y las cabeceras. Lo aplican los navegadores, así que complementa la autenticación sin sustituirla.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: HTTPS y certificados](../https-tls/README.es.md) · [Siguiente: Riesgos comunes de seguridad en APIs](../api-security-risks/README.es.md)
