# GraphQL, gRPC y WebSockets comparados

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar REST con GraphQL, gRPC y WebSockets y elegir según el caso de uso

## Prerrequisitos

[Pruebas de contrato y mocks](../contract-testing/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales y contadores sin usar. Pon entre comillas las URLs con ? o &, para que el shell las pase sin cambios.

## Conceptos

REST sobre HTTP no es la única forma de construir una API. GraphQL expone un único endpoint al que el cliente envía una consulta que nombra exactamente los campos que quiere. gRPC define servicios y mensajes en Protocol Buffers y los llama sobre HTTP/2 con mensajes binarios compactos. Los WebSockets convierten una conexión HTTP en un canal de larga duración en el que ambos lados envían mensajes cuando quieren.

```text
Style       Transport and format            Good for
REST        HTTP methods on resources, JSON  public APIs, caching, simple tooling
GraphQL     one POST endpoint, a query       clients choosing exactly the fields they need
gRPC        HTTP/2, Protocol Buffers         fast typed calls between internal services
WebSockets  one long-lived two-way channel   live updates: chat, dashboards, games
```

Cada elección sacrifica algo. GraphQL evita pedir datos de más o de menos, pero complica la caché HTTP y el rate limiting, porque todo es un POST a una URL. gRPC es rápido y fuertemente tipado, pero necesita clientes generados y es incómodo en navegadores. Los WebSockets envían datos al instante, pero mantienen una conexión abierta por cliente y escapan de las herramientas de solicitud y respuesta que aprendiste. Muchos sistemas los combinan: REST para recursos públicos, gRPC internamente, WebSockets o server-sent events para actualizaciones en vivo.

## Ejemplos

Con REST, una página que muestra nombres y cantidades obtiene productos completos, quizá en varias solicitudes:

```bash
curl -s 'http://127.0.0.1:8080/products?limit=2'
curl -s http://127.0.0.1:8080/products/1
```

Un cliente GraphQL enviaría una sola consulta con solo los campos que necesita, y un servicio gRPC declara la llamada en un archivo .proto. Son solo ilustraciones; la Practice API habla REST:

```text
query {
  product(id: 1) { name quantity }
}
```

```text
service Inventory {
  rpc GetProduct (GetProductRequest) returns (Product);
}
message GetProductRequest { int32 id = 1; }
```

## Resultados esperados

La solicitud de la página devuelve dos productos completos con datos de paginación, y el producto individual devuelve `{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"}`: la página solo necesitaba nombre y cantidad, así que la mayoría de los campos viajó para nada. Un servidor GraphQL respondería a la consulta anterior con data.product con solo name y quantity.

## Errores comunes

Elegir un estilo porque está de moda en lugar de por las necesidades de los clientes. Suponer que GraphQL elimina la necesidad de autorización por campo. Usar WebSockets para datos que cambian una vez por hora. Exponer gRPC directamente a los navegadores sin un gateway.

## Seguridad

Todo estilo necesita las mismas protecciones: autenticación, autorización en cada campo o llamada, validación de entradas, límites de profundidad de consulta y de tamaño de mensaje, y timeouts. Un lenguaje de consulta flexible facilita enviar solicitudes costosas, así que limítalas.

## Actividad guiada

Para cada escenario elige REST, GraphQL, gRPC o WebSockets y justifícalo en dos frases: un catálogo público de productos, una pantalla de app móvil que combina productos, inventario y reseñas, un servicio de inventario llamado miles de veces por segundo por otros servicios y un panel de almacén que muestra los cambios de inventario en vivo.

## Resumen

REST, GraphQL, gRPC y WebSockets resuelven problemas distintos; elige según los clientes, la forma de los datos, el rendimiento y la necesidad de tiempo real, y mantén la seguridad y los límites en todo estilo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Pruebas de contrato y mocks](../contract-testing/README.es.md)
