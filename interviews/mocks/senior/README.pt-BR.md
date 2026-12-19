# Simulado de entrevista Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Fazer um simulado de entrevista Senior de 60 minutos e se autoavaliar com a rubrica

## Como fazer este simulado

Faça o simulado com uma pessoa parceira que faz o papel de quem entrevista e lê este roteiro, ou sozinho, gravando-se e respondendo em voz alta. Marque o tempo de cada etapa e siga em frente quando ele acabar. Quem é entrevistado não deve ler antes as notas O que observar nem a rubrica. Inicie uma Practice API nova (python practice-api/inventory_api.py) antes da parte prática; no Windows, digite curl.exe. O comando mostrado no roteiro é verificado pelo guia.

## Roteiro da entrevista

Cenário: Você está em uma entrevista para uma vaga sênior. A API de estoque está virando uma plataforma pública: parceiros recebem webhooks de estoque e uma segunda versão da API está planejada. Quem entrevista quer ver como você lida com um incidente, com segurança e com design de longo prazo.

Duração: 60 minutos.

### 1. Aquecimento · 5 min

Pedido: Descreva um incidente em produção que você ajudou a resolver: o que viu primeiro, o que verificou e o que mudou depois.

O que observar: Uma história estruturada, com evidências, uma causa raiz e uma correção duradoura, não só um remendo rápido.

### 2. Conceitos do banco de perguntas · 15 min

Pedido: Quem entrevista faz as três perguntas abaixo, cerca de cinco minutos cada, e insiste em pelo menos duas perguntas de acompanhamento.

Perguntas do banco:

- [Sênior 2 · Quais riscos de segurança de API você procuraria primeiro em uma revisão de design?](../../questions/README.pt-BR.md)
- [Sênior 3 · Como desenhar webhooks seguros e confiáveis?](../../questions/README.pt-BR.md)
- [Sênior 7 · Uma dependência upstream fica lenta. Como impedir que ela derrube sua API junto?](../../questions/README.pt-BR.md)

O que observar: Respostas que cobrem os pontos-chave do banco de perguntas e citam riscos, limites e modos de falha concretos.

### 3. Investigação de incidente · 15 min

Pedido: Um parceiro relata que todo webhook de estoque que ele envia ao receptor de teste da Practice API é rejeitado. Reproduza a entrega dele, que tem id e timestamp mas não tem assinatura, explique a resposta e diga o que os dois lados devem mudar.

O que observar: A entrega devolve 400 com um corpo problem details pedindo o cabeçalho Webhook-Signature. A pessoa explica a assinatura HMAC sobre o id, o timestamp e o corpo bruto, a proteção contra replay, a deduplicação por id e como implantar a correção junto com o parceiro.

Verificação na Practice API, status 400:

```bash
curl -i -H 'Content-Type: application/json' -H 'Webhook-Id: evt_0001' -H 'Webhook-Timestamp: 1798200000' -d '{"type":"stock.low","productId":3,"quantity":4}' http://127.0.0.1:8080/lab/webhooks
```

### 4. Design de sistema · 20 min

Pedido: Desenhe a versão 2 da API pública de estoque para parceiros: como ela é versionada e descontinuada, como os parceiros se autenticam, como o uso é limitado e como você vai observá-la em produção.

Perguntas do banco:

- [Sênior 1 · Como evoluir uma API pública sem quebrar os clientes existentes?](../../questions/README.pt-BR.md)
- [Sênior 4 · Uma requisição está lenta em algum ponto entre vários serviços. Como tornar isso rastreável?](../../questions/README.pt-BR.md)
- [Sênior 8 · Quais fluxos OAuth 2.0 você usaria para uma aplicação de página única, um app móvel e um serviço de backend, e onde entra o OpenID Connect?](../../questions/README.pt-BR.md)

O que observar: Uma estratégia de versionamento com prazo de descontinuação, OAuth client credentials com escopos, rate limit por parceiro com 429 e Retry-After, ids de requisição com logs estruturados, métricas e traces, e as compensações de cada escolha.

### 5. Encerramento · 5 min

Pedido: Cite os dois maiores riscos do seu design e como você os reduziria no primeiro mês.

O que observar: Riscos honestos e específicos, com primeiros passos mensuráveis, como uma suíte de testes de contrato ou um alerta para falhas de webhook.

## Rubrica de pontuação

Dê a cada critério uma nota de 0 a 3: 3 corresponde à descrição forte, 2 chega perto dela, 1 mostra só parte dela e 0 corresponde à descrição de precisa melhorar. Um total de 9 ou mais de 12 indica que você está pronto para este nível.

### Precisão técnica

Forte: As escolhas de segurança, confiabilidade e evolução são corretas e ligadas ao cenário.

Precisa melhorar: Respostas genéricas, ou um design com uma falha óbvia, como webhooks sem assinatura ou tráfego de parceiros sem limite.

### Investigação

Forte: Reproduz o problema primeiro, lê as evidências e separa causa de sintoma.

Precisa melhorar: Propõe correções antes de confirmar o que está errado.

### Compensações e liderança

Forte: Deixa as decisões explícitas, explica os custos e planeja como trazer parceiros e o time junto.

Precisa melhorar: Apresenta uma opção como obviamente certa, ou ignora migração e comunicação.

### Comunicação

Forte: Mantém a discussão estruturada dentro do tempo, confere com quem entrevista e resume as decisões.

Precisa melhorar: Fica sem tempo em detalhes, ou não reage às dicas.

Depois do simulado: Anote a nota de cada critério, o risco que deixou passar no design e como você o traria à tona mais cedo da próxima vez.

Lições: [Riscos comuns de segurança em APIs](../../../modules/m05/api-security-risks/README.pt-BR.md), [Webhooks e callbacks](../../../modules/m06/webhooks/README.pt-BR.md), [Request IDs, logs e observabilidade](../../../modules/m06/observability/README.pt-BR.md), [Versionamento e evolução](../../../modules/m04/versioning/README.pt-BR.md)

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Simulado de entrevista Mid-level](../mid/README.pt-BR.md)
