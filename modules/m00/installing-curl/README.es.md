# Instalar y comprobar curl

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Instalar o localizar curl en Windows, macOS o Linux y confirmar su versión

## Prerrequisitos

[DNS, TCP y TLS en visión general](../dns-tcp-tls-overview/README.es.md).

## Conceptos

curl es un cliente HTTP de línea de comandos disponible en todos los sistemas operativos principales. Por defecto imprime el cuerpo de la respuesta, y opciones como -i, -I y -v muestran más del intercambio.

Windows 10 (versión 1803 o posterior) y Windows 11 incluyen curl.exe. En Windows PowerShell 5.1, la palabra curl es un alias de Invoke-WebRequest, otra herramienta, así que escribe siempre curl.exe allí. macOS incluye curl. En Linux curl suele estar instalado; si no, instálalo con el gestor de paquetes de tu distribución.

Comprobar primero la versión confirma que el comando que escribes es el curl real y te dice qué funciones tiene.

## Ejemplos

En macOS y Linux:

```bash
curl --version
```

En Windows, en PowerShell o en el Símbolo del sistema:

```powershell
curl.exe --version
```

Si Linux informa que no encuentra el comando, instálalo, por ejemplo en Debian o Ubuntu:

```bash
sudo apt install curl
```

## Resultados esperados

La primera línea empieza con la palabra curl, un número de versión como 8.5.0 y la plataforma, seguida de líneas que enumeran protocolos (entre ellos http y https) y funciones. Cualquier curl 7.68 o posterior basta para esta guía.

## Errores comunes

Escribir curl en Windows PowerShell 5.1 y recibir un error de Invoke-WebRequest o una petición de parámetro: usa curl.exe. Comando no encontrado en Linux: instala el paquete. Un curl antiguo de otro programa antes en el PATH: revisa cuál se ejecuta con which curl (macOS y Linux) o where.exe curl (Windows).

## Seguridad

Instala curl solo desde tu sistema operativo o su gestor de paquetes oficial. La comprobación de versión no envía ninguna solicitud de red.

## Actividad guiada

Ejecuta el comando de versión de tu sistema y anota el número de versión y si http y https aparecen en la línea Protocols. En Windows, ejecuta también where.exe curl y anota la ruta de curl.exe.

## Resumen

curl es el cliente HTTP de la guía: usa curl en macOS y Linux y curl.exe en Windows, y confírmalo con --version.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: DNS, TCP y TLS en visión general](../dns-tcp-tls-overview/README.es.md) · [Siguiente: Ejecutar la Inventory Practice API](../practice-api-setup/README.es.md)
