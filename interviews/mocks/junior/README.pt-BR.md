# Simulado de entrevista Junior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Fazer um simulado de entrevista Junior de 30 minutos e se autoavaliar com a rubrica

## Como fazer este simulado

Faça o simulado com uma pessoa parceira que faz o papel de quem entrevista e lê este roteiro, ou sozinho, gravando-se e respondendo em voz alta. Marque o tempo de cada etapa e siga em frente quando ele acabar. Quem é entrevistado não deve ler antes as notas O que observar nem a rubrica. Inicie uma Practice API nova (python practice-api/inventory_api.py) antes da parte prática; no Windows, digite curl.exe. O comando mostrado no roteiro é verificado pelo guia.

Quem é entrevistado também não deve ler antes as respostas modelo. Uma resposta modelo é uma boa resposta, não um texto para decorar: quando a etapa pergunta sobre a sua experiência, conte a sua própria história.

## Roteiro da entrevista

Cenário: Você está em uma entrevista para uma vaga júnior de back-end em um time pequeno que mantém uma API de estoque. Quem entrevista quer ver que você entende requisições e respostas e usa o curl com calma.

Duração: 30 minutos.

### 1. Aquecimento · 5 min

Pedido: Apresente-se em um minuto e depois explique para uma pessoa não técnica o que é uma API.

O que observar: Uma explicação curta e simples: um programa pede dados ou uma ação a outro por meio de requisições e respostas combinadas, com um exemplo do dia a dia.

Resposta modelo:

- Estudo back-end. Nos últimos meses construí uma pequena API de estoque em Python e aprendi a testá-la com curl.
- Uma API é como o garçom de um restaurante. Você não entra na cozinha: faz um pedido do cardápio, e o garçom traz o prato ou avisa que acabou.
- Com programas é igual. O aplicativo da loja pergunta ao sistema de estoque quantos cabos restam, em um formato que os dois conhecem, e recebe o número ou um erro claro.

### 2. Conceitos do banco de perguntas · 10 min

Pedido: Quem entrevista faz as três perguntas abaixo, cerca de três minutos cada, e pode usar as perguntas de acompanhamento.

Perguntas do banco:

- [Júnior 2 · Qual é a diferença entre GET e POST?](../../questions/README.pt-BR.md)
- [Júnior 4 · Qual é a diferença entre 401 Unauthorized e 403 Forbidden?](../../questions/README.pt-BR.md)
- [Júnior 7 · Qual é a diferença entre os cabeçalhos Content-Type e Accept?](../../questions/README.pt-BR.md)

O que observar: Respostas que cobrem os pontos-chave listados para cada pergunta no banco de perguntas, com os termos corretos.

### 3. Prática com curl · 12 min

Pedido: Com uma Practice API nova rodando, crie com curl um produto novo para um alicate de crimpar e depois leia-o de volta. Explique cada código de status e cabeçalho em que você se apoia.

O que observar: A requisição de criação envia JSON e recebe 201 Created com um cabeçalho Location apontando para /products/7; em seguida a pessoa pede essa URL, recebe 200 e explica por que POST era o método certo.

Resposta modelo:

- Executo o comando abaixo com -i no lugar de -s, porque quero ver a linha de status e os cabeçalhos. A opção --json envia o corpo, usa POST e define Content-Type e Accept como application/json.
- O status é 201 Created: o servidor criou um recurso. O cabeçalho Location diz onde ele está, /products/7, e o corpo mostra o produto com o id que o servidor escolheu.
- Para ler de volta, uso o endereço do Location, sem adivinhar: curl -i http://127.0.0.1:8080/products/7. O status é 200 OK e o corpo é o mesmo produto.
- POST é o certo porque acrescento um item a uma coleção e o servidor escolhe o id. POST não é idempotente, então não o repito sem pensar: aqui uma segunda requisição igual recebe 409, porque o sku já existe.

Verificação na Practice API, status 201:

```bash
curl -s --json '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### 4. Encerramento · 3 min

Pedido: Resuma o que você fez em duas frases e faça a quem entrevista uma pergunta sobre o time ou a API.

O que observar: Um resumo claro e uma pergunta genuína, por exemplo como a API é testada ou como os erros são informados.

Resposta modelo:

- Criei um produto com POST, recebi 201 e usei o cabeçalho Location para lê-lo de volta com 200. Conferi cada passo na resposta em vez de supor que funcionou.
- Minha pergunta: quando um cliente relata um erro da API de vocês, como vocês encontram aquela requisição nos logs?

## Rubrica de pontuação

Dê a cada critério uma nota de 0 a 3: 3 corresponde à descrição forte, 2 chega perto dela, 1 mostra só parte dela e 0 corresponde à descrição de precisa melhorar. Um total de 9 ou mais de 12 indica que você está pronto para este nível.

### Precisão técnica

Forte: Métodos, códigos de status e cabeçalhos são citados e usados corretamente.

Precisa melhorar: Confunde métodos ou classes de status, ou chuta sem verificar.

### Comunicação

Forte: Explica com palavras simples, pensa em voz alta e confere se foi entendido.

Precisa melhorar: Longos silêncios ou jargão sem explicação.

### Uso do curl

Forte: Escreve o comando curl sem ajuda, lê a linha de status e os cabeçalhos com -i e corrige erros a partir do corpo do erro.

Precisa melhorar: Não consegue montar a requisição, ou ignora a resposta quando ela falha.

### Atitude de aprendizado

Forte: Diz o que não sabe e como descobriria, por exemplo na documentação ou com uma requisição rápida.

Precisa melhorar: Blefa, ou desiste sem propor um próximo passo.

Depois do simulado: Anote a nota de cada critério, a pergunta que achou mais difícil e uma lição para revisar antes da próxima tentativa.

Lições: [Suas primeiras requisições com curl](../../../modules/m00/first-requests/README.pt-BR.md), [POST](../../../modules/m01/post/README.pt-BR.md), [2xx Sucesso](../../../modules/m02/success-codes/README.pt-BR.md), [Autenticação versus autorização](../../../modules/m05/authn-vs-authz/README.pt-BR.md)

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Perguntas de entrevista técnica](../../questions/README.pt-BR.md) · [Próxima: Simulado de entrevista Mid-level](../mid/README.pt-BR.md)
