# Secure Access Workflow: solución de referencia

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Cómo usar esta página

Termina primero tu access.md. Esta es una respuesta completa, no la única: compara los hechos y los motivos, no las palabras.

## Las seis solicitudes

| Paso y ruta | Credencial | Estado | WWW-Authenticate | Detail o respuesta |
| --- | --- | --- | --- | --- |
| 1 /lab/whoami | Ninguna | 401 | `Basic realm="practice-api", Bearer realm="practice-api"` | Send credentials to use this resource. |
| 2 /lab/whoami | Token reader | 200 | No enviado | Subject reader, scope read |
| 3 /lab/whoami | Token desconocido | 401 | `Bearer realm="practice-api", error="invalid_token"` | This token is not valid. |
| 4 /lab/admin | Token reader | 403 | `Bearer realm="practice-api", error="insufficient_scope", scope="admin"` | This credential does not have the admin scope. |
| 5 /lab/admin | Token admin | 200 | No enviado | Subject admin, scopes read y admin |
| 6 /lab/admin | Clave de API | 403 | No enviado | This credential does not have the admin scope. |

## Qué hacer con cada 401

- Paso 1: envía credenciales. No había ninguna, y la cabecera enumera los esquemas aceptados, Basic y Bearer.
- Paso 3: reemplaza las credenciales. Se envió un token, pero el servidor no lo acepta: puede ser incorrecto, estar vencido o revocado. Enviar el mismo token otra vez da la misma respuesta.

## Por qué repetir un 403 no puede funcionar

En los pasos 4 y 6 el servidor sabe quién llama y ya decidió: falta el scope admin. El token reader solo tiene read, y la clave de API tampoco tiene admin. La misma credencial siempre tiene los mismos scopes, así que la respuesta no puede cambiar. El cliente debe detenerse y pedir acceso a quien administra la API, o usar una credencial que haya recibido ese scope.

## Cómo mantener un token en secreto

- Logs: nunca registres la cabecera Authorization o X-API-Key. Cambia el valor por una palabra fija antes de escribir la línea, y nunca pongas un token en una URL.
- Historial del shell: no escribas un token real en un comando. Léelo de un archivo que solo tú puedas abrir, o del almacén de secretos de tu sistema.
- Capturas de pantalla y tickets: oculta la cabecera antes de compartir. curl -v muestra el token que enviaste.
- Si un token quedó expuesto, revócalo y crea otro. Borrar el mensaje no basta.

## Cómo reacciona un cliente ante invalid_token

1. Deja de usar el token y elimínalo de la memoria.
2. Obtén uno nuevo una sola vez: con un refresh, un nuevo inicio de sesión o el programa que emite tokens.
3. Repite la solicitud original una vez con el nuevo token.
4. Si la respuesta es 401 otra vez, detente y avisa a la persona. Un bucle de intentos puede bloquear la cuenta.

## Otras respuestas buenas

Otras formas de guardar un token sirven si lo mantienen fuera de la línea de comandos, el código, los logs y la URL. Una buena respuesta siempre separa los dos casos: un 401 trata de quién eres, un 403 trata de lo que puedes hacer.

## Navegación

[Volver al proyecto](../README.es.md)
