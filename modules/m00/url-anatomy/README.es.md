# Anatomía de una URL

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Identificar esquema, host, puerto, ruta, query y fragmento de una URL

## Prerrequisitos

[Clientes, servidores y el ciclo solicitud–respuesta](../clients-and-servers/README.es.md).

## Conceptos

Una URL (Uniform Resource Locator) le dice al cliente dónde está un recurso y cómo llegar a él. Sus partes, en orden, son el esquema (http o https), el host (un nombre o una dirección IP), un puerto opcional, la ruta, una query opcional que empieza con ? y un fragmento opcional que empieza con #.

Cuando se omite el puerto, el esquema lo decide: 80 para http y 443 para https. La query es una lista de pares nombre=valor separados por &. El fragmento nunca sale del cliente: los navegadores lo usan para saltar dentro de una página y no se envía en la solicitud.

Algunos caracteres tienen un significado especial en una URL. Los espacios y los caracteres reservados dentro de un valor se codifican con porcentaje, así que un espacio se convierte en %20.

## Ejemplos

Una URL de la Practice API, con todas las partes presentes:

```text
http://127.0.0.1:8080/products/1?view=summary#price
```

## Resultados esperados

Esquema `http`, host `127.0.0.1`, puerto `8080`, ruta `/products/1`, query `view=summary` y fragmento `price`. La línea de solicitud que curl envía para esta URL es GET /products/1?view=summary HTTP/1.1, con la cabecera Host: 127.0.0.1:8080; el fragmento no forma parte de ella.

## Errores comunes

Olvidar el esquema, y la herramienta no sabe cómo conectarse. Escribir un puerto distinto del servidor. Poner espacios o caracteres especiales sin codificar en un valor de la query. Esperar que el servidor vea el fragmento.

## Seguridad

Lee una URL antes de abrirla: el host decide qué computadora recibe tu solicitud. En esta guía el host es siempre 127.0.0.1 o localhost, tu propia computadora.

## Actividad guiada

Separa la URL http://localhost:8080/products?category=tools en sus partes. ¿Qué partes faltan y qué puerto se usaría si se quitara :8080?

## Resumen

Una URL es esquema, host, puerto opcional, ruta, query opcional y fragmento opcional; el fragmento se queda en el cliente.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Clientes, servidores y el ciclo solicitud–respuesta](../clients-and-servers/README.es.md) · [Siguiente: DNS, TCP y TLS en visión general](../dns-tcp-tls-overview/README.es.md)
