# HTTPS y certificados

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar qué protege HTTPS y por qué la verificación de certificados debe seguir activa

## Prerrequisitos

[Conceptos de OAuth 2.0 y OpenID Connect](../oauth-oidc-overview/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales y el límite de solicitudes sin usar. Toda credencial de este módulo es un ejemplo de práctica publicado que solo funciona en este servidor local; nunca la reutilices en otro sitio.

## Conceptos

HTTPS es HTTP dentro de una conexión TLS. TLS da tres garantías: confidencialidad (otros en la red no pueden leer los mensajes), integridad (no pueden cambiarlos sin que se note) y autenticación del servidor (el certificado prueba que el cliente llegó al nombre que pidió).

```text
1. DNS finds the server address.
2. TCP connects to port 443.
3. TLS handshake: the server sends its certificate chain;
   the client checks the name, the dates and a trusted issuer;
   both agree on keys.
4. HTTP messages travel encrypted inside the TLS connection.
```

Un certificado asocia un nombre de host con una clave pública y lo firma una autoridad de certificación en la que el cliente ya confía. Los clientes rechazan un certificado cuyo nombre no coincide, cuyas fechas no son válidas o cuya cadena no llega a una raíz de confianza. TLS oculta el contenido y la ruta de una solicitud, pero no el nombre del host al que se conecta el cliente ni el tamaño y el ritmo del tráfico.

## Ejemplos

La Practice API habla HTTP sin cifrar en 127.0.0.1, que nunca sale de tu máquina. Compara su respuesta con lo que verías por HTTPS: ejecuta curl con -v contra cualquier sitio HTTPS de confianza, y las líneas extra que empiezan con un asterisco muestran la versión de TLS, el titular del certificado y su emisor. Ese segundo comando no forma parte de los ejemplos comprobados.

```bash
curl -i http://127.0.0.1:8080/health
```

## Resultados esperados

La solicitud local funciona sin TLS:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.6.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 36
Cache-Control: no-store

{"apiVersion":"0.6.0","status":"ok"}
```

Por HTTPS, las mismas líneas HTTP aparecen solo después de las líneas del handshake, y curl se detiene con un error si no puede verificar el certificado.

## Errores comunes

Desactivar la verificación del certificado con -k o una opción de biblioteca para que desaparezca un error. Enviar credenciales a URLs http fuera de tu máquina. Creer que HTTPS hace confiable a un servidor; solo prueba a qué servidor llegaste. Dejar que los certificados caduquen sin darse cuenta.

## Seguridad

Nunca desactives la verificación de certificados en código real, ni siquiera temporalmente; corrige el almacén de confianza o el nombre del host. HTTP sin cifrar solo es aceptable aquí porque la Practice API escucha en la dirección de loopback.

## Actividad guiada

Abre en el navegador un sitio que uses, mira su certificado y anota el nombre del titular, el emisor y la fecha de caducidad. Luego explica cuál de las tres garantías de TLS se perdería si un cliente aceptara cualquier certificado.

## Resumen

HTTPS envuelve HTTP en TLS para lograr confidencialidad, integridad y autenticación del servidor; los certificados asocian nombres a claves mediante autoridades de confianza, y su verificación debe seguir activada.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Conceptos de OAuth 2.0 y OpenID Connect](../oauth-oidc-overview/README.es.md) · [Siguiente: Cross-Origin Resource Sharing (CORS)](../cors/README.es.md)
