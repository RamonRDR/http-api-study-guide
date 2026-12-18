# Formularios y cargas multipart

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Enviar formularios URL-encoded y cargas multipart con curl

## Prerrequisitos

[Content types y negociación](../content-negotiation/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales. El recurso /lab/echo existe solo para practicar: informa cómo interpretó el servidor el cuerpo enviado y no cambia nada.

## Conceptos

Los formularios HTML envían application/x-www-form-urlencoded por defecto: pares nombre=valor unidos con &, con los caracteres reservados y fuera de ASCII en percent-encoding. Un nombre puede repetirse, así que los servidores leen cada campo como una lista. curl -d envía este tipo y une varios valores -d con &; --data-urlencode codifica el valor por ti.

multipart/form-data envía cada campo como una parte separada con sus propias cabeceras, separadas por una cadena de frontera (boundary) que elige el cliente; es el tipo para subir archivos. curl -F lo construye: nombre=valor para texto, nombre=@archivo para un archivo y ;type= para fijar el media type del archivo.

Un endpoint de API solo acepta los tipos que documenta: el recurso de productos lee JSON, así que un cuerpo de formulario recibe 415.

## Ejemplos

Haz eco de un formulario con un campo repetido, un campo codificado y una subida multipart, y luego envía un formulario al recurso de productos. El archivo notes.txt contiene la línea Cable test notes.

```bash
curl -i -d 'name=Cable' -d 'qty=2' -d 'qty=3' http://127.0.0.1:8080/lab/echo
curl -i --data-urlencode 'name=Cabo de força' http://127.0.0.1:8080/lab/echo
curl -i -F 'sku=CAB-010' -F 'upload=@notes.txt;type=text/plain' http://127.0.0.1:8080/lab/echo
curl -i -d 'sku=TOL-003' http://127.0.0.1:8080/products
```

En Windows, escribe curl.exe, por ejemplo:

```powershell
curl.exe -i -F "sku=CAB-010" -F "upload=@notes.txt;type=text/plain" http://127.0.0.1:8080/lab/echo
```

## Resultados esperados

El primer formulario devuelve `{"fields":{"name":["Cable"],"qty":["2","3"]},"mediaType":"application/x-www-form-urlencoded"}`, y el campo codificado devuelve `{"fields":{"name":["Cabo de força"]},"mediaType":"application/x-www-form-urlencoded"}`. La subida devuelve:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.4.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 153
Cache-Control: no-store

{"fields":{"sku":["CAB-010"]},"files":[{"contentType":"text/plain","field":"upload","filename":"notes.txt","size":17}],"mediaType":"multipart/form-data"}
```

El eco no informa length para los formularios: las versiones de curl codifican los espacios y eligen las fronteras de forma distinta, así que el número de bytes varía. El formulario enviado a /products devuelve 415 con `{"detail":"Send the body as application/json.","status":415,"title":"Unsupported Media Type","type":"about:blank"}`.

## Errores comunes

Construir cuerpos de formulario a mano sin codificarlos. Olvidar que un campo puede repetirse. Poner Content-Type: multipart/form-data a mano sin boundary. Enviar archivos a un endpoint que espera JSON.

## Seguridad

Sube solo archivos ficticios a los endpoints de práctica. Los endpoints reales de subida deben limitar el tamaño y el tipo y nunca confiar en el nombre de archivo que envía el cliente.

## Actividad guiada

Envía a /lab/echo una solicitud multipart con dos campos de texto y dos archivos y revisa el orden de los archivos. Luego envía los mismos campos de texto como formulario URL-encoded y compara los informes.

## Resumen

Los formularios son pares nombre=valor URL-encoded; las subidas usan partes multipart separadas por una boundary, y curl construye ambos con -d y -F.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Content types y negociación](../content-negotiation/README.es.md) · [Siguiente: Describir datos con JSON Schema](../json-schema/README.es.md)
