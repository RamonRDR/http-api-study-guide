# Simulado de entrevista Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Fazer um simulado de entrevista Senior de 60 minutos e se autoavaliar com a rubrica

## Como fazer este simulado

Faça o simulado com uma pessoa parceira que faz o papel de quem entrevista e lê este roteiro, ou sozinho, gravando-se e respondendo em voz alta. Marque o tempo de cada etapa e siga em frente quando ele acabar. Quem é entrevistado não deve ler antes as notas O que observar nem a rubrica. Inicie uma Practice API nova (python practice-api/inventory_api.py) antes da parte prática; no Windows, digite curl.exe. O comando mostrado no roteiro é verificado pelo guia.

Quem é entrevistado também não deve ler antes as respostas modelo. Uma resposta modelo é uma boa resposta, não um texto para decorar: quando a etapa pergunta sobre a sua experiência, conte a sua própria história.

## Roteiro da entrevista

Cenário: Você está em uma entrevista para uma vaga sênior. A API de estoque está virando uma plataforma pública: parceiros recebem webhooks de estoque e uma segunda versão da API está planejada. Quem entrevista quer ver como você lida com um incidente, com segurança e com design de longo prazo.

Duração: 60 minutos.

### 1. Aquecimento · 5 min

Pedido: Descreva um incidente em produção que você ajudou a resolver: o que viu primeiro, o que verificou e o que mudou depois.

O que observar: Uma história estruturada, com evidências, uma causa raiz e uma correção duradoura, não só um remendo rápido.

Resposta modelo:

- O que vi primeiro: um alerta de que 20 por cento das requisições de checkout eram respondidas com 504. Os clientes não conseguiram pagar por cerca de 25 minutos.
- O que conferi: os erros começaram dez minutos depois de uma publicação. Os traces mostravam o tempo dentro do serviço de frete, e todos os nossos workers esperavam por ele, porque a chamada nova não tinha timeout.
- O que fizemos: primeiro voltamos para a versão anterior, e o checkout se recuperou. Depois separamos o gatilho, um serviço de frete lento, da causa, uma chamada sem limite.
- O que mudou: toda chamada de saída tem timeout por padrão, o checkout mostra um frete fixo quando o serviço falha, e um teste na CI deixa a dependência lenta de propósito. Meu erro foi aprovar a revisão sem perguntar pelo timeout, então essa pergunta agora está na nossa lista de conferência.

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

Resposta modelo:

- Reproduzo antes de propor. O comando abaixo envia a mesma entrega, com id e timestamp e sem assinatura. A resposta é 400 com application/problem+json, e o detail pede uma Webhook-Signature de sha256= e 64 dígitos hexadecimais.
- Então o receptor funciona: ele recusa uma entrega que não consegue autenticar. A causa está em quem envia, no lado do parceiro. Uma assinatura presente mas errada receberia 403, o que ajuda a separar os dois casos.
- O que o parceiro muda: calcular um HMAC-SHA256 com o segredo compartilhado sobre o id, um ponto, o timestamp, um ponto e os bytes exatos do corpo. Assinar os bytes enviados, não um JSON escrito de novo depois. Após uma falha, reenviar com o mesmo id e com timestamp e assinatura novos.
- O que o nosso lado muda: publicar um exemplo com um segredo, um corpo e a assinatura esperada, para o parceiro testar por conta própria. Comparar em tempo constante, recusar timestamps com mais de cinco minutos, guardar os ids processados e responder 2xx antes do trabalho demorado. O receptor de prática não confere a idade, então em produção eu acrescentaria essa verificação.
- Implantação: nunca aceitar entregas sem assinatura nesse meio-tempo. O parceiro testa no receptor de teste, enviamos o segredo por um canal seguro, e depois ele reenvia os eventos perdidos. Os ids tornam isso seguro. Acompanho a taxa de 400 e 403 desse parceiro até ficar em zero.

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

Resposta modelo:

- Primeiro as perguntas: quantos parceiros e requisições por segundo, quais só leem, por que a versão 1 não basta e quanto tempo os parceiros precisam para mudar. Suponho 50 parceiros, uma mudança incompatível no formato do preço e parceiros que publicam uma vez por trimestre.
- Versões: /v2 no caminho, porque é fácil de ver, rotear e medir. O custo é que os endereços mudam. As duas versões compartilham as mesmas regras de negócio e diferem só na camada externa. Campos opcionais novos não criam uma versão 3, e um diff do OpenAPI na CI impede quebras acidentais.
- Descontinuação: anunciar a versão 2 com um guia de migração, manter a versão 1 por 12 meses e enviar os cabeçalhos Deprecation e Sunset. Todo mês vejo quem ainda chama a versão 1 e entro em contato. Desligo depois da data e só quando o uso é conhecido, com interrupções curtas e planejadas antes do fim.
- Autenticação: client credentials do OAuth 2.0, porque não há usuário, só o servidor do parceiro. Cada parceiro tem o seu client, tokens curtos e escopos como inventory:read e inventory:write. A API confere assinatura, emissor, audiência, expiração e escopo, e também se os dados pertencem àquele parceiro. Comparado com uma chave de API, exige um servidor de autorização, mas o acesso é curto e fácil de revogar.
- Limites: um limite por parceiro, não por endereço IP, por exemplo 10 requisições por segundo com picos curtos, e um menor para escritas. Acima dele, 429 com Retry-After. Os contadores ficam em um armazenamento compartilhado, porque há vários servidores. Se ele falhar, deixo as leituras passarem e gero um alerta.
- Observabilidade: um X-Request-ID em toda resposta, linha de log e erro, e traces entre os serviços. Métricas por versão e por parceiro: taxa, erros, latência p95 e p99, e idade do webhook mais antigo não entregue. Os alertas seguem uma meta que os parceiros conhecem, como 99,9 por cento de leituras com sucesso. Tokens e dados pessoais ficam fora dos logs.

### 5. Encerramento · 5 min

Pedido: Cite os dois maiores riscos do seu design e como você os reduziria no primeiro mês.

O que observar: Riscos honestos e específicos, com primeiros passos mensuráveis, como uma suíte de testes de contrato ou um alerta para falhas de webhook.

Resposta modelo:

- Risco 1: os parceiros não saem da versão 1, e mantemos duas versões por anos. No primeiro mês publico o guia de migração, meço o uso por parceiro e migro dois parceiros voluntários. O sinal de sucesso são dois parceiros em produção na versão 2.
- Risco 2: os webhooks falham em silêncio, e os parceiros vendem estoque que não existe. No primeiro mês crio um alerta para eventos não entregues depois de 15 minutos, um modo de reenviá-los e um endpoint em que os parceiros comparam o estoque deles com o nosso.
- Eu também diria do que não tenho certeza: o limite de 10 requisições por segundo é um palpite até eu ver um mês de tráfego real.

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
