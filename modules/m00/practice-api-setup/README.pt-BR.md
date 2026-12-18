# Executando a Inventory Practice API

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Iniciar, conferir e encerrar a Inventory Practice API local no endereço de loopback

## Pré-requisitos

[Instalando e conferindo o curl](../installing-curl/README.pt-BR.md), Python 3.12 ou posterior e uma cópia deste repositório no seu computador.

## Conceitos

A Inventory Practice API é um pequeno servidor que acompanha este guia. Ela usa somente a biblioteca padrão do Python, escuta em 127.0.0.1 na porta 8080 e serve produtos fictícios. Ela recarrega os dados a cada início, então nada do que você fizer é permanente.

O servidor roda em primeiro plano em um terminal e imprime uma linha de log por requisição. Mantenha esse terminal aberto e envie requisições a partir de um segundo terminal. Pare-o com Ctrl+C.

Se a porta 8080 estiver ocupada, inicie o servidor com --port e um número livre como 8081, e use essa porta em todas as URLs.

## Exemplos

Inicie o servidor a partir da pasta do repositório no macOS ou no Linux:

```bash
cd http-api-study-guide
python3 practice-api/inventory_api.py
```

No Windows, o executável do Python costuma ser python:

```powershell
cd http-api-study-guide
python practice-api/inventory_api.py
```

Depois, em um segundo terminal, confira se ele responde (curl.exe no Windows):

```bash
curl http://127.0.0.1:8080/health
```

## Resultados esperados

O primeiro terminal imprime a linha abaixo e continua rodando:

```text
Inventory Practice API 0.5.0 listening on http://127.0.0.1:8080 (Ctrl+C to stop)
```

O health check imprime `{"apiVersion":"0.5.0","status":"ok"}` e o primeiro terminal registra uma linha com GET /health e o status 200. Depois do Ctrl+C, o servidor imprime Stopped. e o mesmo comando curl não consegue conectar.

## Erros comuns

Could not listen on 127.0.0.1:8080 com uma mensagem de endereço em uso: outro programa usa a porta, então acrescente --port 8081. Comando não encontrado para python3 ou python: instale o Python 3.12 ou use o executável do seu sistema (py em algumas instalações do Windows). Rodar o curl no mesmo terminal do servidor: o servidor ocupa o primeiro plano, então abra um segundo terminal. Um proxy configurado no ambiente pode interceptar requisições de loopback: acrescente --noproxy '*' ao curl.

## Segurança

O servidor só aceita conexões do seu próprio computador e guarda dados fictícios restaurados a cada início. Pare-o quando terminar uma sessão.

## Atividade guiada

Inicie o servidor, rode o health check, pare-o com Ctrl+C e rode o health check de novo para ver o erro de conexão. Depois inicie-o com --port 8081 e repita a verificação com a nova porta.

## Resumo

Inicie a Practice API com Python em um terminal, confira /health com o curl em outro e pare-a com Ctrl+C.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Instalando e conferindo o curl](../installing-curl/README.pt-BR.md) · [Próxima: Suas primeiras requisições com curl](../first-requests/README.pt-BR.md)
