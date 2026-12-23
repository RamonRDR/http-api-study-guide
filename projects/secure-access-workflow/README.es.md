# Secure Access Workflow

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ejercitar operaciones protegidas por token y explicar cada 401 y 403

## Prerrequisitos

[Bearer tokens](../../modules/m05/bearer-tokens/README.es.md).

Inicia una Practice API nueva (python practice-api/inventory_api.py) antes de la validación: los comandos suponen los datos originales y contadores sin usar, y se ejecutan en el orden mostrado. En Windows, escribe curl.exe; los comandos están escritos para bash, así que usa Git Bash o WSL con Windows PowerShell 5.1.

## Escenario

La revisión de seguridad de las herramientas de administración del inventario pide evidencias de que la API distingue credenciales ausentes, inválidas e insuficientes. Vas a ejercitar los recursos protegidos con las credenciales de práctica publicadas y explicar cada 401 y 403 a partir de la propia respuesta.

## Instrucciones

Ejecuta los comandos de validación en orden y completa access.md con una fila por solicitud: la credencial enviada (ninguna, token reader, token desconocido, token admin o API key), el estado, la cabecera WWW-Authenticate si la hay y el detail del problema.

Para cada 401, di si el cliente debe enviar credenciales o reemplazarlas. Para cada 403, nombra el scope que falta y explica por qué reintentar con la misma credencial no puede funcionar.

Describe cómo un cliente real mantendría un token fuera de los logs, del historial del shell y de las capturas de pantalla, y cómo reaccionaría ante error="invalid_token".

## Resultados esperados

Dos 401, dos 403 y dos éxitos:

```text
Paso   Estado   Media type
1      401      application/problem+json
2      200      application/json
3      401      application/problem+json
4      403      application/problem+json
5      200      application/json
6      403      application/problem+json
```

El token reader se acepta en /lab/whoami con `{"scheme":"Bearer","scopes":["read"],"subject":"reader"}` pero se rechaza en /lab/admin con `{"detail":"This credential does not have the admin scope.","status":403,"title":"Forbidden","type":"about:blank"}` y WWW-Authenticate: Bearer realm="practice-api", error="insufficient_scope", scope="admin". El token admin devuelve `{"scheme":"Bearer","scopes":["read","admin"],"subject":"admin"}`.

## Validación

Ejecuta estos comandos y compara cada estado y media type con la tabla de Resultados esperados. Cualquier diferencia indica que tus notas o tu entorno necesitan una segunda revisión; reinicia el servidor y ejecútalos de nuevo desde el principio.

```bash
curl -i http://127.0.0.1:8080/lab/whoami
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/whoami
curl -i -H 'Authorization: Bearer practice-token-unknown' http://127.0.0.1:8080/lab/whoami
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/admin
curl -i -H 'Authorization: Bearer practice-token-admin' http://127.0.0.1:8080/lab/admin
curl -i -H 'X-API-Key: practice-key-0001' http://127.0.0.1:8080/lab/admin
```

Cuando termines, compara tu trabajo con la [solución de referencia](solution/README.es.md).

## Rúbrica

Puntúa cada criterio como 0 (ausente), 1 (parcial) o 2 (completo); 8 o más de 10 aprueba.

- Cada solicitud está registrada con credencial, estado, WWW-Authenticate y detail.
- Cada 401 se explica como autenticación ausente o inválida, con la reacción correcta del cliente.
- Cada 403 se explica como una decisión de autorización, nombrando el scope que falta.
- El consejo sobre tokens cubre logs, historial y capturas de pantalla.
- Solo aparecen las credenciales de práctica publicadas.

## Seguridad

Trabaja solo con la Practice API local en 127.0.0.1 y sus datos ficticios. No apuntes estos comandos a servicios reales y no pegues credenciales reales en tus notas.

Los tokens y la API key de aquí son valores de práctica publicados y ficticios que solo acepta el servidor local. Nunca reutilices ese patrón para secretos reales.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Paginated Sync Client](../paginated-sync-client/README.es.md) · [Siguiente: Resilient Integration](../resilient-integration/README.es.md)
