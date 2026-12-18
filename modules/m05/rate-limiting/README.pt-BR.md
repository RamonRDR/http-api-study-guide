# Rate limiting e proteção contra abuso

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Interpretar respostas 429 e cabeçalhos de rate limit e respeitar o Retry-After

## Pré-requisitos

[Riscos comuns de segurança em APIs](../api-security-risks/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais e o limite de requisições ainda não usado. Toda credencial deste módulo é um exemplo de prática publicado, que só funciona neste servidor local; nunca a reutilize em outro lugar.

## Conceitos

Rate limiting limita quantas requisições um cliente pode enviar em um período. Ele protege o serviço contra sobrecarga e atrasa abusos como adivinhação de senhas ou raspagem de dados. Os algoritmos comuns são janela fixa, janela deslizante e token bucket; serviços reais contam por chave de API, usuário ou endereço.

Quando o limite é atingido, o servidor responde 429 Too Many Requests, em geral com Retry-After em segundos. Muitas APIs também informam o limite e o que resta em toda resposta; esta API usa os cabeçalhos difundidos X-RateLimit-Limit e X-RateLimit-Remaining.

```text
Header                  Meaning here
X-RateLimit-Limit       requests allowed before blocking
X-RateLimit-Remaining   requests left
Retry-After             seconds to wait after a 429
```

Os clientes devem respeitar o Retry-After, repetir com backoff exponencial e jitter aleatório e nunca repetir em um laço apertado.

## Exemplos

O recurso de prática permite três requisições e depois bloqueia por 60 segundos, contados a partir da primeira recusa. Envie a mesma requisição quatro vezes seguidas em um servidor novo.

```bash
curl -i http://127.0.0.1:8080/lab/limited
curl -i http://127.0.0.1:8080/lab/limited
curl -i http://127.0.0.1:8080/lab/limited
curl -i http://127.0.0.1:8080/lab/limited
```

## Resultados esperados

As três primeiras devolvem `{"limit":3,"remaining":2}`, depois `{"limit":3,"remaining":1}` e `{"limit":3,"remaining":0}`. A quarta é recusada:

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

Espere pelo menos 60 segundos e a próxima requisição volta a funcionar, com duas requisições restantes.

## Erros comuns

Repetir um 429 imediatamente, o que prolonga o bloqueio. Ignorar o Retry-After. Limitar só por endereço IP, o que pune usuários atrás de um endereço compartilhado e não pega atacantes que trocam de endereço. Contar logins com falha de forma menos rígida que requisições bem-sucedidas.

## Segurança

Nunca tente sobrecarregar serviços reais para descobrir seus limites; isso é um ataque de negação de serviço. Este servidor de prática conta todas as suas requisições juntas e esquece tudo ao reiniciar.

## Atividade guiada

Escreva um pseudocódigo para um cliente que chama /lab/limited dez vezes e respeita o Retry-After, com backoff exponencial e jitter para erros sem Retry-After. Depois escolha limites para um endpoint de login e para um de busca de produtos e justifique a diferença.

## Resumo

Limites de requisições protegem serviços; o servidor responde 429 com Retry-After quando um cliente passa do limite, e clientes bem-comportados esperam e recuam em vez de repetir na hora.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Riscos comuns de segurança em APIs](../api-security-risks/README.pt-BR.md)
