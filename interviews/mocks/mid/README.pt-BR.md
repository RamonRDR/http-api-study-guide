# Simulado de entrevista Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Fazer um simulado de entrevista Mid-level de 45 minutos e se autoavaliar com a rubrica

## Como fazer este simulado

Faça o simulado com uma pessoa parceira que faz o papel de quem entrevista e lê este roteiro, ou sozinho, gravando-se e respondendo em voz alta. Marque o tempo de cada etapa e siga em frente quando ele acabar. Quem é entrevistado não deve ler antes as notas O que observar nem a rubrica. Inicie uma Practice API nova (python practice-api/inventory_api.py) antes da parte prática; no Windows, digite curl.exe. O comando mostrado no roteiro é verificado pelo guia.

Quem é entrevistado também não deve ler antes as respostas modelo. Uma resposta modelo é uma boa resposta, não um texto para decorar: quando a etapa pergunta sobre a sua experiência, conte a sua própria história.

## Roteiro da entrevista

Cenário: Você está em uma entrevista para uma vaga de nível pleno em um time cuja API de estoque é usada por um app móvel. O app fica lento em redes ruins e às vezes mostra estoque desatualizado. Quem entrevista quer ver como você raciocina sobre cache, erros e retries.

Duração: 45 minutos.

### 1. Aquecimento · 5 min

Pedido: Descreva uma API que você construiu ou usou recentemente e um problema que teve com ela.

O que observar: Um exemplo concreto, com a causa do problema e o que foi feito a respeito.

Resposta modelo:

- Construí uma API de pedidos que uma loja pequena usa para enviar pedidos ao depósito. Minha parte foi o endpoint que recebe os pedidos.
- O problema eram pedidos duplicados. Os logs mostravam duas requisições iguais, com poucos segundos entre elas: a primeira tinha funcionado, mas a resposta se perdeu, e o cliente enviou de novo.
- Fizemos o cliente enviar uma Idempotency-Key, e o servidor agora devolve o resultado guardado para uma chave repetida. Também criamos um teste que envia a mesma requisição duas vezes. As duplicações pararam, e aceitamos o custo de guardar as chaves por um dia.

### 2. Conceitos do banco de perguntas · 12 min

Pedido: Quem entrevista faz as três perguntas abaixo, cerca de quatro minutos cada, e usa pelo menos uma pergunta de acompanhamento.

Perguntas do banco:

- [Pleno 1 · Como você paginaria uma coleção grande, e quando escolheria cursores em vez de offsets?](../../questions/README.pt-BR.md)
- [Pleno 2 · Para que servem ETags, e como as requisições condicionais as usam?](../../questions/README.pt-BR.md)
- [Pleno 5 · O que existe dentro de um JWT, e o que um servidor precisa verificar antes de confiar nele?](../../questions/README.pt-BR.md)

O que observar: Respostas que cobrem os pontos-chave do banco de perguntas e os ligam ao cenário do app móvel.

### 3. Prática com curl · 18 min

Pedido: O app baixa o catálogo a cada abertura. Com uma Practice API nova, mostre com curl como o app poderia descobrir se o catálogo mudou sem baixá-lo de novo, e explique os cabeçalhos de resposta que fazem isso funcionar.

O que observar: Uma primeira requisição mostra o ETag e o Cache-Control max-age; uma segunda envia If-None-Match com esse ETag e recebe 304 Not Modified sem corpo. A pessoa explica max-age, revalidação e o que muda para dados personalizados.

Resposta modelo:

- Primeiro peço o catálogo normalmente: curl -i http://127.0.0.1:8080/lab/cache/catalog. Recebo 200 com o corpo, um ETag com o valor catalog-v1 entre aspas duplas e Cache-Control: public, max-age=300.
- Por 300 segundos o aplicativo pode usar a cópia sem nenhuma requisição. Depois disso a cópia está vencida, não errada: o aplicativo pergunta se ela ainda vale.
- A pergunta é o comando abaixo, com o ETag guardado em If-None-Match. A resposta é 304 Not Modified sem corpo, então o aplicativo mantém a cópia e começa um novo período de 300 segundos. Se o catálogo tivesse mudado, a resposta seria 200 com o corpo novo e um ETag novo.
- Um 304 economiza o download, não a ida e volta. Em uma rede ruim eu mostraria logo a cópia guardada e revalidaria em segundo plano.
- Para dados personalizados eu usaria private, para que caches compartilhados não os guardem, ou no-store se forem sensíveis. Para o estoque, que muda rápido, usaria no-cache: a cópia pode ser guardada, mas precisa ser revalidada antes de cada uso.

Verificação na Practice API, status 304:

```bash
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

### 4. Discussão de design · 10 min

Pedido: Desenhe como o app deve enviar um ajuste de estoque em uma rede instável: a requisição, as respostas de erro e as regras de retry.

Perguntas do banco:

- [Pleno 4 · Como um cliente deve repetir requisições que falharam sem piorar a situação?](../../questions/README.pt-BR.md)
- [Pleno 8 · Como você desenharia respostas de erro consistentes, e quando usar 400 ou 422?](../../questions/README.pt-BR.md)

O que observar: Uma requisição idempotente ou uma Idempotency-Key, erros em problem details que separam 400 de 422, e retries só para falhas temporárias, com backoff, jitter e Retry-After.

Resposta modelo:

- Premissas: o aplicativo precisa funcionar sem rede por alguns minutos, e um ajuste perdido é tão ruim quanto um duplicado. Os nomes abaixo são a minha proposta, não endpoints da Practice API.
- Requisição: POST /products/3/adjustments com a mudança, como menos 2, e o motivo. O aplicativo cria uma Idempotency-Key por ajuste e salva os dois no aparelho antes de enviar. Toda tentativa, mesmo depois de reiniciar, usa a mesma chave.
- Servidor: ele salva a chave, o ajuste e a nova quantidade em uma transação. Uma chave repetida com o mesmo corpo devolve o primeiro resultado. A mesma chave com outro corpo é um erro.
- Erros: sempre application/problem+json com um type estável. 400 para JSON quebrado ou chave ausente, 404 para produto desconhecido, 409 quando o estoque ficaria negativo e 422 para um valor que quebra uma regra, citando o campo.
- Novas tentativas: só para tempo esgotado, falha de conexão, 429, 502, 503 e 504. Esperar 1, 2, 4 segundos e assim por diante, com jitter e um máximo, e obedecer ao Retry-After quando ele vier. Depois de algumas tentativas, manter o ajuste na fila e avisar que está pendente. Nos outros 4xx, parar e mostrar o que precisa ser corrigido.
- Compensação: envio a mudança e não a quantidade final. Um PUT com a quantidade final é idempotente, mas dois aparelhos poderiam se sobrescrever, então ele precisaria de If-Match. O custo da minha escolha é guardar as chaves por mais tempo do que o aplicativo pode continuar tentando.

## Rubrica de pontuação

Dê a cada critério uma nota de 0 a 3: 3 corresponde à descrição forte, 2 chega perto dela, 1 mostra só parte dela e 0 corresponde à descrição de precisa melhorar. Um total de 9 ou mais de 12 indica que você está pronto para este nível.

### Precisão técnica

Forte: Cache, requisições condicionais, erros e retries são descritos corretamente, com os códigos de status certos.

Precisa melhorar: Confunde no-cache com no-store, ou repete requisições não idempotentes às cegas.

### Comunicação

Forte: Estrutura as respostas, declara as premissas e se adapta quando quem entrevista questiona.

Precisa melhorar: Pula entre ideias ou não percebe quando uma resposta foge do cenário.

### Uso do curl

Forte: Usa o curl para provar cada afirmação, lendo cabeçalhos como ETag, Cache-Control e Retry-After.

Precisa melhorar: Descreve comportamentos sem verificá-los, ou lê errado os cabeçalhos.

### Julgamento de design

Forte: Pesa as compensações para o cliente móvel, como banda, bateria e consistência, e escolhe uma opção clara.

Precisa melhorar: Dá uma única resposta sem compensações, ou não consegue decidir.

Depois do simulado: Anote a nota de cada critério e uma decisão de design que você explicaria de outro jeito da próxima vez, com o motivo.

Lições: [Paginação](../../../modules/m04/pagination/README.pt-BR.md), [ETags e requisições condicionais](../../../modules/m06/conditional-requests/README.pt-BR.md), [Retries e backoff exponencial](../../../modules/m06/retries-backoff/README.pt-BR.md), [Projetando erros consistentes](../../../modules/m04/error-design/README.pt-BR.md)

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Simulado de entrevista Junior](../junior/README.pt-BR.md) · [Próxima: Simulado de entrevista Senior](../senior/README.pt-BR.md)
