# Rate limiting y protección contra abusos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Interpretar respuestas 429 y cabeceras de rate limit y respetar Retry-After

## Prerrequisitos

[Riesgos comunes de seguridad en APIs](../api-security-risks/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales y el límite de solicitudes sin usar. Toda credencial de este módulo es un ejemplo de práctica publicado que solo funciona en este servidor local; nunca la reutilices en otro sitio.

## Conceptos

El rate limiting limita cuántas solicitudes puede enviar un cliente en un periodo. Protege el servicio de la sobrecarga y frena abusos como adivinar contraseñas o extraer datos masivamente. Los algoritmos habituales son ventana fija, ventana deslizante y token bucket; los servicios reales cuentan por clave de API, usuario o dirección.

Cuando se alcanza el límite, el servidor responde 429 Too Many Requests, normalmente con Retry-After en segundos. Muchas APIs también informan del límite y de lo que queda en cada respuesta; esta API usa las cabeceras extendidas X-RateLimit-Limit y X-RateLimit-Remaining.

```text
Header                  Meaning here
X-RateLimit-Limit       requests allowed before blocking
X-RateLimit-Remaining   requests left
Retry-After             seconds to wait after a 429
```

Los clientes deben respetar Retry-After, reintentar con backoff exponencial y jitter aleatorio, y nunca reintentar en un bucle cerrado.

## Ejemplos

El recurso de práctica permite tres solicitudes y luego bloquea durante 60 segundos contados desde el primer rechazo. Envía la misma solicitud cuatro veces seguidas en un servidor nuevo.

```bash
curl -i http://127.0.0.1:8080/lab/limited
curl -i http://127.0.0.1:8080/lab/limited
curl -i http://127.0.0.1:8080/lab/limited
curl -i http://127.0.0.1:8080/lab/limited
```

## Resultados esperados

Las tres primeras devuelven `{"limit":3,"remaining":2}`, luego `{"limit":3,"remaining":1}` y `{"limit":3,"remaining":0}`. La cuarta se rechaza:

```text
HTTP/1.1 429 Too Many Requests
Server: InventoryPracticeAPI/0.6.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 132
Cache-Control: no-store
Retry-After: 60
X-RateLimit-Limit: 3
X-RateLimit-Remaining: 0

{"detail":"Too many requests to this resource; wait before retrying.","status":429,"title":"Too Many Requests","type":"about:blank"}
```

Espera al menos 60 segundos y la siguiente solicitud vuelve a funcionar con dos solicitudes restantes.

## Errores comunes

Reintentar un 429 de inmediato, lo que alarga el bloqueo. Ignorar Retry-After. Limitar solo por dirección IP, lo que castiga a usuarios detrás de una dirección compartida y no frena a atacantes que cambian de dirección. Contar los inicios de sesión fallidos con menos rigor que las solicitudes correctas.

## Seguridad

Nunca intentes saturar servicios reales para descubrir sus límites; eso es un ataque de denegación de servicio. Este servidor de práctica cuenta todas tus solicitudes juntas y lo olvida todo al reiniciarse.

## Actividad guiada

Escribe pseudocódigo para un cliente que llama a /lab/limited diez veces y respeta Retry-After, con backoff exponencial y jitter para los errores sin Retry-After. Luego elige límites para un endpoint de inicio de sesión y para uno de búsqueda de productos, y justifica la diferencia.

## Resumen

Los límites de solicitudes protegen los servicios; el servidor responde 429 con Retry-After cuando un cliente los supera, y los clientes bien diseñados esperan y retroceden en lugar de reintentar al momento.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Riesgos comunes de seguridad en APIs](../api-security-risks/README.es.md)
