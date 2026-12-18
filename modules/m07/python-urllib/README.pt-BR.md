# urllib do Python como cliente HTTP

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Enviar requisições e tratar respostas de erro com urllib do Python

## Pré-requisitos

[Clientes HTTP do PowerShell](../powershell-clients/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais e contadores ainda não usados. Coloque entre aspas as URLs com ? ou &, para o shell repassá-las sem mudanças.

## Conceitos

A biblioteca padrão do Python consegue chamar APIs HTTP sem instalar nada: urllib.request monta e envia requisições, json converte os corpos e urllib.error.HTTPError carrega as respostas 4xx e 5xx. Bibliotecas de terceiros populares são mais amigáveis, mas o urllib está sempre disponível, e por isso as próprias verificações deste guia o usam.

Três hábitos tornam um cliente confiável: sempre passar um timeout, enviar Accept e Content-Type explicitamente e tratar o HTTPError, que é lançado para todo 4xx e 5xx mas ainda tem o status, os cabeçalhos e o corpo com os detalhes do problema. O opener abaixo também ignora configurações de proxy, porque um proxy não alcança o seu 127.0.0.1.

## Exemplos

Salve este programa como client.py e rode-o com uma Practice API nova em execução. Ele lê um produto, lê um inexistente, cria um e o apaga de novo. Rode os comandos Python a partir da raiz do repositório; no Windows, digite py se python não for encontrado.

```python
import json
from urllib.error import HTTPError
from urllib.request import ProxyHandler, Request, build_opener

BASE = "http://127.0.0.1:8080"
opener = build_opener(ProxyHandler({}))  # local practice: ignore proxy settings


def call(method, path, body=None):
    data = None if body is None else json.dumps(body).encode("utf-8")
    headers = {"Accept": "application/json"}
    if data is not None:
        headers["Content-Type"] = "application/json"
    request = Request(BASE + path, data=data, method=method, headers=headers)
    try:
        with opener.open(request, timeout=5) as response:
            raw = response.read()
            return response.status, json.loads(raw) if raw else None
    except HTTPError as error:  # 4xx and 5xx arrive as exceptions
        with error:
            return error.code, json.loads(error.read())


status, product = call("GET", "/products/1")
print(status, product["name"], product["quantity"])
status, problem = call("GET", "/products/99")
print(status, problem["detail"])
status, created = call("POST", "/products", {"sku": "TOL-003", "name": "Cable crimper",
                                             "category": "tools", "priceCents": 2990, "quantity": 25})
print(status, created["id"], created["name"])
status, _ = call("DELETE", "/products/%d" % created["id"])
print(status)
```

```bash
python client.py
```

## Resultados esperados

Cada linha mostra o status e alguns campos:

```text
200 USB-C cable 1 m 120
404 No product has this id.
201 7 Cable crimper
204
```

O 404 não parou o programa: o HTTPError foi capturado e o corpo foi lido como detalhes do problema. O DELETE responde 204 sem corpo, então call devolve None para ele.

## Erros comuns

Esquecer o timeout, e um servidor travado bloqueia o programa para sempre. Tratar o HTTPError como fatal em vez de ler o status e o corpo. Ler o corpo duas vezes. Codificar o corpo como str em vez de bytes. Deixar um proxy do sistema interceptar requisições destinadas a 127.0.0.1.

## Segurança

Mantenha tokens fora do código-fonte: leia-os de variáveis de ambiente e nunca imprima o cabeçalho Authorization. Quando passar desta API local para serviços reais, verifique os certificados HTTPS; nunca desligue a verificação para um erro sumir.

## Atividade guiada

Amplie o client.py com uma função que lista produtos com limit=2 e segue o next até ele ser null, imprimindo cada id; depois faça o call repetir uma vez após um segundo quando receber 503. Teste o retry com /lab/flaky.

## Resumo

urllib.request, json e HTTPError bastam para um cliente JSON completo: defina um timeout, envie cabeçalhos explícitos, capture o HTTPError para 4xx e 5xx e trate corpos vazios, como no 204.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Clientes HTTP do PowerShell](../powershell-clients/README.pt-BR.md) · [Próxima: Inspecionando tráfego no DevTools do navegador](../browser-devtools/README.pt-BR.md)
