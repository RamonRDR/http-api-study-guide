# Content types y negociación

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar Content-Type y Accept para declarar y negociar representaciones

## Prerrequisitos

[Codificación de caracteres y UTF-8](../encoding-utf8/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales. El recurso /lab/echo existe solo para practicar: informa cómo interpretó el servidor el cuerpo enviado y no cambia nada.

## Conceptos

Content-Type describe el cuerpo que realmente se envía, en una solicitud o en una respuesta. Accept enumera los media types que el cliente acepta recibir, con un peso opcional q de 0 a 1; q=0 significa nunca. Decide el rango coincidente más específico: application/json gana a application/* y a */*.

Cuando el servidor no puede enviar nada que el cliente acepte, responde 406 Not Acceptable. Cuando no puede leer el cuerpo que envió el cliente, responde 415 Unsupported Media Type. Esta API sirve los productos como application/json y el schema de producto como application/schema+json, y comprueba Accept en GET y HEAD.

Sin cabecera Accept, cualquier tipo es aceptable. curl envía Accept: */* por defecto.

## Ejemplos

Pide JSON, CSV, HTML con un comodín de baja prioridad y el schema con y sin un tipo compatible:

```bash
curl -i -H 'Accept: application/json' http://127.0.0.1:8080/products/1
curl -i -H 'Accept: text/csv' http://127.0.0.1:8080/products/1
curl -i -H 'Accept: text/html, */*;q=0.1' http://127.0.0.1:8080/products/1
curl -i http://127.0.0.1:8080/schemas/product
curl -i -H 'Accept: application/json' http://127.0.0.1:8080/schemas/product
```

En Windows, escribe curl.exe, por ejemplo:

```powershell
curl.exe -i -H "Accept: text/csv" http://127.0.0.1:8080/products/1
```

## Resultados esperados

La primera y la tercera solicitud devuelven el producto 1 como application/json; el comodín con q=0.1 sigue coincidiendo. La solicitud de CSV devuelve:

```text
HTTP/1.1 406 Not Acceptable
Server: InventoryPracticeAPI/0.5.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 124
Cache-Control: no-store

{"detail":"This resource is only available as application/json.","status":406,"title":"Not Acceptable","type":"about:blank"}
```

La solicitud del schema devuelve HTTP/1.1 200 OK con Content-Type: application/schema+json, y pedir el schema como application/json devuelve 406 con `{"detail":"This resource is only available as application/schema+json.","status":406,"title":"Not Acceptable","type":"about:blank"}`.

## Errores comunes

Confundir Content-Type con Accept. Responder 415 cuando el problema es Accept, o 406 cuando es el cuerpo. Enviar Accept: application/json a un endpoint cuya representación tiene otro tipo. Ignorar q=0.

## Seguridad

La negociación solo elige una representación; nunca concede acceso. No confíes en Accept para ocultar datos a un cliente.

## Actividad guiada

Predice el estado de Accept: application/*;q=0, */* en /products/1 y luego compruébalo. Escribe la cabecera Accept que enviaría un cliente que prefiere application/json pero acepta cualquier otra cosa.

## Resumen

Content-Type describe lo que se envía y Accept lo que se quiere; 406 significa ninguna representación aceptable y 415, un cuerpo ilegible.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Codificación de caracteres y UTF-8](../encoding-utf8/README.es.md) · [Siguiente: Formularios y cargas multipart](../forms-and-multipart/README.es.md)
