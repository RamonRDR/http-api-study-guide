# Campos de cabecera

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Leer y enviar campos comunes de cabecera de solicitud y de respuesta

## Prerrequisitos

[Estructura de un mensaje HTTP](../message-structure/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales.

## Conceptos

Los campos de cabecera llevan metadatos sobre el mensaje. Los nombres no distinguen mayúsculas, así que accept y Accept son el mismo campo; los valores sí distinguen, salvo que el campo defina otra cosa.

Cabeceras de solicitud comunes: Host (obligatoria en HTTP/1.1, la añade curl), User-Agent (el software cliente), Accept (los media types que el cliente quiere) y Content-Type (el media type del cuerpo de la solicitud). Cabeceras de respuesta comunes: Content-Type, Content-Length, Cache-Control, Date, Server, Location y Allow.

Con curl, -H añade o reemplaza una cabecera de solicitud. El servidor ignora las cabeceras que no usa, por eso los nombres personalizados se pueden enviar sin riesgo, pero no hacen nada a menos que el servidor los lea.

## Ejemplos

Envía una cabecera Accept y un User-Agent personalizado:

```bash
curl -i -H 'Accept: application/json' http://127.0.0.1:8080/products/5
curl -i -H 'User-Agent: inventory-lesson/1.0' http://127.0.0.1:8080/health
```

En Windows, escribe curl.exe y usa comillas dobles, por ejemplo:

```powershell
curl.exe -i -H "Accept: application/json" http://127.0.0.1:8080/products/5
curl.exe -i -H "User-Agent: inventory-lesson/1.0" http://127.0.0.1:8080/health
```

## Resultados esperados

Las dos solicitudes tienen éxito con 200. La primera devuelve el producto 5 con estas cabeceras de respuesta y este cuerpo:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 100
Cache-Control: no-store

{"category":"tools","id":5,"name":"Screwdriver set","priceCents":3990,"quantity":18,"sku":"TOL-001"}
```

La segunda devuelve `{"apiVersion":"0.7.0","status":"ok"}` con Content-Length: 36. El User-Agent personalizado no cambia la respuesta; solo aparecería en el registro del servidor.

## Errores comunes

Olvidar los dos puntos en -H, como en -H 'Accept application/json', que curl rechaza o envía como un campo mal formado. Repetir una cabecera que debería aparecer una vez. Enviar Content-Type en una solicitud sin cuerpo y esperar que importe. Confundir Accept (lo que quieres recibir) con Content-Type (lo que envías).

## Seguridad

Las cabeceras pueden llevar secretos, como tokens de Authorization y cookies. Nunca pegues valores reales en comandos que terminan en el historial del shell o en transcripciones compartidas; en esta guía todas las cabeceras son ficticias.

## Actividad guiada

Envía GET /products/1 con -H 'Accept: text/html' y compara la respuesta con la de Accept: application/json. ¿Esta API negocia formatos? Luego enumera las cabeceras de respuesta de /products/1 y escribe qué le dice cada una al cliente.

## Resumen

Los campos de cabecera son pares Nombre: valor de metadatos cuyo nombre no distingue mayúsculas; -H define cabeceras de solicitud y el servidor decide cuáles usa.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Estructura de un mensaje HTTP](../message-structure/README.es.md) · [Siguiente: Cuerpo del mensaje y Content-Length](../message-body/README.es.md)
