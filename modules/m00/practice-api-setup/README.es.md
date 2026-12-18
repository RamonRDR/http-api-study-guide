# Ejecutar la Inventory Practice API

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Iniciar, comprobar y detener la Inventory Practice API local en la dirección de loopback

## Prerrequisitos

[Instalar y comprobar curl](../installing-curl/README.es.md), Python 3.12 o posterior y una copia de este repositorio en tu computadora.

## Conceptos

La Inventory Practice API es un pequeño servidor que acompaña a esta guía. Usa solo la biblioteca estándar de Python, escucha en 127.0.0.1 en el puerto 8080 y sirve productos ficticios. Recarga sus datos cada vez que se inicia, así que nada de lo que hagas es permanente.

El servidor se ejecuta en primer plano en una terminal e imprime una línea de registro por solicitud. Mantén esa terminal abierta y envía solicitudes desde una segunda terminal. Detenlo con Ctrl+C.

Si el puerto 8080 está ocupado, inicia el servidor con --port y un número libre como 8081, y usa ese puerto en todas las URLs.

## Ejemplos

Inicia el servidor desde la carpeta del repositorio en macOS o Linux:

```bash
cd http-api-study-guide
python3 practice-api/inventory_api.py
```

En Windows, el ejecutable de Python suele ser python:

```powershell
cd http-api-study-guide
python practice-api/inventory_api.py
```

Luego, en una segunda terminal, comprueba que responde (curl.exe en Windows):

```bash
curl http://127.0.0.1:8080/health
```

## Resultados esperados

La primera terminal imprime la línea de abajo y sigue en marcha:

```text
Inventory Practice API 0.1.0 listening on http://127.0.0.1:8080 (Ctrl+C to stop)
```

El health check imprime `{"apiVersion":"0.1.0","status":"ok"}` y la primera terminal registra una línea con GET /health y el estado 200. Después de Ctrl+C, el servidor imprime Stopped. y el mismo comando curl no puede conectarse.

## Errores comunes

Could not listen on 127.0.0.1:8080 con un mensaje de dirección en uso: otro programa usa el puerto, así que añade --port 8081. Comando no encontrado para python3 o python: instala Python 3.12 o usa el ejecutable de tu sistema (py en algunas instalaciones de Windows). Ejecutar curl en la misma terminal que el servidor: el servidor ocupa el primer plano, así que abre una segunda terminal. Un proxy configurado en el entorno puede interceptar solicitudes de loopback: añade --noproxy '*' a curl.

## Seguridad

El servidor solo acepta conexiones de tu propia computadora y guarda datos ficticios que se restauran en cada inicio. Detenlo cuando termines una sesión.

## Actividad guiada

Inicia el servidor, ejecuta el health check, detenlo con Ctrl+C y vuelve a ejecutar el health check para ver el error de conexión. Luego inícialo con --port 8081 y repite la comprobación con el nuevo puerto.

## Resumen

Inicia la Practice API con Python en una terminal, comprueba /health con curl en otra y detenla con Ctrl+C.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Instalar y comprobar curl](../installing-curl/README.es.md) · [Siguiente: Tus primeras solicitudes con curl](../first-requests/README.es.md)
