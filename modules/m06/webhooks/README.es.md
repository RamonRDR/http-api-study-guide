# Webhooks y callbacks

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar la entrega de webhooks, las firmas y el manejo de duplicados

## Prerrequisitos

[Reintentos y backoff exponencial](../retries-backoff/README.es.md). Inicia una Practice API nueva antes de los ejemplos (Ctrl+C y vuelve a iniciarla): suponen los datos originales y contadores sin usar. Pon entre comillas las URLs con ? o &, para que el shell las pase sin cambios.

## Conceptos

Un webhook invierte la dirección habitual: en lugar de que tu cliente consulte una API una y otra vez, el proveedor envía un POST HTTP a una URL que registraste cuando ocurre un evento, como que el inventario baje o que un pago se apruebe. Tu endpoint es una pequeña API cuyo cliente es el proveedor.

```text
provider                                receiver (your API)
event happens
POST /webhooks  ----------------------> verify signature over the raw body
  Webhook-Id, Webhook-Timestamp,        reject old timestamps
  Webhook-Signature                     skip ids already processed
                <---------------------- 2xx quickly, process later
no 2xx? retry later with backoff        so duplicates will arrive
```

Cualquiera que descubra la URL puede publicar en ella, así que el proveedor firma cada entrega. Un esquema habitual es un HMAC-SHA256 sobre el id del evento, una marca de tiempo y el cuerpo en bruto, con un secreto que solo conocen el proveedor y tú. El receptor recalcula la firma sobre los bytes exactos recibidos, compara en tiempo constante y rechaza marcas de tiempo antiguas para impedir repeticiones. La entrega es al menos una vez: cuando el proveedor no recibe un 2xx a tiempo, envía el evento otra vez, así que los receptores guardan los ids procesados e ignoran los duplicados, responden rápido y hacen el trabajo lento después.

```text
signed text  evt_0001.1798200000.{"type":"stock.low","productId":3,"quantity":4}
key          practice-webhook-secret (published practice value)
signature    sha256=6f38f1604f8186a5669383221d34611e0f5a4b3aaf309baffa98b3a907e2b28f  (HMAC-SHA256, hex)
```

## Ejemplos

Haz de proveedor: entrega un evento firmado, entrégalo otra vez, entrega un cuerpo modificado con la firma antigua y entrega sin firma. El receptor de práctica comprueba la firma y el id, pero no la antigüedad de la marca de tiempo, para que estos ejemplos fijos sigan funcionando. Estos comandos están escritos para bash. PowerShell 7.3 o posterior pasa a curl.exe los valores entre comillas simples con sus comillas dobles internas intactas; Windows PowerShell 5.1 elimina esas comillas internas, así que usa Git Bash o WSL en él.

```bash
curl -i -H 'Content-Type: application/json' -H 'Webhook-Id: evt_0001' -H 'Webhook-Timestamp: 1798200000' -H 'Webhook-Signature: sha256=6f38f1604f8186a5669383221d34611e0f5a4b3aaf309baffa98b3a907e2b28f' -d '{"type":"stock.low","productId":3,"quantity":4}' http://127.0.0.1:8080/lab/webhooks
curl -i -H 'Content-Type: application/json' -H 'Webhook-Id: evt_0001' -H 'Webhook-Timestamp: 1798200000' -H 'Webhook-Signature: sha256=6f38f1604f8186a5669383221d34611e0f5a4b3aaf309baffa98b3a907e2b28f' -d '{"type":"stock.low","productId":3,"quantity":4}' http://127.0.0.1:8080/lab/webhooks
curl -i -H 'Content-Type: application/json' -H 'Webhook-Id: evt_0001' -H 'Webhook-Timestamp: 1798200000' -H 'Webhook-Signature: sha256=6f38f1604f8186a5669383221d34611e0f5a4b3aaf309baffa98b3a907e2b28f' -d '{"type":"stock.low","productId":3,"quantity":40}' http://127.0.0.1:8080/lab/webhooks
curl -i -H 'Content-Type: application/json' -H 'Webhook-Id: evt_0001' -H 'Webhook-Timestamp: 1798200000' -d '{"type":"stock.low","productId":3,"quantity":4}' http://127.0.0.1:8080/lab/webhooks
```

## Resultados esperados

La primera entrega devuelve `{"duplicate":false,"id":"evt_0001","type":"stock.low"}` y la repetición devuelve `{"duplicate":true,"id":"evt_0001","type":"stock.low"}`: el receptor reconoció el id. Cambiar un número del cuerpo rompe la firma:

```text
HTTP/1.1 403 Forbidden
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 100
Cache-Control: no-store

{"detail":"Webhook signature does not match.","status":403,"title":"Forbidden","type":"about:blank"}
```

Sin la cabecera de firma, la entrega se rechaza con 400 antes de cualquier comprobación del contenido.

## Errores comunes

Verificar la firma sobre el JSON vuelto a serializar en lugar de los bytes en bruto. Comparar firmas con una comparación de texto normal. Hacer trabajo lento antes de responder, de modo que el proveedor agota su timeout y envía duplicados. Procesar el mismo evento dos veces. Ignorar la marca de tiempo, lo que permite repetir más tarde una entrega capturada.

## Seguridad

El secreto de aquí es un dato de práctica publicado; un secreto real de webhook debe quedar fuera del código y de los logs y rotarse si se expone. Registra solo URLs de webhook que controlas, usa HTTPS y nunca apuntes un proveedor al servidor de otra persona.

## Actividad guiada

Diseña el receptor de un evento stock.low: enumera las comprobaciones en orden, el estado de cada fallo, dónde guardas los ids procesados y durante cuánto tiempo, y qué trabajo ocurre después del 2xx. Luego explica cómo una tolerancia de cinco minutos en la marca de tiempo limita los ataques de repetición.

## Resumen

Los webhooks son POST del proveedor hacia ti; verifica un HMAC sobre el cuerpo en bruto, rechaza marcas de tiempo antiguas, responde 2xx rápido y elimina duplicados por id de evento, porque las entregas se repiten.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Reintentos y backoff exponencial](../retries-backoff/README.es.md) · [Siguiente: Request IDs, logs y observabilidad](../observability/README.es.md)
