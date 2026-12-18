# Recursos y diseño de URIs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Modelar recursos y colecciones con URIs consistentes y predecibles

## Prerrequisitos

[Principios y restricciones de REST](../rest-principles/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales. Pon entre comillas las URLs con ? o &, para que el shell las pase sin cambios.

## Conceptos

Un recurso es cualquier cosa que merezca un nombre: un producto, la colección de productos, un schema. Nombra los recursos con sustantivos, usa nombres de colección en plural, pon el identificador del elemento en la ruta y deja los verbos al método HTTP. Los parámetros de query refinan una colección; no nombran otro recurso.

Mantén las URIs previsibles y estables: minúsculas, guiones entre palabras, sin extensiones de archivo y con una forma canónica. Esta API trata /products/ con barra final como otra ruta, desconocida.

## Ejemplos

Lee la colección, un elemento y una vista filtrada, y luego dos URIs que aquí no son recursos. En Windows, escribe curl.exe, usa comillas dobles en las URLs y envía los cuerpos JSON desde un archivo, como en la lección de POST.

```bash
curl -i http://127.0.0.1:8080/products
curl -i http://127.0.0.1:8080/products/3
curl -i 'http://127.0.0.1:8080/products?category=storage'
curl -i http://127.0.0.1:8080/products/
curl -i http://127.0.0.1:8080/product/3
```

Los recursos de esta API:

```text
/products               collection of products
/products/3             one product, identified by id
/products?category=x    the same collection, filtered
/schemas/product        a related resource: the product schema
/product/3, /products/  not resources here: 404
```

## Resultados esperados

Las tres primeras solicitudes devuelven 200 con los seis productos, el producto 3 y los dos productos de storage. Las dos últimas devuelven HTTP/1.1 404 Not Found con `{"detail":"No resource matches this path.","status":404,"title":"Not Found","type":"about:blank"}`.

## Errores comunes

Verbos en las rutas, como /createProduct. Mezclar singular y plural. Exponer nombres de tablas o ids internos que pueden cambiar. Tratar /products y /products/ como iguales sin redirigir uno al otro.

## Seguridad

Los identificadores de las URIs acaban en registros y en el historial del navegador; nunca pongas secretos ni datos personales en una ruta o query string.

## Actividad guiada

Diseña URIs para proveedores ficticios y sus listas de precios, incluidos un proveedor, todas las listas de un proveedor y las listas filtradas por moneda. Explica cada decisión.

## Resumen

Las URIs nombran recursos con sustantivos e identificadores estables; los métodos llevan la acción y los parámetros de query refinan colecciones.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Principios y restricciones de REST](../rest-principles/README.es.md) · [Siguiente: Mapear operaciones a métodos](../crud-mapping/README.es.md)
