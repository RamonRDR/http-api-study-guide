# API Review & Versioning Plan: solución de referencia

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Cómo usar esta página

Termina primero tu review.md. Esta es una respuesta completa, no la única: compara los hechos y los motivos, no las palabras.

## Qué hace bien la API

- Los precios son enteros en céntimos, y el nombre lo dice: priceCents. No hay errores de redondeo.
- Todos los errores usan problem details, así que el cliente necesita un solo lector de errores.
- Las páginas traen next en el cuerpo y en la cabecera Link.
- POST acepta una Idempotency-Key, y /health informa la versión.

## Hallazgos

| Gravedad | Hallazgo y evidencia | Cambio sugerido |
| --- | --- | --- |
| Alta | El contrato no declara ningún esquema de seguridad, pero permite POST, PUT, PATCH y DELETE en products. | Antes de cualquier uso fuera de este equipo, añade un esquema de seguridad y exige un scope de escritura. |
| Alta | PUT y PATCH en un producto no tienen el parámetro If-Match. Si dos personas editan a la vez, la última borra el trabajo de la primera. | Envía un ETag en GET y acepta If-Match, como hace /lab/settings. |
| Media | GET /products sin limit devuelve todos los productos, y el tamaño de la respuesta crece con el catálogo. | Usa un limit predeterminado en la próxima versión principal. |
| Media | El mismo GET tiene dos formas de respuesta, ProductList y ProductPage, así que cada cliente necesita dos caminos en su código. | Responde siempre con ProductPage en la próxima versión principal. |
| Media | Product tiene additionalProperties en false. Un cliente que valida las respuestas con este schema falla cuando aparece un campo nuevo. | Mantén la regla en los cuerpos de solicitud, pero quítala de las respuestas, e indica a los clientes que ignoren campos desconocidos. |
| Baja | Los errores observados usan type about:blank. El cliente no puede distinguir dos errores 422 sin leer detail. | Publica una URI de type para cada problema que los clientes deben manejar. |
| Baja | Un producto responde con Cache-Control: no-store, así que cada lectura lo descarga otra vez. | Usa no-cache con un ETag, para que el cliente pueda revalidar y recibir un 304. |

## Compatible o incompatible

| Cambio | Clase | Motivo |
| --- | --- | --- |
| Añadir un campo opcional a Product | Compatible, con una condición | Los clientes que ignoran campos desconocidos siguen funcionando. Antes, relaja additionalProperties y avisa a quienes validan con el schema actual. |
| Renombrar priceCents a unitPriceCents | Incompatible | Los clientes que leen priceCents dejan de encontrar el precio. |
| Cambiar priceCents de entero a un texto como 12.90 | Incompatible | Cambian el tipo y el significado, y los cálculos fallan. |

## Plan de versiones

El plan trata del cambio de priceCents a unitPriceCents. Las rutas actuales, como /products, son la versión 1 y no cambian. La versión 2 se sirve en /v2/products, así que el cliente elige la versión por la ruta. Ambas versiones leen y escriben los mismos datos durante seis meses. Las fechas son un ejemplo.

| Fecha | Etapa | Qué ven los clientes |
| --- | --- | --- |
| 2027-02-01 | Publicar la versión 2 y su contrato | Ambas versiones funcionan. El changelog muestra el nuevo nombre y un ejemplo de migración. |
| 2027-03-01 | Marcar la versión 1 como obsoleta | La versión 1 responde con las cabeceras Deprecation y Sunset, y sus operaciones aparecen como deprecated en el contrato. |
| 2027-06-01 | Contactar a los clientes que aún usan la versión 1 | Un mensaje directo con la fecha y el cambio necesario. |
| 2027-08-02 | Retirar la versión 1 | La versión 1 responde 410 Gone con un enlace a las notas de migración. |

Desde el 2027-03-01, la versión 1 envía estas cabeceras. Deprecation lleva la fecha en segundos desde 1970, y Sunset usa la fecha habitual de HTTP:

```http
Deprecation: @1803859200
Sunset: Mon, 02 Aug 2027 00:00:00 GMT
```

## Pruebas de contrato

- Mantén un archivo de contrato para cada versión y ejecuta el verificador en ambos en cada cambio.
- Prueba que la versión 1 aún tiene priceCents como entero y que la versión 2 tiene unitPriceCents.
- Crea un producto en una versión y léelo en la otra: el importe debe ser el mismo.
- Elimina las pruebas de la versión 1 solo en el mismo cambio que retira la versión 1.

## Checklist de la release

- Contratos de ambas versiones publicados y comprobados.
- Changelog y ejemplo de migración publicados.
- Deprecation y Sunset probados en todas las rutas de la versión 1.
- Uso de la versión 1 medido por cliente, sin datos personales.
- Una persona definida para aprobar la retirada, y una forma de volver atrás si algún cliente aún usa la versión 1.

## Otras respuestas buenas

Una versión en una cabecera o en el media type también vale si explicas cómo la elige el cliente. Otros hallazgos cuentan cuando tienen evidencia en el contrato o en una respuesta. El plan necesita fechas, ambas versiones funcionando juntas, un aviso a los clientes y pruebas para ambas.

## Navegación

[Volver al proyecto](../README.es.md)
