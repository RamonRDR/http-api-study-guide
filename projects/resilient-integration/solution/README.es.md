# Resilient Integration: solución de referencia

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Cómo usar esta página

Termina primero tu design.md. Esta es una respuesta completa, no la única: compara los hechos y los motivos, no las palabras.

## Qué demuestra cada comando

| Pasos | Observado | Qué demuestra |
| --- | --- | --- |
| 1, 2 | 201 dos veces, ambos con id 7; el segundo tiene Idempotent-Replayed: true | Un POST repetido con la misma clave y el mismo cuerpo crea un solo producto. |
| 3 | 422 | Una clave pertenece a una solicitud. Otro cuerpo necesita otra clave. |
| 4 | código de salida 28 de curl, sin estado | El cliente se rindió. No sabe si el servidor terminó. |
| 5, 6, 7 | 503, 503, 200 | Un fallo temporal termina si el cliente espera y vuelve a intentar. |
| 8, 9 | duplicate false, luego true | El mismo evento puede llegar dos veces, y su id muestra que es el mismo. |

## Claves de idempotencia

- El cliente crea un UUID aleatorio cuando se confirma el pedido, antes del primer intento, y lo guarda con el pedido y el cuerpo exacto.
- Cada reintento de ese pedido envía la misma clave y el mismo cuerpo, incluso después de reiniciar el cliente.
- Otro pedido, o un cuerpo cambiado, recibe una clave nueva.
- El cliente guarda la clave 24 horas y deja de reintentar antes. El límite real es el tiempo que el servidor recuerda las claves, así que confírmalo con el proveedor.

## Timeouts y reintentos

| Llamada | Timeout de conexión | Timeout total |
| --- | --- | --- |
| Leer productos | 2 s | 5 s |
| Crear un producto | 2 s | 10 s |
| Responder a un webhook | No se usa | Responder en menos de 2 s |

Estos números son un punto de partida. Ajústalos con los tiempos de respuesta que midas.

- Reintenta: errores de conexión, timeouts, 408, 429, 502, 503 y 504. Un POST se reintenta solo con su clave.
- Nunca reintentes: 400, 401, 403, 404, 409, 412, 415 y 422. La solicitud o la credencial está mal, y enviarla otra vez repite el error.
- Límite: cinco intentos en total, el primero y cuatro reintentos.
- Espera: la base es 0,5, 1, 2 y 4 segundos, con un tope de 8 segundos. El jitter elige un tiempo al azar entre cero y esa base, para que muchos clientes no vuelvan juntos.
- Con Retry-After, espera al menos el tiempo que pidió el servidor, aunque supere el tope. Si supera 60 segundos, deja el pedido para un proceso posterior.
- Tras el último intento, marca el pedido como pendiente y avisa a una persona. No inventes un resultado.

## Webhooks

1. Comprueba la firma sobre el cuerpo sin procesar y rechaza un timestamp antiguo.
2. En una sola transacción de la base de datos, inserta el Webhook-Id en una tabla con restricción de unicidad y guarda el evento en una tabla de cola.
3. Si el id ya existe, responde 200 y no hagas nada más.
4. Si es nuevo, responde 200 y deja que otro proceso atienda la cola.

Guarda el id, el tipo de evento, la hora en que llegó y si se procesó. Conserva los ids 30 días, o más si el proveedor puede repetir una entrega después. Guardar el id y el evento juntos es importante: si solo se guardara el id y el programa se detuviera, el evento se perdería.

## Secuencia de un pedido

```text
cliente                                  API de inventario
crea la clave K y la guarda con el pedido
POST /products, clave K  --------------> crea el producto 7
timeout: sin respuesta  x--------------- el 201 se pierde
espera con jitter
POST /products, clave K  --------------> encuentra K y no crea nada
                    <------------------- 201, id 7, Idempotent-Replayed: true
guarda el id 7 en el pedido

                    <------------------- webhook evt_0001, stock.low
guarda evt_0001 y el evento juntos
200  ----------------------------------> entregado
procesa el evento desde la cola

                    <------------------- webhook evt_0001 otra vez
evt_0001 ya existe: no hace nada
200  ----------------------------------> entregado
```

En el laboratorio, el timeout viene de /lab/slow y no del POST. El diagrama une ambos resultados para mostrar el caso real.

## Otras respuestas buenas

Otros números sirven si son concretos y puedes explicarlos. El diseño debe mantener cuatro ideas: una clave por operación, un timeout en cada llamada, reintentos solo para fallos temporales y con límite, y un id de evento guardado antes de procesar el evento.

## Navegación

[Volver al proyecto](../README.es.md)
