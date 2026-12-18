# Versionado y evolución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Clasificar cambios incompatibles y elegir una estrategia de versionado y deprecación

## Prerrequisitos

[Diseñar errores consistentes](../error-design/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales. Pon entre comillas las URLs con ? o &, para que el shell las pase sin cambios.

## Conceptos

Una API es un contrato: cuando los clientes dependen de ella, cambiarla puede romperlos. Los cambios aditivos suelen ser seguros; eliminar, renombrar o cambiar el significado de algo es un cambio incompatible. Los clientes deben ignorar los campos desconocidos para que las adiciones sigan siendo seguras.

```text
Change                                     Breaking?
add an optional field to a response        no
add a new resource or query parameter      no
add a new error status for invalid input   usually no
remove or rename a field                   yes
change a field's type or meaning           yes
make an optional request field required    yes
```

Las estrategias habituales son una versión en la ruta (/v2/products), una versión en una cabecera o en el media type, o una evolución cuidadosa sin versiones. Anuncia los cambios incompatibles con antelación; las cabeceras Deprecation y Sunset (RFC 9745 y RFC 8594) indican a los clientes cuándo dejará de funcionar un recurso. Esta Practice API creció de 0.1.0 a 0.8.0 solo con adiciones e informa su versión en /health.

## Ejemplos

Lee la versión que informa el servidor y luego un producto que mantiene la misma forma desde la 0.1.0. En Windows, escribe curl.exe, usa comillas dobles en las URLs y envía los cuerpos JSON desde un archivo, como en la lección de POST.

```bash
curl -i http://127.0.0.1:8080/health
curl -i http://127.0.0.1:8080/products/1
```

## Resultados esperados

El health check devuelve `{"apiVersion":"0.8.0","status":"ok"}`, y el producto 1 devuelve `{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"}`: los mismos campos que mostraron todas las lecciones anteriores.

## Errores comunes

Subir la versión con cada cambio aditivo. Hacer cambios incompatibles sin nueva versión ni periodo de retirada. Clientes que fallan con campos desconocidos. Mantener versiones antiguas para siempre sin fecha de sunset.

## Seguridad

Las versiones antiguas siguen necesitando correcciones de seguridad mientras estén en marcha; una fecha de sunset limita cuántas versiones debes proteger.

## Actividad guiada

Clasifica cinco cambios en el recurso de productos como incompatibles o no: añadir un campo weightGrams, renombrar name a title, permitir sort=category, hacer quantity opcional en POST, devolver 422 en lugar de 400 para un limit incorrecto. Justifica cada uno.

## Resumen

Evoluciona las APIs por adición, trata las eliminaciones y los renombrados como incompatibles, versiona a propósito y anuncia las retiradas con fechas.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Diseñar errores consistentes](../error-design/README.es.md) · [Siguiente: Claves de idempotencia y reintentos seguros](../idempotency-keys/README.es.md)
