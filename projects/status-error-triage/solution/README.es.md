# Status & Error Triage: solución de referencia

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Cómo usar esta página

Termina primero tu triage.md. Esta es una respuesta completa, no la única: compara los hechos y los motivos, no las palabras.

## Los siete fallos

| Paso | Estado | Clase | Causa y evidencia | Quién actúa |
| --- | --- | --- | --- | --- |
| 1 | 404 | Error del cliente | La ruta /product/1 no existe: la colección es /products. El detail dice que ningún recurso coincide con la ruta. | Cliente |
| 2 | 400 | Error del cliente | category se envió dos veces. El detail dice que solo puede aparecer una vez. | Cliente |
| 3 | 415 | Error del cliente | El cuerpo se envió como text/plain. El detail pide application/json. | Cliente |
| 4 | 422 | Error del cliente | El JSON es válido, pero PUT reemplaza el producto completo y el cuerpo solo tiene quantity. El detail nombra el primer campo que falta, sku. | Cliente |
| 5 | 405 | Error del cliente | La colección no admite DELETE. La cabecera Allow enumera lo que admite. | Cliente |
| 6 | 401 | Error del cliente | La solicitud no tiene credenciales. La cabecera WWW-Authenticate las pide. | Cliente |
| 7 | 503 | Error del servidor | El servicio no está disponible por ahora. La cabecera Retry-After indica la espera: 30 segundos. | El cliente espera; quien opera el servidor investiga si continúa |

## Solicitudes corregidas

Las correcciones de los pasos 1, 2 y 6 son los tres últimos comandos del proyecto. Todas responden 200:

```bash
curl -i http://127.0.0.1:8080/products/1
curl -i 'http://127.0.0.1:8080/products?category=tools'
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/whoami
```

El paso 3 necesita el media type correcto y un producto completo. Responde 201 con Location: /products/7:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

El paso 4 tiene dos correcciones. Para cambiar solo la cantidad, usa PATCH. Para reemplazar el producto, envía PUT con todos los campos. Ambas responden 200:

```bash
curl -i -X PATCH -H 'Content-Type: application/json' -d '{"quantity":1}' http://127.0.0.1:8080/products/1
curl -i -X PUT -H 'Content-Type: application/json' -d '{"sku":"CBL-001","name":"USB-C cable 1 m","category":"cables","priceCents":1290,"quantity":1}' http://127.0.0.1:8080/products/1
```

El paso 5 no puede borrar toda la colección. Si el socio quería quitar un producto, la solicitud necesita su id. Responde 204, sin cuerpo:

```bash
curl -i -X DELETE http://127.0.0.1:8080/products/1
```

## Las cabeceras que deciden el siguiente paso

- 401, WWW-Authenticate: enumera los esquemas aceptados, Basic y Bearer. El cliente envía credenciales en uno de ellos; repetir la misma solicitud no cambia nada.
- 405, Allow: enumera GET, HEAD, POST y OPTIONS. El cliente elige uno de ellos u otro recurso.
- 503, Retry-After: el cliente espera al menos 30 segundos y envía la misma solicitud otra vez, con un límite de intentos. La solicitud no estaba mal.

## Otras respuestas buenas

Otra corrección sirve si la ejecutaste y funcionó. Reinicia el servidor antes de probar, porque POST, PUT, PATCH y DELETE cambian los datos. Cada causa debe señalar una cabecera o el problem details, no una suposición.

## Navegación

[Volver al proyecto](../README.es.md)
