# Codificación de caracteres y UTF-8

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Enviar y leer correctamente texto no ASCII en UTF-8

## Prerrequisitos

[Números, fechas y null en JSON](../json-pitfalls/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales. El recurso /lab/echo existe solo para practicar: informa cómo interpretó el servidor el cuerpo enviado y no cambia nada.

## Conceptos

El JSON que se intercambia entre sistemas debe ser UTF-8 (RFC 8259). UTF-8 guarda los caracteres ASCII en un byte y los demás en dos a cuatro, así que Content-Length cuenta bytes, no caracteres: força tiene cinco caracteres y seis bytes.

El media type application/json no tiene parámetro charset; se tolera un parámetro charset=utf-8, pero esta API rechaza cualquier otro charset con 415. Los bytes que no son UTF-8 válido, como un texto guardado en Latin-1, dejan el cuerpo como JSON inválido, y la API responde 400.

En un formulario URL-encoded, los caracteres fuera de ASCII se envían como bytes UTF-8 con percent-encoding: ç se convierte en %C3%A7.

## Ejemplos

Haz eco de un documento UTF-8 y de un campo de formulario, y luego envía un archivo guardado en Latin-1 con y sin charset. El archivo latin1.json contiene el mismo documento que el primer comando, guardado en Latin-1. En Windows, escribe curl.exe y envía los cuerpos JSON desde un archivo guardado en UTF-8, como en la lección de POST; Windows PowerShell 5.1 puede quitar las comillas internas de los argumentos -d. Guarda ese archivo en UTF-8 sin marca de orden de bytes (BOM): esta API rechaza un BOM inicial como JSON inválido.

```bash
curl -i -H 'Content-Type: application/json' -d '{"name":"Cabo de força"}' http://127.0.0.1:8080/lab/echo
curl -i --data-urlencode 'name=Cabo de força' http://127.0.0.1:8080/lab/echo
curl -i -H 'Content-Type: application/json' --data-binary @latin1.json http://127.0.0.1:8080/lab/echo
curl -i -H 'Content-Type: application/json; charset=iso-8859-1' --data-binary @latin1.json http://127.0.0.1:8080/lab/echo
```

## Resultados esperados

El eco JSON muestra 24 caracteres enviados como 25 bytes:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 77
Cache-Control: no-store

{"json":{"name":"Cabo de força"},"length":25,"mediaType":"application/json"}
```

El eco del formulario devuelve `{"fields":{"name":["Cabo de força"]},"mediaType":"application/x-www-form-urlencoded"}`. El archivo en Latin-1 devuelve HTTP/1.1 400 Bad Request con `{"detail":"Request body is not valid JSON.","status":400,"title":"Bad Request","type":"about:blank"}`, y con charset=iso-8859-1 devuelve 415 con `{"detail":"Send text as UTF-8.","status":415,"title":"Unsupported Media Type","type":"about:blank"}`.

## Errores comunes

Calcular Content-Length por el número de caracteres. Guardar los archivos de solicitud en la codificación antigua del editor. Añadir un BOM. Declarar un charset que no coincide con los bytes. Aplicar percent-encoding dos veces al texto.

## Seguridad

Los errores de codificación pueden corromper nombres y direcciones sin aviso; prueba con datos ficticios fuera de ASCII, nunca con registros reales.

## Actividad guiada

Envía a /lab/echo un nombre de producto ficticio con una letra acentuada y predice el length antes de mirar. Luego guarda el mismo documento en otra codificación con tu editor, envíalo con --data-binary y explica el estado.

## Resumen

Envía JSON en UTF-8 sin BOM; Content-Length cuenta bytes, y otras codificaciones hacen que esta API responda 400 o 415.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Números, fechas y null en JSON](../json-pitfalls/README.es.md) · [Siguiente: Content types y negociación](../content-negotiation/README.es.md)
