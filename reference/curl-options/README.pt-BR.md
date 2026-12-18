# Opções do curl

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar as entradas da categoria Opções do curl por intenção, sintaxe, efeito e diferenças entre clientes

## Como ler esta página

Cada entrada traz a intenção, a sintaxe, o efeito e as diferenças entre clientes (curl, PowerShell, urllib do Python e navegadores). Os exemplos rodam na Inventory Practice API local em 127.0.0.1, com seus dados fictícios; inicie um servidor novo antes de testá-los e digite curl.exe no Windows.

## Entradas

### -i

Intenção: Mostrar a linha de status e os cabeçalhos da resposta antes do corpo.

Sintaxe: `curl -i URL`

Efeito: O jeito mais rápido de ver status, Content-Type e cabeçalhos de cache. Use -I para enviar HEAD e receber só cabeçalhos.

Diferenças entre clientes: O PowerShell mostra cabeçalhos com Invoke-WebRequest; o urllib expõe response.status e response.headers.

Exemplo na Practice API, status 200:

```bash
curl -i http://127.0.0.1:8080/products/4
```

### -v

Intenção: Mostrar a conexão, a requisição enviada e a resposta recebida.

Sintaxe: `curl -v URL`

Efeito: Linhas marcadas com sinal de maior foram enviadas, com sinal de menor foram recebidas, e com asterisco são notas do curl. Ele imprime cabeçalhos Authorization, então oculte-os antes de compartilhar.

Diferenças entre clientes: O PowerShell tem -Verbose com menos detalhe; o urllib pode imprimir a troca com o nível de debug do http.client.

Exemplo na Practice API, status 200:

```bash
curl -v http://127.0.0.1:8080/health
```

### -X

Intenção: Definir o método da requisição.

Sintaxe: `curl -X DELETE URL`

Efeito: Só muda a palavra do método; não acrescenta corpo. O -d já implica POST, então -X POST com -d é redundante.

Diferenças entre clientes: O PowerShell usa -Method; o urllib usa Request(method=...).

Exemplo na Practice API, status 204:

```bash
curl -i -X DELETE http://127.0.0.1:8080/products/6
```

### -H

Intenção: Acrescentar ou substituir um cabeçalho da requisição.

Sintaxe: `curl -H 'Name: value' URL`

Efeito: Repita-o para vários cabeçalhos. Coloque o cabeçalho inteiro entre aspas para o shell manter espaços e aspas dentro do valor.

Diferenças entre clientes: O PowerShell usa uma hashtable em -Headers; o urllib usa Request(headers=...).

Exemplo na Practice API, status 200:

```bash
curl -i -H 'Accept: application/json' http://127.0.0.1:8080/products/1
```

### -d

Intenção: Enviar um corpo de requisição; o método vira POST.

Sintaxe: `curl -d 'name=value' URL`

Efeito: Envia codificação de formulário, a menos que você defina Content-Type. O -d remove quebras de linha de arquivos lidos com @; use --data-binary para manter os bytes exatos.

Diferenças entre clientes: O PowerShell usa -Body; o urllib usa data= com bytes.

Exemplo na Practice API, status 415:

```bash
curl -i -d sku=TOL-003 http://127.0.0.1:8080/products
```

### --json

Intenção: Enviar um corpo JSON com os cabeçalhos Content-Type e Accept de JSON.

Sintaxe: `curl --json '{...}' URL`

Efeito: Um atalho para -d com duas opções -H; disponível desde o curl 7.82. Combine com -X PATCH ou -X PUT para outros métodos.

Diferenças entre clientes: O PowerShell precisa de -ContentType 'application/json'; o urllib precisa dos dois cabeçalhos à mão.

Exemplo na Practice API, status 200:

```bash
curl -s -X PATCH --json '{"quantity":30}' http://127.0.0.1:8080/products/1
```

### -G

Intenção: Mover valores de -d e --data-urlencode para a query string de um GET.

Sintaxe: `curl -G --data-urlencode 'q=box large' URL`

Efeito: O --data-urlencode faz o percent-encoding do valor por você, então espaços e acentos ficam seguros.

Diferenças entre clientes: O PowerShell codifica uma hashtable em -Body na query em um GET; o urllib usa urllib.parse.urlencode.

Exemplo na Practice API, status 200:

```bash
curl -G --data-urlencode 'q=box large' http://127.0.0.1:8080/products
```

### -F

Intenção: Enviar um corpo multipart/form-data com campos e arquivos.

Sintaxe: `curl -F 'field=value' -F 'file=@notes.txt;type=text/plain' URL`

Efeito: O @ lê um arquivo para uma parte e ;type define seu media type. Use --form-string para valores que podem começar com @ ou sinal de menor.

Diferenças entre clientes: O PowerShell 7 usa -Form; o urllib não tem montador de multipart.

Exemplo na Practice API, status 200:

Crie notes.txt na pasta atual com este conteúdo:

```text
Cable test notes
```

```bash
curl -i -F sku=CAB-010 -F 'upload=@notes.txt;type=text/plain' http://127.0.0.1:8080/lab/echo
```

### -u

Intenção: Enviar credenciais Basic.

Sintaxe: `curl -u user:password URL`

Efeito: Omita :senha e o curl a pede, o que a mantém fora do histórico do shell. O valor é só base64, então use HTTPS fora do loopback.

Diferenças entre clientes: O PowerShell 7 usa -Authentication Basic com -Credential, além de -AllowUnencryptedAuthentication em HTTP puro; o urllib usa HTTPBasicAuthHandler.

Exemplo na Practice API, status 200:

```bash
curl -i -u learner:practice-only http://127.0.0.1:8080/lab/whoami
```

### -L

Intenção: Seguir redirecionamentos.

Sintaxe: `curl -L URL`

Efeito: Sem -L, o curl imprime o 3xx e para. O curl troca POST por GET depois de 301, 302 e 303, como navegadores, e mantém o método depois de 307 e 308.

Diferenças entre clientes: O PowerShell segue por padrão, e -MaximumRedirection 0 desliga isso; o urllib segue por padrão só em GET e HEAD, transforma um POST em GET de 301 a 303 e lança HTTPError nas demais escritas redirecionadas.

Exemplo na Practice API, status 200:

```bash
curl -L http://127.0.0.1:8080/lab/status/301
```

### --max-time

Intenção: Encerrar toda a transferência depois de alguns segundos.

Sintaxe: `curl --max-time 5 URL`

Efeito: Quando o limite é atingido o curl sai com código 28 e sem status HTTP. O --connect-timeout limita só a fase de conexão.

Diferenças entre clientes: O PowerShell usa -TimeoutSec; o urllib usa urlopen(timeout=...), que vale por operação de socket, não para a transferência toda.

Exemplo na Practice API, status 200:

```bash
curl -i --max-time 5 'http://127.0.0.1:8080/lab/slow?delayMs=2500'
```

### -o and -w

Intenção: Salvar o corpo em um arquivo e imprimir detalhes escolhidos, como o código de status.

Sintaxe: `curl -sS -o file -w '%{http_code}' URL`

Efeito: Bom para scripts: -s esconde o progresso, -S ainda mostra erros, e --fail faz 4xx e 5xx saírem com código 22.

Diferenças entre clientes: O PowerShell usa -OutFile e o StatusCode do Invoke-WebRequest; o urllib grava response.read() em um arquivo.

Exemplo na Practice API, status 200:

```bash
curl -sS -o product.json -w '%{http_code} %{content_type}\n' http://127.0.0.1:8080/products/1
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Cabeçalhos CORS](../cors/README.pt-BR.md) · [Próxima: URLs e parâmetros de query](../urls-and-queries/README.pt-BR.md)
