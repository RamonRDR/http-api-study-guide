# Métodos seguros, idempotentes y cacheables

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Clasificar cada método como seguro, idempotente o cacheable y explicar las consecuencias

## Prerrequisitos

[DELETE y OPTIONS](../delete-and-options/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales.

## Conceptos

Un método es seguro cuando el cliente no pide ningún cambio en el servidor: GET, HEAD y OPTIONS. Un método es idempotente cuando enviar la misma solicitud varias veces tiene el mismo efecto pretendido que enviarla una vez: todos los métodos seguros, más PUT y DELETE. POST y PATCH no son idempotentes en general.

Un método es cacheable cuando sus respuestas se pueden guardar y reutilizar: GET y HEAD, y POST solo en casos raros y explícitos. Que una respuesta se guarde realmente depende de cabeceras como Cache-Control; esta API envía no-store en todo.

Estas propiedades deciden qué puede repetir un cliente automáticamente. Tras un timeout, repetir un GET o un PUT es inofensivo; repetir un POST a ciegas puede crear un duplicado.

## Ejemplos

Envía el mismo merge patch dos veces; fija un valor absoluto, así que este PATCH en particular es idempotente (macOS y Linux):

```bash
curl -s -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"quantity":10}' http://127.0.0.1:8080/products/2
curl -s -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"quantity":10}' http://127.0.0.1:8080/products/2
```

La clasificación como tabla:

```text
Method   Safe  Idempotent  Cacheable
GET      yes   yes         yes
HEAD     yes   yes         yes
OPTIONS  yes   yes         no
PUT      no    yes         no
DELETE   no    yes         no
POST     no    no          rarely
PATCH    no    no          no
```

## Resultados esperados

Los dos comandos imprimen el mismo cuerpo, `{"category":"cables","id":2,"name":"HDMI cable 2 m","priceCents":2450,"quantity":10,"sku":"CBL-002"}`, y dejan el mismo estado: la segunda solicitud no cambia nada más. Compara con la lección de POST, donde la segunda solicitud idéntica devolvió 409.

## Errores comunes

Llamar idempotente a un método porque la respuesta es la misma: la idempotencia se refiere al estado, no a la respuesta, como mostró el DELETE repetido. Suponer que PATCH nunca es idempotente: un patch que fija valores lo es, un patch que incrementa no. Usar GET para acciones con efectos secundarios, lo que rompe los reintentos seguros y la caché.

## Seguridad

Repite automáticamente solo las solicitudes idempotentes. Para POST, usa las claves de idempotencia del módulo de REST o pregunta al usuario antes de repetir.

## Actividad guiada

Para cada solicitud de este módulo, escribe si repetirla tras perder la respuesta podría causar daño. Luego explica por qué un navegador pregunta antes de reenviar un formulario que usó POST.

## Resumen

Los métodos seguros no cambian nada, los idempotentes tienen el mismo efecto al repetirse y las respuestas cacheables se pueden reutilizar; estas reglas gobiernan los reintentos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: DELETE y OPTIONS](../delete-and-options/README.es.md) · [Siguiente: Query strings y parámetros](../query-strings/README.es.md)
