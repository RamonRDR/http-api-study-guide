# Instalando e conferindo o curl

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Instalar ou localizar o curl no Windows, macOS ou Linux e confirmar sua versão

## Pré-requisitos

[DNS, TCP e TLS em visão geral](../dns-tcp-tls-overview/README.pt-BR.md).

## Conceitos

O curl é um cliente HTTP de linha de comando disponível em todos os principais sistemas operacionais. Por padrão ele imprime o corpo da resposta, e opções como -i, -I e -v mostram mais da troca.

O Windows 10 (versão 1803 ou posterior) e o Windows 11 incluem o curl.exe. No Windows PowerShell 5.1, a palavra curl é um alias de Invoke-WebRequest, outra ferramenta, então digite sempre curl.exe lá. O macOS inclui o curl. No Linux o curl geralmente já está instalado; se não estiver, instale-o com o gerenciador de pacotes da sua distribuição.

Conferir a versão primeiro confirma que o comando digitado é o curl de verdade e mostra quais recursos ele tem.

## Exemplos

No macOS e no Linux:

```bash
curl --version
```

No Windows, no PowerShell ou no Prompt de Comando:

```powershell
curl.exe --version
```

Se o Linux disser que o comando não foi encontrado, instale-o, por exemplo no Debian ou no Ubuntu:

```bash
sudo apt install curl
```

## Resultados esperados

A primeira linha começa com a palavra curl, um número de versão como 8.5.0 e a plataforma, seguida de linhas que listam protocolos (entre eles http e https) e recursos. Qualquer curl 7.68 ou posterior basta para este guia.

## Erros comuns

Digitar curl no Windows PowerShell 5.1 e receber um erro do Invoke-WebRequest ou um pedido de parâmetro: use curl.exe. Comando não encontrado no Linux: instale o pacote. Um curl antigo de outro programa antes no PATH: veja qual roda com which curl (macOS e Linux) ou where.exe curl (Windows).

## Segurança

Instale o curl somente pelo sistema operacional ou pelo gerenciador de pacotes oficial. A verificação de versão não envia nenhuma requisição de rede.

## Atividade guiada

Rode o comando de versão do seu sistema e anote o número da versão e se http e https aparecem na linha Protocols. No Windows, rode também where.exe curl e anote o caminho do curl.exe.

## Resumo

O curl é o cliente HTTP do guia: use curl no macOS e no Linux e curl.exe no Windows, e confirme com --version.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: DNS, TCP e TLS em visão geral](../dns-tcp-tls-overview/README.pt-BR.md) · [Próxima: Executando a Inventory Practice API](../practice-api-setup/README.pt-BR.md)
