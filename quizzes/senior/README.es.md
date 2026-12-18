# Quiz Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comprobar conocimientos de HTTP y APIs de nivel Senior con 12 preguntas deterministas

## Cómo usar este cuestionario

Responde las doce preguntas antes de abrir las respuestas. Cada respuesta indica la lección que la enseña; cuando un estado forma parte de la respuesta, se muestra el comando que lo devuelve en la Inventory Practice API local, comprobado por la guía. Busca al menos 10 aciertos y repasa las lecciones de las que falles.

## Preguntas

### 1. ¿Qué cambio en una respuesta publicada rompe a los clientes existentes?

- A: Añadir un nuevo campo opcional
- B: Añadir un nuevo endpoint
- C: Documentar una cabecera existente
- D: Eliminar o renombrar un campo que leen los clientes

### 2. ¿Qué cabeceras de respuesta anuncian que un endpoint está obsoleto y cuándo dejará de funcionar?

- A: Cache-Control y Expires
- B: Deprecation y Sunset
- C: Retry-After y Warning
- D: Allow y Vary

### 3. Un usuario cambia el id en /orders/123 por /orders/124 y ve el pedido de otro cliente. ¿Qué riesgo es este?

- A: Falta de rate limiting
- B: Cross-site scripting
- C: Broken object level authorization
- D: Configuración débil de TLS

### 4. Una clave de API válida de solo lectura llama a /lab/admin. ¿Qué respuesta muestra que el mínimo privilegio funciona?

- A: 403, porque la clave es conocida pero no tiene el scope admin
- B: 200, porque la clave es válida
- C: 401, porque las claves de API nunca se aceptan
- D: 404, para ocultar toda función de admin a todos los usuarios

### 5. ¿Cómo debe verificar un receptor un webhook firmado?

- A: Comprobar que la IP del remitente parece conocida
- B: Recalcular el HMAC sobre el id, el timestamp y el cuerpo crudo, comparar en tiempo constante y rechazar timestamps antiguos
- C: Interpretar primero el JSON y firmar el objeto interpretado
- D: Aceptarlo si la cabecera de firma está presente

### 6. El mismo id de evento de webhook llega dos veces. ¿Qué debe hacer el receptor?

- A: Confirmar la recepción y omitir el trabajo ya hecho para ese id
- B: Procesarlo otra vez, ya que los reintentos nunca ocurren
- C: Responder 500 para que el remitente se detenga
- D: Desactivar el webhook

### 7. ¿Por qué enviar una cabecera X-Request-ID con una solicitud?

- A: Para autenticar al cliente
- B: Para hacer la respuesta cacheable
- C: Para eludir los límites de tasa
- D: Para encontrar la misma solicitud en los logs del cliente y del servidor

### 8. Un cliente pone su token en la query string. ¿Por qué es un problema incluso con HTTPS?

- A: HTTPS no cifra las query strings
- B: Los servidores no pueden leer las query strings
- C: Las URL se escriben en logs, historiales y cabeceras Referer
- D: Los tokens en URL caducan antes

### 9. Una llamada GraphQL responde HTTP 200 con un array errors. ¿Qué debe concluir el cliente?

- A: La operación puede haber fallado; lee el array errors, no solo el estado
- B: Todo salió bien, porque el estado es 200
- C: El servidor está mal configurado
- D: La solicitud debe repetirse

### 10. Miles de clientes reintentan contra un servicio caído a los mismos intervalos fijos. ¿Qué reduce el pico?

- A: Timeouts más cortos
- B: Más reintentos por cliente
- C: Reintentar también las solicitudes POST
- D: Backoff exponencial con jitter aleatorio y un presupuesto de reintentos

### 11. Una respuesta contiene datos de la cuenta de un usuario y pasa por una CDN. ¿Qué Cache-Control encaja?

- A: public, max-age=3600
- B: s-maxage=600
- C: private, o no-store si no debe guardarse en absoluto
- D: Ninguna cabecera, para que decidan las cachés

### 12. El proveedor añade un campo nuevo a una respuesta. ¿Cómo debe reaccionar un cliente bien escrito?

- A: Fallar la validación, porque el campo es desconocido
- B: Ignorar el campo que no usa, como un lector tolerante
- C: Reintentar hasta que el campo desaparezca
- D: Cambiar a una versión antigua de la API

## Respuestas

### 1

Respuesta: D. Eliminar o renombrar un campo que leen los clientes

Eliminar o renombrar un campo rompe a quien lo lee; las adiciones son compatibles para clientes tolerantes. Los cambios que rompen exigen una versión nueva y un periodo de retirada.

Lección: [Versionado y evolución](../../modules/m04/versioning/README.es.md)

### 2

Respuesta: B. Deprecation y Sunset

Deprecation (RFC 9745) marca el recurso como obsoleto y Sunset (RFC 8594) indica la fecha en que desaparece; un Link puede apuntar a notas de migración.

Lección: [Versionado y evolución](../../modules/m04/versioning/README.es.md)

### 3

Respuesta: C. Broken object level authorization

La autenticación pasó, pero el servidor nunca comprobó que este usuario pueda leer este objeto. Comprueba la propiedad en cada acceso a un objeto.

Lección: [Riesgos comunes de seguridad en APIs](../../modules/m05/api-security-risks/README.es.md)

### 4

Respuesta: A. 403, porque la clave es conocida pero no tiene el scope admin

Quien llama está autenticado, así que 401 es incorrecto; falta el permiso, así que la respuesta es 403 y no se ejecuta nada.

Lección: [Riesgos comunes de seguridad en APIs](../../modules/m05/api-security-risks/README.es.md)

Comprobación en la Practice API, estado 403:

```bash
curl -i -H 'X-API-Key: practice-key-0001' http://127.0.0.1:8080/lab/admin
```

### 5

Respuesta: B. Recalcular el HMAC sobre el id, el timestamp y el cuerpo crudo, comparar en tiempo constante y rechazar timestamps antiguos

La firma cubre los bytes exactos recibidos; interpretar antes los cambia. Una cabecera de firma ausente se responde con 400.

Lección: [Webhooks y callbacks](../../modules/m06/webhooks/README.es.md)

Comprobación en la Practice API, estado 400:

```bash
curl -i -H 'Content-Type: application/json' -H 'Webhook-Id: evt_0001' -H 'Webhook-Timestamp: 1798200000' -d '{"type":"stock.low","productId":3,"quantity":4}' http://127.0.0.1:8080/lab/webhooks
```

### 6

Respuesta: A. Confirmar la recepción y omitir el trabajo ya hecho para ese id

La entrega es al menos una vez, así que los duplicados son normales; guarda los ids procesados y responde éxito sin repetir efectos secundarios.

Lección: [Webhooks y callbacks](../../modules/m06/webhooks/README.es.md)

### 7

Respuesta: D. Para encontrar la misma solicitud en los logs del cliente y del servidor

Un id de solicitud correlaciona una llamada entre sistemas; el recurso de trace lo devuelve con 200. No otorga ninguna autoridad.

Lección: [Request IDs, logs y observabilidad](../../modules/m06/observability/README.es.md)

Comprobación en la Practice API, estado 200:

```bash
curl -i -H 'X-Request-ID: checkout-42' http://127.0.0.1:8080/lab/trace
```

### 8

Respuesta: C. Las URL se escriben en logs, historiales y cabeceras Referer

TLS protege la URL en tránsito, pero los extremos la guardan en muchos sitios. Envía los tokens en la cabecera Authorization y ocúltalos en los logs.

Lección: [Request IDs, logs y observabilidad](../../modules/m06/observability/README.es.md)

### 9

Respuesta: A. La operación puede haber fallado; lee el array errors, no solo el estado

Muchos servidores GraphQL informan errores de campo dentro de una respuesta 200, a veces con datos parciales, así que comprobar solo el estado deja pasar fallos.

Lección: [GraphQL, gRPC y WebSockets comparados](../../modules/m07/other-api-styles/README.es.md)

### 10

Respuesta: D. Backoff exponencial con jitter aleatorio y un presupuesto de reintentos

El jitter reparte los reintentos en el tiempo y el presupuesto limita la carga extra, para que el servicio pueda recuperarse.

Lección: [Reintentos y backoff exponencial](../../modules/m06/retries-backoff/README.es.md)

### 11

Respuesta: C. private, o no-store si no debe guardarse en absoluto

Las cachés compartidas no deben guardar datos personales; private los limita al navegador del usuario y no-store no los guarda en ningún sitio. El recurso de perfil responde 200 con private, no-cache.

Lección: [Fundamentos de caché HTTP](../../modules/m06/http-caching/README.es.md)

Comprobación en la Practice API, estado 200:

```bash
curl -i http://127.0.0.1:8080/lab/cache/profile
```

### 12

Respuesta: B. Ignorar el campo que no usa, como un lector tolerante

Los clientes deben depender solo de los campos que usan, para que los proveedores puedan añadir campos sin una versión nueva. Las pruebas de contrato comprueban los campos de los que dependen los consumidores.

Lección: [Pruebas de contrato y mocks](../../modules/m07/contract-testing/README.es.md)

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Quiz Mid-level](../mid/README.es.md) · [Siguiente: Desafíos](../../challenges/README.es.md)
