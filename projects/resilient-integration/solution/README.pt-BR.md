# Resilient Integration: solução de referência

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Como usar esta página

Termine primeiro o seu design.md. Esta é uma resposta completa, não a única: compare os fatos e os motivos, não as palavras.

## O que cada comando prova

| Passos | Observado | O que prova |
| --- | --- | --- |
| 1, 2 | 201 duas vezes, ambos com id 7; o segundo tem Idempotent-Replayed: true | Um POST repetido com a mesma chave e o mesmo corpo cria um só produto. |
| 3 | 422 | Uma chave pertence a uma requisição. Outro corpo precisa de outra chave. |
| 4 | código de saída 28 do curl, sem status | O cliente desistiu. Ele não sabe se o servidor terminou. |
| 5, 6, 7 | 503, 503, 200 | Uma falha temporária acaba se o cliente esperar e tentar de novo. |
| 8, 9 | duplicate false, depois true | O mesmo evento pode chegar duas vezes, e o id mostra que é o mesmo. |

## Chaves de idempotência

- O cliente cria um UUID aleatório quando o pedido é confirmado, antes da primeira tentativa, e o salva com o pedido e o corpo exato.
- Toda nova tentativa daquele pedido envia a mesma chave e o mesmo corpo, mesmo depois de o cliente reiniciar.
- Outro pedido, ou um corpo alterado, recebe uma chave nova.
- O cliente guarda a chave por 24 horas e para de tentar antes disso. O limite real é o tempo em que o servidor se lembra das chaves, então confirme com o provedor.

## Timeouts e novas tentativas

| Chamada | Timeout de conexão | Timeout total |
| --- | --- | --- |
| Ler produtos | 2 s | 5 s |
| Criar um produto | 2 s | 10 s |
| Responder a um webhook | Não se usa | Responder em menos de 2 s |

Estes números são um ponto de partida. Ajuste-os com os tempos de resposta que você medir.

- Tente de novo: erros de conexão, timeouts, 408, 429, 502, 503 e 504. Um POST só é repetido com a sua chave.
- Nunca tente de novo: 400, 401, 403, 404, 409, 412, 415 e 422. A requisição ou a credencial está errada, e enviar de novo repete o erro.
- Limite: cinco tentativas no total, a primeira e quatro repetições.
- Espera: a base é 0,5, 1, 2 e 4 segundos, com teto de 8 segundos. O jitter sorteia um tempo entre zero e essa base, para que muitos clientes não voltem juntos.
- Com Retry-After, espere pelo menos o tempo que o servidor pediu, mesmo que passe do teto. Se passar de 60 segundos, deixe o pedido para um processo posterior.
- Depois da última tentativa, marque o pedido como pendente e avise uma pessoa. Não invente um resultado.

## Webhooks

1. Confira a assinatura sobre o corpo bruto e recuse um timestamp antigo.
2. Em uma única transação do banco, insira o Webhook-Id em uma tabela com restrição de unicidade e salve o evento em uma tabela de fila.
3. Se o id já existe, responda 200 e não faça mais nada.
4. Se for novo, responda 200 e deixe outro processo cuidar da fila.

Guarde o id, o tipo do evento, a hora em que ele chegou e se foi processado. Mantenha os ids por 30 dias, ou mais, se o provedor puder repetir uma entrega depois disso. Salvar o id e o evento juntos é importante: se só o id fosse salvo e o programa parasse, o evento se perderia.

## Sequência de um pedido

```text
cliente                                  API de estoque
cria a chave K e a salva com o pedido
POST /products, chave K  --------------> cria o produto 7
timeout: sem resposta  x---------------- o 201 se perde
espera com jitter
POST /products, chave K  --------------> encontra K e não cria nada
                    <------------------- 201, id 7, Idempotent-Replayed: true
salva o id 7 no pedido

                    <------------------- webhook evt_0001, stock.low
salva evt_0001 e o evento juntos
200  ----------------------------------> entregue
processa o evento pela fila

                    <------------------- webhook evt_0001 de novo
evt_0001 já existe: não faz nada
200  ----------------------------------> entregue
```

No laboratório, o timeout vem de /lab/slow, e não do POST. O diagrama junta os dois resultados para mostrar o caso real.

## Outras respostas boas

Outros números servem, se forem concretos e você souber explicá-los. O projeto deve manter quatro ideias: uma chave por operação, um timeout em toda chamada, novas tentativas só para falhas temporárias e com limite, e um id de evento guardado antes de o evento ser processado.

## Navegação

[Voltar ao projeto](../README.pt-BR.md)
