# DNS, TCP y TLS en visión general

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Resumir cómo la resolución de nombres, la conexión TCP y TLS preceden a una solicitud HTTP

## Prerrequisitos

[Anatomía de una URL](../url-anatomy/README.es.md).

## Conceptos

Antes del primer byte de HTTP ocurren tres cosas. El DNS (Domain Name System) convierte un nombre de host como api.example.com en una dirección IP; una dirección IP como 127.0.0.1 no necesita consulta, y localhost lo resuelve localmente el sistema operativo.

Luego TCP (Transmission Control Protocol) abre una conexión confiable con esa dirección y ese puerto. Los mensajes HTTP/1.1 viajan por esa conexión en orden y sin pérdidas.

Con https, TLS (Transport Layer Security) se ejecuta sobre TCP antes de enviar cualquier HTTP: el cliente comprueba el certificado del servidor y ambos lados acuerdan claves de cifrado. El http simple omite TLS, así que cualquiera en el camino podría leer los mensajes; eso solo es aceptable en la dirección de loopback de tu propia computadora.

## Ejemplos

Las primeras líneas de una transcripción detallada de curl contra la Practice API muestran el paso TCP; no hay consulta DNS porque el host es una dirección IP, ni TLS porque el esquema es http:

```text
*   Trying 127.0.0.1:8080...
* Connected to 127.0.0.1 (127.0.0.1) port 8080
> GET /health HTTP/1.1
> Host: 127.0.0.1:8080
```

## Resultados esperados

Trying 127.0.0.1:8080 es el intento de conexión TCP, Connected lo confirma y las líneas que empiezan con el signo mayor que son la solicitud HTTP. Contra una URL https, aparecerían líneas adicionales sobre el handshake TLS y el certificado entre Connected y la solicitud.

## Errores comunes

Culpar a la API por un fallo de DNS como Could not resolve host: la consulta del nombre falló antes de que empezara HTTP. Leer Connection refused como un error HTTP: nada escuchaba en ese puerto. Desactivar la verificación de certificados con -k para silenciar un error de TLS en lugar de corregir la causa.

## Seguridad

La Practice API usa http simple solo porque nunca sale de 127.0.0.1. Las APIs reales deben usar https; nunca envíes credenciales por http simple a otra computadora y nunca desactives la verificación de certificados fuera de una prueba desechable.

## Actividad guiada

Para la URL https://api.example.com/products, enumera en orden los pasos DNS, TCP, TLS y HTTP y escribe qué puerto usaría TCP. Luego explica por qué http://127.0.0.1:8080/health solo necesita TCP y HTTP.

## Resumen

El DNS encuentra la dirección, TCP abre la conexión, TLS la protege en https y solo entonces HTTP envía la solicitud.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Anatomía de una URL](../url-anatomy/README.es.md) · [Siguiente: Instalar y comprobar curl](../installing-curl/README.es.md)
