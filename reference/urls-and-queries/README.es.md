# URLs y parámetros de query

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar las entradas de la categoría URLs y parámetros de query por intención, sintaxis, efecto y diferencias entre clientes

## Cómo leer esta página

Cada entrada indica su intención, su sintaxis, su efecto y las diferencias entre clientes (curl, PowerShell, urllib de Python y navegadores). Los ejemplos se ejecutan en la Inventory Practice API local en 127.0.0.1, con sus datos ficticios; inicia un servidor nuevo antes de probarlos y escribe curl.exe en Windows.

## Entradas

### Scheme, host and port

Intención: Leer las partes de una URL que eligen el servidor.

Sintaxis: `http://127.0.0.1:8080/health`

Efecto: El esquema elige el protocolo y el puerto por defecto (80 para http, 443 para https). 127.0.0.1 es loopback, así que la solicitud nunca sale de la máquina.

Diferencias entre clientes: Todos los clientes interpretan las URL igual; pon las URL entre comillas en el shell para que ? y & no se interpreten.

Ejemplo en la Practice API, estado 200:

```bash
curl -i http://127.0.0.1:8080/health
```

### Path

Intención: Nombrar el recurso en el servidor.

Sintaxis: `/products/3`

Efecto: Las rutas distinguen mayúsculas y son exactas: /products/ con barra final y /product/3 son recursos distintos, y la Practice API responde 404 a ambos.

Diferencias entre clientes: Los clientes envían la ruta tal como se escribió; algunos frameworks añaden o quitan la barra final con una redirección.

Ejemplo en la Practice API, estado 404:

```bash
curl -i http://127.0.0.1:8080/products/
```

### Query string

Intención: Pasar filtros y opciones como pares nombre=valor después de ?.

Sintaxis: `?category=storage&sort=name`

Efecto: Los pares se unen con &. Cada API decide qué nombres acepta; la Practice API responde 400 a valores desconocidos.

Diferencias entre clientes: curl -G la construye a partir de valores -d; PowerShell a partir de una hashtable en -Body en GET; urllib a partir de urlencode.

Ejemplo en la Practice API, estado 200:

```bash
curl 'http://127.0.0.1:8080/products?category=storage'
```

### Percent-encoding

Intención: Escribir caracteres reservados o no ASCII de forma segura en una URL.

Sintaxis: `?q=box%20large`

Efecto: Cada byte pasa a ser % y dos dígitos hexadecimales; se usa UTF-8 para texto no ASCII. Un espacio, & o # sin codificar cambiarían el sentido de la URL.

Diferencias entre clientes: curl --data-urlencode y urllib.parse.quote codifican por ti; un + significa espacio solo en la codificación de formulario.

Ejemplo en la Practice API, estado 200:

```bash
curl 'http://127.0.0.1:8080/products?q=box%20large'
```

### Repeated parameters

Intención: Saber que el mismo nombre puede aparecer más de una vez.

Sintaxis: `?category=tools&category=cables`

Efecto: No hay un significado estándar: algunas API toman el primero, el último o todos los valores. La Practice API rechaza las repeticiones con 400.

Diferencias entre clientes: urllib.parse.parse_qs devuelve listas; lee la documentación de la API antes de depender de las repeticiones.

Ejemplo en la Practice API, estado 400:

```bash
curl -i 'http://127.0.0.1:8080/products?category=tools&category=cables'
```

### Pagination parameters

Intención: Pedir una página de una colección a la vez.

Sintaxis: `?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19`

Efecto: limit define el tamaño de la página dentro del máximo de la API; cursor continúa donde terminó la última página. Trata el cursor como opaco.

Diferencias entre clientes: Toma la siguiente URL de la cabecera Link o del cuerpo; no cambies los otros filtros entre páginas.

Ejemplo en la Practice API, estado 200:

```bash
curl -i 'http://127.0.0.1:8080/products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19'
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Opciones de curl](../curl-options/README.es.md) · [Siguiente: Formatos de error y problem details](../problem-details/README.es.md)
