# Representaciones y nombres de campos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Diseñar representaciones JSON, identificadores y nombres de campos consistentes

## Prerrequisitos

[Mapear operaciones a métodos](../crud-mapping/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales. Pon entre comillas las URLs con ? o &, para que el shell las pase sin cambios.

## Conceptos

Una representación es el documento que un cliente recibe o envía para un recurso. Elige un estilo de nombres y mantenlo en todas partes; esta API usa camelCase, como priceCents. Pon la unidad en el nombre o en el tipo (priceCents, no price), mantén los identificadores opacos y estables y usa el mismo campo para el mismo significado en todos los recursos.

Envuelve las colecciones en un objeto, como items y count, en lugar de un array suelto: el sobre puede ganar más tarde campos como total o next sin romper a los clientes. Mantén idénticas las representaciones del mismo recurso dondequiera que aparezcan, en listas y en lecturas individuales.

## Ejemplos

Compara un producto individual, el mismo tipo de producto dentro de una lista y otro recurso. En Windows, escribe curl.exe, usa comillas dobles en las URLs y envía los cuerpos JSON desde un archivo, como en la lección de POST.

```bash
curl -i http://127.0.0.1:8080/products/2
curl -i 'http://127.0.0.1:8080/products?q=box'
curl -i http://127.0.0.1:8080/health
```

## Resultados esperados

El producto 2 devuelve `{"category":"cables","id":2,"name":"HDMI cable 2 m","priceCents":2450,"quantity":45,"sku":"CBL-002"}`. La lista devuelve los mismos campos para cada elemento dentro de un sobre con items y count, y /health devuelve `{"apiVersion":"0.7.0","status":"ok"}`.

## Errores comunes

Mezclar camelCase y snake_case. Devolver un array suelto en el nivel superior. Representar el dinero como float o sin unidad. Devolver campos distintos para el mismo recurso en endpoints distintos. Exponer por accidente campos internos, como versiones de fila de la base de datos.

## Seguridad

Diseña las representaciones con solo lo que necesitan los clientes; los campos internos de más son una fuente habitual de fugas de datos.

## Actividad guiada

Escribe la representación JSON de un proveedor ficticio y de una lista de proveedores al estilo de esta API. Enumera tres decisiones de nombres y el motivo de cada una.

## Resumen

Nombres coherentes, unidades explícitas, identificadores estables y sobres para las colecciones hacen que las representaciones sean fáciles de usar y de evolucionar.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Mapear operaciones a métodos](../crud-mapping/README.es.md) · [Siguiente: Paginación](../pagination/README.es.md)
