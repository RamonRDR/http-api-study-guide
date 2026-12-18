# Sintaxis y tipos de JSON

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escribir JSON válido y reconocer sus seis tipos de valor

## Prerrequisitos

[Cuerpo del mensaje y Content-Length](../../m01/message-body/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales. El recurso /lab/echo existe solo para practicar: informa cómo interpretó el servidor el cuerpo enviado y no cambia nada.

## Conceptos

JSON (RFC 8259) tiene seis tipos de valor: objeto, array, string, número, booleano y null. Los objetos guardan pares de nombre y valor entre llaves, los arrays guardan valores ordenados entre corchetes, los strings usan comillas dobles, y true, false y null son palabras en minúscula.

JSON es más estricto que JavaScript: sin comentarios, sin comas finales, sin comillas simples, sin ceros a la izquierda, sin NaN ni Infinity. Los nombres de un objeto deben ser únicos; esta API rechaza duplicados, porque los parsers no coinciden en qué valor gana.

## Ejemplos

Lee un producto, haz eco de un documento con todos los tipos y envía dos documentos inválidos. En Windows, escribe curl.exe y envía los cuerpos JSON desde un archivo guardado en UTF-8, como en la lección de POST; Windows PowerShell 5.1 puede quitar las comillas internas de los argumentos -d.

```bash
curl -i http://127.0.0.1:8080/products/1
curl -i -H 'Content-Type: application/json' -d '{"text":"USB-C","count":2,"price":12.9,"active":true,"tags":["cable","usb"],"note":null}' http://127.0.0.1:8080/lab/echo
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003",}' http://127.0.0.1:8080/lab/echo
curl -i -H 'Content-Type: application/json' -d '{"quantity":1,"quantity":2}' http://127.0.0.1:8080/lab/echo
```

Los seis tipos de un vistazo:

```text
Type     Example
object   {"sku": "CBL-001"}
array    ["cable", "usb"]
string   "USB-C"
number   2, 12.9, -1, 1.5e3
boolean  true, false
null     null
```

## Resultados esperados

El GET devuelve el producto 1, un objeto con valores string y número. El eco devuelve el documento interpretado sin cambios:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.5.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 140
Cache-Control: no-store

{"json":{"active":true,"count":2,"note":null,"price":12.9,"tags":["cable","usb"],"text":"USB-C"},"length":88,"mediaType":"application/json"}
```

Aquí length cuenta los bytes del cuerpo enviado. Los dos documentos inválidos devuelven HTTP/1.1 400 Bad Request con `{"detail":"Request body is not valid JSON.","status":400,"title":"Bad Request","type":"about:blank"}`.

## Errores comunes

Dejar una coma después del último miembro. Usar comillas simples en los nombres. Escribir True o None de otro lenguaje. Esperar que se ignoren los comentarios. Suponer que todo servidor resuelve los nombres duplicados igual.

## Seguridad

El recurso de eco no guarda nada. Nunca pegues datos reales de clientes en solicitudes de práctica, ni siquiera a un servidor local.

## Actividad guiada

Escribe un documento JSON para un proveedor ficticio con un valor de cada tipo, envíalo a /lab/echo y revisa el miembro json devuelto. Luego rómpelo de tres formas distintas y confirma que cada respuesta es 400.

## Resumen

JSON tiene seis tipos y una sintaxis estricta; una sola coma final o un nombre duplicado hace que esta API responda 400.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Números, fechas y null en JSON](../json-pitfalls/README.es.md)
