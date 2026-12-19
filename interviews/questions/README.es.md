# Preguntas de entrevista técnica

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Preparar respuestas para 24 preguntas de entrevista técnica con rúbricas

## Cómo usar estas preguntas

Lee una pregunta, tapa el resto y respóndela en voz alta en dos o tres minutos, como harías en una entrevista. Luego compara tu respuesta con los puntos clave y puntúala con la rúbrica de abajo; la respuesta modelo, el error común y la pregunta de seguimiento te ayudan a preparar el siguiente intento. Cuando un estado forma parte de la respuesta, se muestra el comando que lo devuelve en la Inventory Practice API local, comprobado por la guía.

## Rúbrica de puntuación

- 3, sólida: cubre los tres puntos clave con precisión, con un ejemplo concreto y sin caer en el error común.
- 2, buena: cubre dos puntos clave con precisión, o los tres con un pequeño desliz.
- 1, parcial: cubre un punto clave, o la respuesta es vaga o en parte incorrecta.
- 0, todavía no: omite los puntos clave o cae en el error común.

Busca una media de al menos 2 en tu nivel antes de seguir.

## Preguntas

### Junior 1 · ¿Qué ocurre entre escribir una URL https en el navegador y ver la respuesta?

Puntos clave:

- El DNS convierte el nombre del host en una dirección IP.
- Se abre una conexión TCP y se negocia TLS: el servidor demuestra su identidad con un certificado y el tráfico queda cifrado.
- El cliente envía una línea de solicitud, cabeceras y un cuerpo opcional, y el servidor responde con una línea de estado, cabeceras y un cuerpo opcional.

Respuesta modelo: El navegador separa la URL en esquema, host, puerto y ruta, resuelve el host con DNS, abre una conexión TCP al puerto 443 y hace el handshake TLS, comprobando el certificado con el nombre del host. Por esa conexión cifrada envía una solicitud como GET /ruta con cabeceras como Host y Accept; el servidor responde con un código de estado, cabeceras como Content-Type y un cuerpo, que el navegador luego muestra. Normalmente la conexión se reutiliza para las siguientes solicitudes.

Error común: Tratar HTTP, TCP y TLS como una sola cosa, o decir que el navegador solo descarga la página sin describir una solicitud y una respuesta.

Pregunta de seguimiento: ¿Cuáles de estos pasos puedes ver con curl -v y cuáles ocurren antes de que empiece HTTP?

Lecciones: [Clientes, servidores y el ciclo solicitud–respuesta](../../modules/m00/clients-and-servers/README.es.md), [DNS, TCP y TLS en visión general](../../modules/m00/dns-tcp-tls-overview/README.es.md), [Leer un intercambio HTTP crudo](../../modules/m00/reading-an-exchange/README.es.md)

### Junior 2 · ¿Cuál es la diferencia entre GET y POST?

Puntos clave:

- GET lee una representación; es seguro, idempotente y almacenable en caché, y un cuerpo no tiene significado definido.
- POST pide al servidor que procese el cuerpo, a menudo creando un recurso, y no es seguro ni idempotente.
- Ninguno oculta datos: la query string y el cuerpo son igual de visibles sin HTTPS, y las URL además terminan en logs y en el historial.

Respuesta modelo: GET obtiene datos y no debe cambiar el estado del servidor, así que clientes, cachés y rastreadores pueden repetirlo libremente. POST envía un cuerpo para que el servidor lo procese; repetirlo puede crear un segundo recurso, por eso el navegador avisa antes de reenviar un formulario. Una creación correcta responde 201 Created con una cabecera Location, como hace la Practice API al recibir un producto nuevo.

Error común: Decir que POST es más seguro que GET, o que GET no puede llevar parámetros.

Pregunta de seguimiento: ¿Qué debe hacer un cliente si un POST agota el tiempo y no sabe si el producto se creó?

Lecciones: [GET y HEAD](../../modules/m01/get-and-head/README.es.md), [POST](../../modules/m01/post/README.es.md), [Métodos seguros, idempotentes y cacheables](../../modules/m01/safe-idempotent-cacheable/README.es.md)

Comprobación en la Practice API, estado 201:

```bash
curl -s --json '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### Junior 3 · ¿Cuándo usar PUT y cuándo PATCH?

Puntos clave:

- PUT reemplaza toda la representación de la URL por la enviada, y es idempotente.
- PATCH envía solo los cambios, por ejemplo un JSON Merge Patch con los campos a actualizar.
- Un PUT con campos que faltan no es una actualización parcial: el servidor debe rechazarlo o tratar los campos ausentes como eliminados.

Respuesta modelo: Usa PUT cuando el cliente tiene la representación completa y quiere que el recurso quede exactamente igual; enviarla dos veces deja el mismo resultado. Usa PATCH para cambiar algunos campos sin reenviarlo todo; en JSON Merge Patch un campo con null significa eliminarlo. En la Practice API un PUT que envía solo quantity se rechaza con 422, porque un producto completo también necesita sku, nombre, categoría y precio.

Error común: Usar PUT para actualizaciones parciales, o afirmar que PATCH siempre es idempotente.

Pregunta de seguimiento: Da un ejemplo de PATCH que no sea idempotente.

Lecciones: [PUT y PATCH](../../modules/m01/put-and-patch/README.es.md)

Comprobación en la Practice API, estado 422:

```bash
curl -i -X PUT -H 'Content-Type: application/json' -d '{"quantity":1}' http://127.0.0.1:8080/products/1
```

### Junior 4 · ¿Cuál es la diferencia entre 401 Unauthorized y 403 Forbidden?

Puntos clave:

- 401 significa que la solicitud no tiene credenciales válidas, y la respuesta lleva una cabecera WWW-Authenticate que indica cómo autenticarse.
- 403 significa que el servidor sabe quién llama, pero esa identidad no tiene permiso para esto.
- La autenticación responde quién eres y la autorización qué puedes hacer; repetir un 403 con las mismas credenciales no sirve.

Respuesta modelo: Ambos son errores 4xx del cliente. Pese a su nombre, 401 trata de autenticación: las credenciales faltan o no son válidas, y el cliente puede reintentar con unas válidas. 403 trata de autorización: las credenciales son válidas pero no tienen el permiso. En la Practice API el token de lectura recibe 403 en el recurso de administración porque no tiene el ámbito admin.

Error común: Intercambiar los dos códigos, o devolver 401 a un usuario autenticado que no tiene el rol necesario.

Pregunta de seguimiento: ¿Cuándo puede una API responder 404 en lugar de 403 para un recurso que quien llama no puede ver?

Lecciones: [Clases de status code](../../modules/m02/status-code-classes/README.es.md), [4xx Errores del cliente](../../modules/m02/client-errors/README.es.md), [Autenticación frente a autorización](../../modules/m05/authn-vs-authz/README.es.md)

Comprobación en la Practice API, estado 403:

```bash
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/admin
```

### Junior 5 · ¿Qué significa idempotente y qué métodos HTTP lo son?

Puntos clave:

- Enviar la misma solicitud una o muchas veces tiene el mismo efecto previsto en el servidor.
- GET, HEAD, OPTIONS, PUT y DELETE son idempotentes; POST no lo es, y PATCH no lo garantiza.
- El efecto es el mismo, no la respuesta: un DELETE repetido puede recibir otro estado.

Respuesta modelo: La idempotencia es lo que permite repetir una solicitud con seguridad tras un fallo de red. Los métodos seguros como GET solo leen, así que también son idempotentes; PUT y DELETE cambian el estado, pero repetirlos no cambia nada más. En la Practice API el primer DELETE del producto 6 devuelve 204 y la repetición devuelve 404, pero en ambos casos el producto ya no existe.

Error común: Definir idempotente como devolver siempre la misma respuesta, o confundir idempotente con seguro.

Pregunta de seguimiento: ¿Cómo puede una API hacer que repetir un POST sea seguro?

Lecciones: [Métodos seguros, idempotentes y cacheables](../../modules/m01/safe-idempotent-cacheable/README.es.md), [DELETE y OPTIONS](../../modules/m01/delete-and-options/README.es.md)

Comprobación en la Practice API, estado 204:

```bash
curl -i -X DELETE http://127.0.0.1:8080/products/6
```

### Junior 6 · Una solicitud a una API falla. ¿Cómo lo investigas con curl?

Puntos clave:

- Separar un fallo de transporte, donde curl informa un error y no hay estado, de un error HTTP, donde el servidor respondió con un estado.
- Usar -i o -v para ver la línea de estado, las cabeceras y lo que realmente se envió.
- Leer el cuerpo del error, como un documento problem details, y comparar método, URL, cabeceras y Content-Type con el contrato de la API.

Respuesta modelo: Primero averigua si el servidor respondió: un error de DNS, de conexión o de tiempo agotado aparece como un código de salida de curl, sin estado. Si hay estado, ejecuta la solicitud con -i para ver cabeceras y cuerpo, o -v para ver además la solicitud que envió curl. Un 4xx apunta a la solicitud, así que revisa ruta, método, cabeceras y payload; un 5xx apunta al servidor o a un upstream. En la Practice API pedir el producto 99 devuelve 404 con un cuerpo problem details que explica que ningún producto tiene ese id.

Error común: Reintentar a ciegas o cambiar varias cosas a la vez sin leer antes el estado y el cuerpo del error.

Pregunta de seguimiento: ¿Cómo harías que un script se detenga ante errores HTTP si curl sale con 0 por defecto?

Lecciones: [Diagnosticar solicitudes fallidas](../../modules/m02/diagnosing-failures/README.es.md), [Problem Details (RFC 9457)](../../modules/m02/problem-details/README.es.md), [curl a fondo](../../modules/m07/curl-in-depth/README.es.md)

Comprobación en la Practice API, estado 404:

```bash
curl -i http://127.0.0.1:8080/products/99
```

### Junior 7 · ¿Cuál es la diferencia entre las cabeceras Content-Type y Accept?

Puntos clave:

- Content-Type describe el tipo de medio del cuerpo del mensaje que lo lleva, sea solicitud o respuesta.
- Accept es una cabecera de solicitud que lista los tipos de medio que el cliente quiere recibir, opcionalmente con pesos q.
- Un tipo de cuerpo que el servidor no sabe leer recibe 415, y un Accept que el servidor no puede atender puede recibir 406.

Respuesta modelo: Content-Type le dice a quien recibe cómo interpretar el cuerpo que llega, por ejemplo application/json; Accept le dice al servidor qué puede manejar el cliente en la respuesta. Responden preguntas distintas, así que una solicitud en JSON aún puede pedir otro tipo de respuesta. En la Practice API pedir text/csv para un producto devuelve 406, porque los productos solo existen como application/json.

Error común: Enviar Accept para describir el cuerpo de la solicitud, u olvidar Content-Type al enviar JSON.

Pregunta de seguimiento: ¿Qué Content-Type envía curl cuando usas -d sin -H, y por qué importa?

Lecciones: [Content types y negociación](../../modules/m03/content-negotiation/README.es.md), [Campos de cabecera](../../modules/m01/headers/README.es.md)

Comprobación en la Practice API, estado 406:

```bash
curl -i -H 'Accept: text/csv' http://127.0.0.1:8080/products/1
```

### Junior 8 · Compara la autenticación Basic, las claves de API y los tokens bearer. ¿Qué tienen en común?

Puntos clave:

- Basic envía usuario y contraseña codificados en Base64 en cada solicitud; Base64 es una codificación, no cifrado.
- Una clave de API suele identificar una aplicación, y un token bearer concede aquello para lo que se emitió a quien lo tenga.
- Los tres son secretos enviados en cada solicitud: necesitan HTTPS, van en cabeceras y no en URL, y deben quedar fuera de logs y del código.

Respuesta modelo: Basic es simple, pero expone una contraseña de larga duración en cada llamada, así que solo sirve sobre HTTPS y para casos de bajo riesgo. Las claves de API son fáciles de emitir y revocar por aplicación, pero suelen dar acceso amplio. Los tokens bearer pueden durar poco y tener ámbito, lo que limita el daño de una filtración. Sin ninguna credencial la Practice API responde 401 con una cabecera WWW-Authenticate que nombra los esquemas Basic y Bearer.

Error común: Llamar cifrado a Base64, o poner claves y tokens en la query string.

Pregunta de seguimiento: Un token se filtró en un archivo de log. ¿Qué haces primero?

Lecciones: [Autenticación Basic y API keys](../../modules/m05/basic-and-api-keys/README.es.md), [Bearer tokens](../../modules/m05/bearer-tokens/README.es.md), [HTTPS y certificados](../../modules/m05/https-tls/README.es.md)

Comprobación en la Practice API, estado 401:

```bash
curl -i http://127.0.0.1:8080/lab/whoami
```

### Semisénior 1 · ¿Cómo paginarías una colección grande, y cuándo elegirías cursores en lugar de offsets?

Puntos clave:

- La paginación por offset es simple y permite saltar a una página, pero los elementos se desplazan cuando cambian los datos y los offsets profundos se vuelven lentos.
- La paginación por cursor devuelve un token opaco que marca una posición en un orden estable, así que las páginas se mantienen coherentes mientras cambian los datos.
- En ambos casos el servidor limita el tamaño de página, valida los parámetros y le dice al cliente cómo obtener la página siguiente.

Respuesta modelo: Para datos pequeños o que cambian poco, limit y offset bastan y son fáciles de usar. Para colecciones grandes o con mucho movimiento, usa un cursor construido con la clave de orden y un desempate único, para que inserciones y borrados no salten ni repitan elementos y la base de datos pueda buscar directamente en vez de recorrer. Limita siempre el tamaño y rechaza valores inválidos: la Practice API responde 400 a limit=101 porque el máximo es 100.

Error común: Exponer un id crudo de la base de datos como cursor, o permitir páginas sin límite de tamaño.

Pregunta de seguimiento: ¿Cómo mantienes estable la paginación por cursor cuando el cliente también pide un orden?

Lecciones: [Paginación](../../modules/m04/pagination/README.es.md), [Filtros, ordenación y búsqueda](../../modules/m04/filtering-sorting/README.es.md)

Comprobación en la Practice API, estado 400:

```bash
curl -i 'http://127.0.0.1:8080/products?limit=101'
```

### Semisénior 2 · ¿Para qué sirven los ETag, y cómo los usan las solicitudes condicionales?

Puntos clave:

- Un ETag es un validador que identifica una versión de una representación.
- En lecturas, If-None-Match permite al servidor responder 304 Not Modified sin cuerpo cuando la copia del cliente sigue vigente.
- En escrituras, If-Match evita actualizaciones perdidas: el servidor responde 412 si la versión cambió, y puede exigir la cabecera con 428.

Respuesta modelo: El servidor envía un ETag con la representación. Un cliente o caché que ya la tiene la revalida enviando If-None-Match con ese valor y recibe 304 sin cuerpo cuando nada cambió, lo que ahorra ancho de banda. En actualizaciones, el cliente envía If-Match con la versión que editó, para que dos personas no se sobrescriban en silencio. En la Practice API el recurso de catálogo devuelve 304 cuando envías su ETag actual.

Error común: Pensar que un 304 es un error, o usar ETag solo para caché e ignorar el control de concurrencia.

Pregunta de seguimiento: ¿Cuál es la diferencia entre un ETag fuerte y uno débil?

Lecciones: [ETags y solicitudes condicionales](../../modules/m06/conditional-requests/README.es.md), [Fundamentos de caché HTTP](../../modules/m06/http-caching/README.es.md)

Comprobación en la Practice API, estado 304:

```bash
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

### Semisénior 3 · Explica no-cache, no-store, private y max-age en Cache-Control.

Puntos clave:

- no-store prohíbe guardar la respuesta en cualquier caché; no-cache permite guardarla, pero exige revalidación antes de cada reutilización.
- private limita el almacenamiento a la caché del propio usuario, mientras que public permite cachés compartidas como proxies y CDN.
- max-age da el tiempo de validez en segundos; después la caché debe revalidar, normalmente con un ETag.

Respuesta modelo: Elige según la sensibilidad y la frecuencia de cambio. Los datos sensibles, como datos de cuenta o tokens, usan no-store. Los datos personalizados pero inofensivos pueden ser private con un max-age corto. Los datos públicos que cambian poco, como un catálogo, pueden ser public con un max-age mayor y un ETag, para que las cachés revaliden a bajo costo. no-cache es la opción correcta cuando una respuesta puede guardarse pero siempre debe comprobarse antes.

Error común: Creer que no-cache significa no guardar en caché, o marcar respuestas personalizadas como public.

Pregunta de seguimiento: ¿Por qué una respuesta que cambia según la cabecera Origin o Accept-Encoding debe llevar Vary?

Lecciones: [Directivas Cache-Control](../../modules/m06/cache-control/README.es.md), [Fundamentos de caché HTTP](../../modules/m06/http-caching/README.es.md)

### Semisénior 4 · ¿Cómo debe un cliente reintentar solicitudes fallidas sin empeorar la situación?

Puntos clave:

- Reintentar solo fallos que pueden ser temporales, como tiempo agotado, 429, 502, 503 y 504, y nunca la mayoría de los otros 4xx.
- Reintentar solo solicitudes idempotentes, o hacer que un POST sea reintentable con una Idempotency-Key.
- Esperar con backoff exponencial y jitter, respetar Retry-After, limitar el número de intentos y fijar un tiempo límite en cada solicitud.

Respuesta modelo: Una política de reintentos decide qué reintentar, cuánto esperar y cuándo parar. Sin tiempo límite un cliente puede quedarse colgado para siempre; sin backoff y jitter muchos clientes reintentan en el mismo instante y sobrecargan a un servidor que ya tiene problemas. Cuando el servidor envía Retry-After, úsalo en lugar de tu propio retraso. En escrituras, una clave de idempotencia permite al servidor reconocer una solicitud repetida y devolver el resultado original en lugar de actuar dos veces.

Error común: Reintentar de inmediato en un bucle cerrado, o reintentar un POST que quizá ya funcionó.

Pregunta de seguimiento: ¿Por qué añadir jitter al backoff ayuda cuando muchos clientes fallan a la vez?

Lecciones: [Reintentos y backoff exponencial](../../modules/m06/retries-backoff/README.es.md), [Timeouts](../../modules/m06/timeouts/README.es.md), [Claves de idempotencia y reintentos seguros](../../modules/m04/idempotency-keys/README.es.md)

### Semisénior 5 · ¿Qué hay dentro de un JWT, y qué debe comprobar un servidor antes de confiar en uno?

Puntos clave:

- Un JWT tiene una cabecera, un payload de claims y una firma, cada uno codificado en Base64url; el payload lo puede leer cualquiera, no está cifrado.
- Verificar la firma con una clave y un algoritmo que el servidor eligió de antemano, y rechazar alg none.
- Comprobar los claims: exp y nbf para el tiempo, iss para el emisor, aud para esta API y los ámbitos para la acción.

Respuesta modelo: Un JWT es un conjunto firmado de claims: cualquiera puede decodificarlo, pero solo quien tiene la clave produce una firma válida. El servidor nunca debe dejar que el token elija el algoritmo, debe validar expiración, emisor y audiencia y luego autorizar la solicitud según los ámbitos. Como un JWT sigue siendo válido hasta que expira, usa tiempos de vida cortos y no pongas secretos en el payload. La Practice API responde 401 a un token cuya cabecera dice alg none.

Error común: Decir que un JWT está cifrado, o decodificar el payload sin verificar la firma.

Pregunta de seguimiento: ¿Cómo revocarías el acceso antes de que expire un JWT?

Lecciones: [JSON Web Tokens: estructura y trampas](../../modules/m05/jwt/README.es.md)

Comprobación en la Practice API, estado 401:

```bash
curl -i -H 'Authorization: Bearer eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJhdWQiOiJpbnZlbnRvcnkiLCJleHAiOjQxMDI0NDQ4MDAsImlzcyI6InByYWN0aWNlLWFwaSIsInNjb3BlIjoicmVhZCIsInN1YiI6ImxlYXJuZXIifQ.' http://127.0.0.1:8080/lab/jwt
```

### Semisénior 6 · ¿Qué es CORS, qué protege y qué es una solicitud preflight?

Puntos clave:

- CORS permite que un servidor relaje la política de mismo origen del navegador para orígenes elegidos, mediante Access-Control-Allow-Origin y cabeceras relacionadas.
- Solo lo aplican los navegadores; curl y los servidores lo ignoran, así que no es un control de acceso de la API.
- Para métodos o cabeceras más allá de los simples, el navegador envía primero un preflight OPTIONS y solo envía la solicitud real si la respuesta lo permite.

Respuesta modelo: La política de mismo origen impide que una página lea respuestas de otro origen; CORS es la forma en que la API habilita orígenes de confianza. Un preflight es una solicitud OPTIONS con Origin y Access-Control-Request-Method, y el navegador comprueba las cabeceras de permiso en la respuesta. Con credenciales el origen debe figurar exactamente, nunca con comodín. En la Practice API el preflight para DELETE devuelve 204, pero sin ninguna cabecera Access-Control-Allow, así que el navegador bloquea el DELETE.

Error común: Tratar CORS como seguridad del lado del servidor, o corregir errores permitiendo todos los orígenes con credenciales.

Pregunta de seguimiento: ¿Por qué una solicitud funciona en curl pero falla en el navegador con un error de CORS?

Lecciones: [Cross-Origin Resource Sharing (CORS)](../../modules/m05/cors/README.es.md)

Comprobación en la Practice API, estado 204:

```bash
curl -i -X OPTIONS -H 'Origin: http://localhost:3000' -H 'Access-Control-Request-Method: DELETE' http://127.0.0.1:8080/lab/cors
```

### Semisénior 7 · ¿Cómo añadirías rate limiting a una API, y cómo deben reaccionar los clientes?

Puntos clave:

- Limitar por identidad, como clave de API, usuario o dirección IP, con un algoritmo como token bucket o ventanas fijas o deslizantes.
- Cuando se alcanza el límite, responder 429 Too Many Requests con Retry-After y, opcionalmente, publicar la cuota en cabeceras de rate limit.
- Los clientes esperan lo indicado, hacen backoff y reparten sus solicitudes en lugar de reintentar de inmediato.

Respuesta modelo: El rate limiting protege la capacidad y el reparto justo entre clientes y frena abusos como el credential stuffing. Cuenta las solicitudes por cliente en un almacén compartido, para que todas las instancias vean los mismos totales, usa límites más estrictos en endpoints costosos o sensibles y devuelve 429 con Retry-After para que los clientes bien comportados sepan cuándo volver. Los clientes deben tratar 429 como una señal para ir más despacio, no como un fallo que reintentar al instante.

Error común: Contar por instancia de servidor, de modo que los límites se multiplican con las réplicas, o devolver 503 o 403 en lugar de 429.

Pregunta de seguimiento: ¿Cómo permite un token bucket ráfagas cortas manteniendo una tasa media estable?

Lecciones: [Rate limiting y protección contra abusos](../../modules/m05/rate-limiting/README.es.md), [Reintentos y backoff exponencial](../../modules/m06/retries-backoff/README.es.md)

### Semisénior 8 · ¿Cómo diseñarías respuestas de error coherentes, y cuándo usar 400 o 422?

Puntos clave:

- Usar un único formato en todas partes, como problem details de la RFC 9457 con type, title, status, detail e instance, servido como application/problem+json.
- 400 es para una solicitud que el servidor no puede interpretar o con parámetros inválidos; 422 es para un contenido bien formado que incumple reglas de validación.
- Los mensajes ayudan al cliente a corregir la solicitud, señalan el campo y nunca filtran stack traces ni detalles internos.

Respuesta modelo: Los clientes deben poder tratar cada error de la misma manera: el código de estado para la categoría, un type estable para decidir qué hacer y un detail legible. Un JSON roto o un parámetro de query inválido recibe 400; un JSON válido con un tipo incorrecto, un campo que falta o un valor fuera de rango recibe 422, idealmente nombrando el campo. En la Practice API un precio enviado como texto devuelve 422 con un detail que dice que priceCents debe ser un entero.

Error común: Devolver 200 con una marca de error en el cuerpo, o una forma de error distinta por endpoint.

Pregunta de seguimiento: ¿Cómo informarías varios campos inválidos en una sola respuesta problem details?

Lecciones: [Diseñar errores consistentes](../../modules/m04/error-design/README.es.md), [Problem Details (RFC 9457)](../../modules/m02/problem-details/README.es.md), [Validar payloads de solicitud](../../modules/m03/validating-payloads/README.es.md)

Comprobación en la Practice API, estado 422:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":"2990","quantity":25}' http://127.0.0.1:8080/products
```

### Sénior 1 · ¿Cómo evolucionas una API pública sin romper a los clientes existentes?

Puntos clave:

- Preferir cambios aditivos, como campos opcionales o endpoints nuevos; eliminar, renombrar o cambiar el significado de un campo rompe a los clientes.
- Cuando una ruptura sea inevitable, publicar una versión nueva, en la ruta, en una cabecera o en el tipo de medio, y mantener ambas un tiempo.
- Anunciar la retirada con un plazo y cabeceras como Deprecation y Sunset, y detectar rupturas pronto con pruebas de contrato.

Respuesta modelo: La mayor parte de la evolución debe ser compatible hacia atrás: los clientes ignoran campos desconocidos, así que añadir es seguro y eliminar o restringir no. Las versiones en la ruta son visibles y fáciles de enrutar; las versiones en cabecera o tipo de medio mantienen las URL estables; elige una y aplícala de forma coherente. Un cambio que rompe necesita una guía de migración, datos de uso para ver quién llama aún a la versión antigua y una fecha de retirada. Las pruebas de contrato y un diff de OpenAPI en CI frenan rupturas accidentales antes del lanzamiento.

Error común: Subir la versión con cada cambio, o cambiar el comportamiento en silencio con la misma versión.

Pregunta de seguimiento: ¿Añadir un valor nuevo a un enum es un cambio que rompe? ¿Para quién?

Lecciones: [Versionado y evolución](../../modules/m04/versioning/README.es.md), [Pruebas de contrato y mocks](../../modules/m07/contract-testing/README.es.md)

### Sénior 2 · ¿Qué riesgos de seguridad de API buscarías primero en una revisión de diseño?

Puntos clave:

- Autorización rota a nivel de objeto: cada solicitud debe comprobar que quien llama puede acceder a ese objeto concreto, no solo que está autenticado.
- Mass assignment y exposición excesiva de datos: aceptar solo los campos que el cliente puede definir y devolver solo los que puede ver.
- Autenticación rota, autorización a nivel de función, falta de rate limit y consumo inseguro de otras API.

Respuesta modelo: Empieza por la autorización, porque es la clase más común y más dañina: cambiar un id en la URL no debe revelar datos de otra persona, y las funciones de administración necesitan sus propias comprobaciones. Luego valida la entrada con un esquema estricto que rechace campos desconocidos, para que el cliente no pueda fijar id, rol o precio por su cuenta. Añade rate limit, credenciales de corta duración y logs seguros. La Practice API rechaza con 422 un producto nuevo que incluya el campo id, porque el id lo fija el servidor.

Error común: Confiar en ids ocultos o en el front end para controlar el acceso, o enlazar el JSON de la solicitud directamente con los modelos de la base de datos.

Pregunta de seguimiento: ¿Cómo probarías una API en busca de autorización rota a nivel de objeto?

Lecciones: [Riesgos comunes de seguridad en APIs](../../modules/m05/api-security-risks/README.es.md), [Describir datos con JSON Schema](../../modules/m03/json-schema/README.es.md)

Comprobación en la Practice API, estado 422:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25,"id":7}' http://127.0.0.1:8080/products
```

### Sénior 3 · ¿Cómo diseñas webhooks seguros y fiables?

Puntos clave:

- Firmar cada entrega, por ejemplo con HMAC SHA-256 sobre el id del evento, la marca de tiempo y el cuerpo en bruto, y comparar firmas en tiempo constante.
- Rechazar marcas de tiempo antiguas para impedir reenvíos maliciosos, y eliminar duplicados por id de evento, porque la entrega es al menos una vez.
- Quien recibe responde 2xx rápido y procesa después; quien envía reintenta con backoff y ofrece una forma de reenviar eventos perdidos.

Respuesta modelo: Un endpoint de webhook es una URL pública, así que quien recibe debe demostrar que cada llamada vino del remitente y es reciente: verificar la firma sobre los bytes exactos recibidos, comprobar la ventana de la marca de tiempo y registrar los ids de eventos ya procesados. Los remitentes reintentan ante fallos y tiempos agotados, así que el mismo evento puede llegar dos veces y los handlers deben ser idempotentes. En la Practice API una entrega sin la cabecera Webhook-Signature se rechaza con 400.

Error común: Verificar la firma sobre un JSON re-serializado en lugar del cuerpo en bruto, o hacer trabajo lento antes de responder.

Pregunta de seguimiento: ¿Cómo rotarías el secreto de firma del webhook sin perder entregas?

Lecciones: [Webhooks y callbacks](../../modules/m06/webhooks/README.es.md)

Comprobación en la Practice API, estado 400:

```bash
curl -i -H 'Content-Type: application/json' -H 'Webhook-Id: evt_0001' -H 'Webhook-Timestamp: 1798200000' -d '{"type":"stock.low","productId":3,"quantity":4}' http://127.0.0.1:8080/lab/webhooks
```

### Sénior 4 · Una solicitud es lenta en algún punto entre varios servicios. ¿Cómo lo haces rastreable?

Puntos clave:

- Dar un id a cada solicitud, aceptar uno entrante válido, devolverlo en la respuesta y pasarlo a cada llamada posterior.
- Escribir logs estructurados con ese id, método, ruta, estado y duración, y nunca registrar secretos ni tokens.
- Añadir métricas de tasa, errores y duración, y trazas distribuidas con spans, por ejemplo usando la cabecera traceparent.

Respuesta modelo: La correlación es el centro: un id que aparece en el mensaje de error del cliente, en los logs del gateway y en cada log de servicio permite seguir una sola solicitud. Valida los ids entrantes y reemplaza los malformados, para que un atacante no inyecte texto en los logs. Las métricas dicen que la latencia subió; las trazas dicen qué salto es lento. En la Practice API un X-Request-ID válido se acepta con 200 y vuelve en la cabecera X-Request-ID de la respuesta y en el cuerpo.

Error común: Registrar cuerpos completos y cabeceras Authorization, o crear un id nuevo en cada servicio.

Pregunta de seguimiento: ¿Sobre qué percentil de latencia pondrías alertas, y por qué no sobre la media?

Lecciones: [Request IDs, logs y observabilidad](../../modules/m06/observability/README.es.md), [Diagnosticar solicitudes fallidas](../../modules/m02/diagnosing-failures/README.es.md)

Comprobación en la Practice API, estado 200:

```bash
curl -i -H 'X-Request-ID: checkout-42' http://127.0.0.1:8080/lab/trace
```

### Sénior 5 · ¿Cuándo elegirías REST, GraphQL, gRPC o WebSockets?

Puntos clave:

- REST sobre HTTP encaja en API públicas orientadas a recursos y obtiene gratis la caché de HTTP, los códigos de estado y herramientas amplias.
- GraphQL permite a los clientes pedir exactamente los campos que necesitan entre datos relacionados, a costa de una caché más difícil y de controlar el costo de las consultas.
- gRPC encaja en llamadas internas entre servicios con contratos estrictos y streaming, y WebSockets en mensajes en tiempo real en ambos sentidos.

Respuesta modelo: Empieza por los consumidores y el tráfico. Muchos clientes externos y lecturas almacenables en caché favorecen REST. Varios front ends que necesitan formas distintas del mismo grafo favorecen GraphQL, con límites de profundidad y costo. Las llamadas entre servicios de baja latencia con clientes generados favorecen gRPC sobre HTTP/2. El envío desde el servidor y los flujos tipo chat favorecen WebSockets, o server-sent events para actualizaciones en un solo sentido. Los equipos suelen combinarlos, por ejemplo gRPC por dentro y REST en el borde.

Error común: Elegir un estilo porque está de moda, o afirmar que uno es simplemente más rápido o mejor en todos los casos.

Pregunta de seguimiento: ¿Cómo tratas errores y autorización en GraphQL, donde la mayoría de las respuestas devuelven 200?

Lecciones: [GraphQL, gRPC y WebSockets comparados](../../modules/m07/other-api-styles/README.es.md), [Principios y restricciones de REST](../../modules/m04/rest-principles/README.es.md)

### Sénior 6 · Diseña un endpoint de creación de pedidos que se pueda reintentar con seguridad. ¿Cómo funcionan las claves de idempotencia?

Puntos clave:

- El cliente genera una clave única por operación y la envía en la cabecera Idempotency-Key, reutilizándola en cada reintento.
- El servidor guarda la clave con una huella de la solicitud y la respuesta, y devuelve esa respuesta ante una repetición.
- La misma clave con otra solicitud es un error, las solicitudes simultáneas con una misma clave se serializan y las claves caducan tras un plazo.

Respuesta modelo: POST no es idempotente, así que un tiempo agotado deja al cliente sin saber si el pedido existe. Con una clave de idempotencia, la primera solicitud se procesa y su resultado se guarda de forma atómica junto con la clave; un reintento con la misma clave y el mismo cuerpo recibe la respuesta guardada en lugar de un segundo pedido. Un cuerpo distinto con la misma clave se rechaza, y un bloqueo o una restricción de unicidad resuelve dos reintentos que llegan a la vez. En la Practice API la primera solicitud con una clave crea el producto con 201.

Error común: Generar la clave en el servidor, o guardar la clave separada del resultado, de modo que una caída los deje inconsistentes.

Pregunta de seguimiento: ¿Cuánto tiempo guardarías las claves de idempotencia, y qué lo decide?

Lecciones: [Claves de idempotencia y reintentos seguros](../../modules/m04/idempotency-keys/README.es.md), [Métodos seguros, idempotentes y cacheables](../../modules/m01/safe-idempotent-cacheable/README.es.md)

Comprobación en la Practice API, estado 201:

```bash
curl -i -H 'Idempotency-Key: order-2026-0001' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### Sénior 7 · Una dependencia upstream se vuelve lenta. ¿Cómo evitas que tumbe tu API con ella?

Puntos clave:

- Fijar tiempo límite en cada llamada saliente, menor que el presupuesto de quien llama, para liberar hilos y conexiones.
- Usar circuit breaker y bulkheads para fallar rápido y aislar la dependencia lenta, y limitar los reintentos para no multiplicar la carga.
- Devolver el estado correcto: 502 para una respuesta mala del upstream, 503 con Retry-After cuando hay sobrecarga y 504 cuando el upstream agotó el tiempo.

Respuesta modelo: Una dependencia lenta es peor que una caída, porque las solicitudes se acumulan y agotan recursos. Da a cada salto un plazo que quepa en el presupuesto total, deja de llamar a la dependencia un tiempo cuando los errores superen un umbral y mantén pools separados para que una dependencia no agote a las demás. Los reintentos en cada capa multiplican el tráfico, así que reintenta en un solo lugar y con backoff. Degrada cuando sea posible, por ejemplo sirviendo datos en caché. Un gateway que deja de esperar responde 504, como muestra el laboratorio de la Practice API.

Error común: Usar tiempos límite por defecto o infinitos, o reintentar en cada capa, de modo que un fallo se convierta en muchos.

Pregunta de seguimiento: ¿Cómo elegirías el valor del tiempo límite de una llamada a una dependencia?

Lecciones: [Timeouts](../../modules/m06/timeouts/README.es.md), [Reintentos y backoff exponencial](../../modules/m06/retries-backoff/README.es.md), [5xx Errores del servidor](../../modules/m02/server-errors/README.es.md)

Comprobación en la Practice API, estado 504:

```bash
curl -i http://127.0.0.1:8080/lab/status/504
```

### Sénior 8 · ¿Qué flujos OAuth 2.0 usarías para una aplicación de página única, una app móvil y un servicio de backend, y dónde encaja OpenID Connect?

Puntos clave:

- Las apps de navegador y móviles son clientes públicos: usar el flujo authorization code con PKCE; los grants implicit y password están obsoletos.
- Un backend que llama a otro servicio en su propio nombre usa el flujo client credentials, con un secreto o clave guardados en el servidor.
- OAuth concede acceso con access tokens limitados por ámbito y audiencia; OpenID Connect añade un ID token que le dice al cliente quién es el usuario.

Respuesta modelo: OAuth 2.0 es autorización delegada: el usuario aprueba en el servidor de autorización y el cliente recibe un access token para una API y unos ámbitos definidos. Los clientes públicos no pueden guardar secretos, así que PKCE vincula el código al cliente que inició el flujo. Los servicios sin usuario usan client credentials. OIDC es la capa de identidad encima, con el ID token y un endpoint userinfo. Las API validan access tokens, nunca ID tokens, y comprueban los ámbitos en cada llamada.

Error común: Llamar a OAuth protocolo de autenticación, o enviar ID tokens a las API como si fueran access tokens.

Pregunta de seguimiento: ¿Dónde debe guardar sus tokens una aplicación de página única, y cuáles son las compensaciones?

Lecciones: [Conceptos de OAuth 2.0 y OpenID Connect](../../modules/m05/oauth-oidc-overview/README.es.md), [Bearer tokens](../../modules/m05/bearer-tokens/README.es.md)

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Desafíos](../../challenges/README.es.md) · [Siguiente: Simulacro de entrevista Junior](../mocks/junior/README.es.md)
