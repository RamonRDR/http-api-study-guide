# Secure Access Workflow: solução de referência

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Como usar esta página

Termine primeiro o seu access.md. Esta é uma resposta completa, não a única: compare os fatos e os motivos, não as palavras.

## As seis requisições

| Passo e caminho | Credencial | Status | WWW-Authenticate | Detail ou resposta |
| --- | --- | --- | --- | --- |
| 1 /lab/whoami | Nenhuma | 401 | `Basic realm="practice-api", Bearer realm="practice-api"` | Send credentials to use this resource. |
| 2 /lab/whoami | Token reader | 200 | Não enviado | Subject reader, scope read |
| 3 /lab/whoami | Token desconhecido | 401 | `Bearer realm="practice-api", error="invalid_token"` | This token is not valid. |
| 4 /lab/admin | Token reader | 403 | `Bearer realm="practice-api", error="insufficient_scope", scope="admin"` | This credential does not have the admin scope. |
| 5 /lab/admin | Token admin | 200 | Não enviado | Subject admin, scopes read e admin |
| 6 /lab/admin | Chave de API | 403 | Não enviado | This credential does not have the admin scope. |

## O que fazer com cada 401

- Passo 1: envie credenciais. Não havia nenhuma, e o cabeçalho lista os esquemas aceitos, Basic e Bearer.
- Passo 3: troque as credenciais. Um token foi enviado, mas o servidor não o aceita: ele pode estar errado, vencido ou revogado. Enviar o mesmo token de novo dá a mesma resposta.

## Por que repetir um 403 não funciona

Nos passos 4 e 6 o servidor sabe quem está chamando e já decidiu: falta o scope admin. O token reader só tem read, e a chave de API também não tem admin. A mesma credencial sempre tem os mesmos scopes, então a resposta não muda. O cliente deve parar e pedir acesso a quem cuida da API, ou usar uma credencial que recebeu esse scope.

## Como manter um token em segredo

- Logs: nunca registre o cabeçalho Authorization ou X-API-Key. Troque o valor por uma palavra fixa antes de gravar a linha, e nunca ponha um token em uma URL.
- Histórico do shell: não digite um token real em um comando. Leia-o de um arquivo que só você pode abrir, ou do cofre de segredos do sistema.
- Capturas de tela e chamados: esconda o cabeçalho antes de compartilhar. O curl -v mostra o token que você enviou.
- Se um token foi exposto, revogue-o e crie outro. Apagar a mensagem não basta.

## Como um cliente reage a invalid_token

1. Pare de usar o token e remova-o da memória.
2. Obtenha um novo uma única vez: com um refresh, um novo login ou o programa que emite tokens.
3. Repita a requisição original uma vez com o novo token.
4. Se a resposta for 401 de novo, pare e avise a pessoa. Um laço de tentativas pode bloquear a conta.

## Outras respostas boas

Outras formas de guardar um token servem, se ele ficar fora da linha de comando, do código, dos logs e da URL. Uma boa resposta sempre separa os dois casos: um 401 trata de quem você é, um 403 trata do que você pode fazer.

## Navegação

[Voltar ao projeto](../README.pt-BR.md)
