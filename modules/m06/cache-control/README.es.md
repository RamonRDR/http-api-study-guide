# Directivas Cache-Control

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Elegir directivas Cache-Control para respuestas públicas, privadas y sensibles

## Prerrequisitos

[Fundamentos de caché HTTP](../http-caching/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales y contadores sin usar. Pon entre comillas las URLs con ? o &, para que el shell las pase sin cambios.

## Conceptos

Cache-Control es la cabecera de respuesta que dice a toda caché lo que puede hacer. Sus directivas se combinan: public, max-age=300 deja que cualquier caché reutilice la respuesta durante cinco minutos; private, no-cache deja que solo la caché del propio usuario la guarde y exige consultar al servidor antes de cada uso; no-store prohíbe guardarla.

```text
Directive               Meaning
public                  any cache may store it
private                 only the user's own cache may store it
no-cache                may be stored, but revalidate before every use
no-store                never store it anywhere
max-age=300             fresh for 300 seconds
s-maxage=600            freshness for shared caches only
must-revalidate         once stale, never use without revalidating
immutable               will not change while fresh; skip revalidation
```

Elige según el público y la sensibilidad. Los datos públicos que cambian poco (un catálogo, un logo) llevan public y un max-age acorde con la frecuencia de cambio. Los datos de un usuario llevan private. Las respuestas con secretos, tokens o datos personales que no deben quedar en disco llevan no-store. Cuando una respuesta varía según una cabecera de la solicitud (Accept-Encoding, Accept-Language), el servidor la indica en Vary para que las cachés guarden una copia por variante.

## Ejemplos

Compara tres políticas de la misma API: el catálogo compartido, un perfil de usuario y una respuesta de identidad autenticada. En Windows, escribe curl.exe y usa comillas dobles en las URLs y las cabeceras.

```bash
curl -i http://127.0.0.1:8080/lab/cache/catalog
curl -i http://127.0.0.1:8080/lab/cache/profile
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/whoami
```

## Resultados esperados

El catálogo tiene Cache-Control: public, max-age=300. El perfil solo puede quedar en la caché del usuario y exige revalidación:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 49
Cache-Control: private, no-cache
ETag: "profile-v1"

{"language":"en","theme":"dark","user":"learner"}
```

La respuesta autenticada devuelve `{"scheme":"Bearer","scopes":["read"],"subject":"reader"}` con Cache-Control: no-store, como todo recurso de producto de esta API.

## Errores comunes

Usar no-cache cuando se quiere decir no-store: no-cache todavía permite guardar. Poner un max-age largo en datos que cambian, de modo que los clientes siguen mostrando valores antiguos. Marcar respuestas autenticadas como public. Olvidar Vary cuando el cuerpo depende de una cabecera de la solicitud.

## Seguridad

Las cachés compartidas no reutilizan respuestas a solicitudes con cabecera Authorization salvo que la respuesta lo permita explícitamente (public, s-maxage o must-revalidate); nunca añadas esas directivas a respuestas personales. Los tokens y los datos personales merecen no-store.

## Actividad guiada

Escribe un valor de Cache-Control para cada respuesta de una tienda en línea: las imágenes de productos, la lista de precios actualizada cada hora, el carrito, la página de confirmación del pedido y la respuesta del inicio de sesión. Justifica cada elección en una frase.

## Resumen

Las directivas Cache-Control dicen quién puede guardar una respuesta, durante cuánto tiempo y si debe revalidarse; ajústalas al público y a la sensibilidad de los datos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Fundamentos de caché HTTP](../http-caching/README.es.md) · [Siguiente: ETags y solicitudes condicionales](../conditional-requests/README.es.md)
