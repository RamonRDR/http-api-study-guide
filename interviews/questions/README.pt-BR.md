# Perguntas de entrevista técnica

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Preparar respostas para 24 perguntas de entrevista técnica com rubricas

## Como usar estas perguntas

Leia uma pergunta, cubra o resto e responda em voz alta em dois a três minutos, como faria em uma entrevista. Depois compare sua resposta com os pontos-chave e dê a nota pela rubrica abaixo; a resposta modelo, o erro comum e a pergunta de acompanhamento ajudam a preparar a próxima tentativa. Quando um status faz parte da resposta, o comando que o devolve na Inventory Practice API local aparece e é verificado pelo guia.

## Rubrica de pontuação

- 3, forte: cobre os três pontos-chave com precisão, com um exemplo concreto e sem cair no erro comum.
- 2, bom: cobre dois pontos-chave com precisão, ou os três com um pequeno deslize.
- 1, parcial: cobre um ponto-chave, ou a resposta é vaga ou parcialmente errada.
- 0, ainda não: deixa de lado os pontos-chave ou cai no erro comum.

Busque uma média de pelo menos 2 no seu nível antes de seguir.

## Perguntas

### Júnior 1 · O que acontece entre digitar uma URL https no navegador e ver a resposta?

Pontos-chave:

- O DNS transforma o nome do host em um endereço IP.
- Uma conexão TCP é aberta e o TLS é negociado: o servidor prova sua identidade com um certificado e o tráfego passa a ser cifrado.
- O cliente envia uma linha de requisição, cabeçalhos e um corpo opcional, e o servidor responde com uma linha de status, cabeçalhos e um corpo opcional.

Resposta modelo: O navegador separa a URL em esquema, host, porta e caminho, resolve o host com DNS, abre uma conexão TCP na porta 443 e faz o handshake TLS, conferindo o certificado com o nome do host. Por essa conexão cifrada ele envia uma requisição como GET /caminho com cabeçalhos como Host e Accept; o servidor responde com um código de status, cabeçalhos como Content-Type e um corpo, que o navegador então exibe. Em geral a conexão é reaproveitada para as próximas requisições.

Erro comum: Tratar HTTP, TCP e TLS como uma coisa só, ou dizer que o navegador apenas baixa a página sem descrever uma requisição e uma resposta.

Pergunta de acompanhamento: Quais desses passos você consegue ver com curl -v e quais acontecem antes de o HTTP começar?

Lições: [Clientes, servidores e o ciclo requisição–resposta](../../modules/m00/clients-and-servers/README.pt-BR.md), [DNS, TCP e TLS em visão geral](../../modules/m00/dns-tcp-tls-overview/README.pt-BR.md), [Lendo uma troca HTTP crua](../../modules/m00/reading-an-exchange/README.pt-BR.md)

### Júnior 2 · Qual é a diferença entre GET e POST?

Pontos-chave:

- GET lê uma representação; é seguro, idempotente e cacheável, e um corpo não tem significado definido.
- POST pede ao servidor que processe o corpo, muitas vezes criando um recurso, e não é seguro nem idempotente.
- Nenhum dos dois esconde dados: query string e corpo ficam igualmente visíveis sem HTTPS, e URLs ainda vão parar em logs e no histórico.

Resposta modelo: GET busca dados e não deve mudar o estado do servidor, então clientes, caches e crawlers podem repeti-lo à vontade. POST envia um corpo para o servidor processar; repeti-lo pode criar um segundo recurso, e por isso o navegador avisa antes de reenviar um formulário. Uma criação bem-sucedida responde 201 Created com um cabeçalho Location, como a Practice API faz ao receber um novo produto.

Erro comum: Dizer que POST é mais seguro que GET, ou que GET não pode levar parâmetros.

Pergunta de acompanhamento: O que um cliente deve fazer se um POST estourar o tempo e ele não souber se o produto foi criado?

Lições: [GET e HEAD](../../modules/m01/get-and-head/README.pt-BR.md), [POST](../../modules/m01/post/README.pt-BR.md), [Métodos seguros, idempotentes e cacheáveis](../../modules/m01/safe-idempotent-cacheable/README.pt-BR.md)

Verificação na Practice API, status 201:

```bash
curl -s --json '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### Júnior 3 · Quando usar PUT e quando usar PATCH?

Pontos-chave:

- PUT substitui toda a representação na URL pela que foi enviada, e é idempotente.
- PATCH envia só as mudanças, por exemplo um JSON Merge Patch com os campos a atualizar.
- Um PUT com campos faltando não é uma atualização parcial: o servidor deve rejeitá-lo ou tratar os campos ausentes como removidos.

Resposta modelo: Use PUT quando o cliente tem a representação completa e quer que o recurso fique exatamente igual a ela; enviá-la duas vezes deixa o mesmo resultado. Use PATCH para mudar alguns campos sem reenviar tudo; no JSON Merge Patch um campo com null significa removê-lo. Na Practice API um PUT que envia só quantity é rejeitado com 422, porque um produto completo também precisa de sku, nome, categoria e preço.

Erro comum: Usar PUT para atualizações parciais, ou afirmar que PATCH é sempre idempotente.

Pergunta de acompanhamento: Dê um exemplo de PATCH que não seja idempotente.

Lições: [PUT e PATCH](../../modules/m01/put-and-patch/README.pt-BR.md)

Verificação na Practice API, status 422:

```bash
curl -i -X PUT -H 'Content-Type: application/json' -d '{"quantity":1}' http://127.0.0.1:8080/products/1
```

### Júnior 4 · Qual é a diferença entre 401 Unauthorized e 403 Forbidden?

Pontos-chave:

- 401 significa que a requisição não tem credenciais válidas, e a resposta traz um cabeçalho WWW-Authenticate dizendo como autenticar.
- 403 significa que o servidor sabe quem é o chamador, mas essa identidade não tem permissão para isso.
- Autenticação responde quem você é e autorização responde o que você pode fazer; repetir um 403 com as mesmas credenciais não adianta.

Resposta modelo: Ambos são erros 4xx do cliente. Apesar do nome, 401 trata de autenticação: as credenciais estão ausentes ou inválidas, e o cliente pode tentar de novo com credenciais válidas. 403 trata de autorização: as credenciais são válidas, mas não têm a permissão. Na Practice API o token de leitura recebe 403 no recurso de administração porque não tem o escopo admin.

Erro comum: Trocar os dois códigos, ou devolver 401 para um usuário autenticado que não tem o papel necessário.

Pergunta de acompanhamento: Quando uma API pode responder 404 em vez de 403 para um recurso que o chamador não pode ver?

Lições: [Classes de status code](../../modules/m02/status-code-classes/README.pt-BR.md), [4xx Erros do cliente](../../modules/m02/client-errors/README.pt-BR.md), [Autenticação versus autorização](../../modules/m05/authn-vs-authz/README.pt-BR.md)

Verificação na Practice API, status 403:

```bash
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/admin
```

### Júnior 5 · O que significa idempotente e quais métodos HTTP são idempotentes?

Pontos-chave:

- Enviar a mesma requisição uma ou várias vezes tem o mesmo efeito pretendido no servidor.
- GET, HEAD, OPTIONS, PUT e DELETE são idempotentes; POST não é, e PATCH não tem essa garantia.
- O efeito é o mesmo, não a resposta: um DELETE repetido pode receber outro status.

Resposta modelo: Idempotência é o que torna seguro repetir uma requisição depois de uma falha de rede. Métodos seguros como GET só leem, então também são idempotentes; PUT e DELETE mudam o estado, mas repeti-los não muda mais nada. Na Practice API o primeiro DELETE do produto 6 devolve 204 e a repetição devolve 404, mas em ambos os casos o produto deixou de existir.

Erro comum: Definir idempotente como sempre devolver a mesma resposta, ou confundir idempotente com seguro.

Pergunta de acompanhamento: Como uma API pode tornar seguro repetir um POST?

Lições: [Métodos seguros, idempotentes e cacheáveis](../../modules/m01/safe-idempotent-cacheable/README.pt-BR.md), [DELETE e OPTIONS](../../modules/m01/delete-and-options/README.pt-BR.md)

Verificação na Practice API, status 204:

```bash
curl -i -X DELETE http://127.0.0.1:8080/products/6
```

### Júnior 6 · Uma requisição a uma API falha. Como você investiga com curl?

Pontos-chave:

- Separar uma falha de transporte, em que o curl informa um erro e não há status, de um erro HTTP, em que o servidor respondeu com um status.
- Usar -i ou -v para ver a linha de status, os cabeçalhos e o que foi realmente enviado.
- Ler o corpo do erro, como um documento problem details, e comparar método, URL, cabeçalhos e Content-Type com o contrato da API.

Resposta modelo: Primeiro descubra se o servidor respondeu: um erro de DNS, de conexão ou de tempo esgotado aparece como um código de saída do curl, sem status. Se houver status, rode a requisição com -i para ver cabeçalhos e corpo, ou -v para ver também a requisição que o curl enviou. Um 4xx aponta para a requisição, então confira caminho, método, cabeçalhos e payload; um 5xx aponta para o servidor ou um upstream. Na Practice API pedir o produto 99 devolve 404 com um corpo problem details explicando que nenhum produto tem esse id.

Erro comum: Repetir às cegas ou mudar várias coisas ao mesmo tempo sem antes ler o status e o corpo do erro.

Pergunta de acompanhamento: Como fazer um script parar em erros HTTP, se por padrão o curl sai com 0?

Lições: [Diagnosticando requisições com falha](../../modules/m02/diagnosing-failures/README.pt-BR.md), [Problem Details (RFC 9457)](../../modules/m02/problem-details/README.pt-BR.md), [curl a fundo](../../modules/m07/curl-in-depth/README.pt-BR.md)

Verificação na Practice API, status 404:

```bash
curl -i http://127.0.0.1:8080/products/99
```

### Júnior 7 · Qual é a diferença entre os cabeçalhos Content-Type e Accept?

Pontos-chave:

- Content-Type descreve o tipo de mídia do corpo da mensagem que o carrega, seja requisição ou resposta.
- Accept é um cabeçalho de requisição que lista os tipos de mídia que o cliente quer receber, opcionalmente com pesos q.
- Um tipo de corpo que o servidor não sabe ler recebe 415, e um Accept que o servidor não consegue atender pode receber 406.

Resposta modelo: Content-Type diz a quem recebe como interpretar o corpo que está chegando, por exemplo application/json; Accept diz ao servidor o que o cliente consegue tratar na resposta. Respondem perguntas diferentes, então uma requisição em JSON ainda pode pedir outro tipo de resposta. Na Practice API pedir text/csv para um produto devolve 406, porque produtos só existem como application/json.

Erro comum: Enviar Accept para descrever o corpo da requisição, ou esquecer o Content-Type ao enviar JSON.

Pergunta de acompanhamento: Que Content-Type o curl envia quando você usa -d sem -H, e por que isso importa?

Lições: [Content types e negociação](../../modules/m03/content-negotiation/README.pt-BR.md), [Campos de cabeçalho](../../modules/m01/headers/README.pt-BR.md)

Verificação na Practice API, status 406:

```bash
curl -i -H 'Accept: text/csv' http://127.0.0.1:8080/products/1
```

### Júnior 8 · Compare autenticação Basic, chaves de API e tokens bearer. O que eles têm em comum?

Pontos-chave:

- Basic envia usuário e senha codificados em Base64 em toda requisição; Base64 é codificação, não criptografia.
- Uma chave de API normalmente identifica uma aplicação, e um token bearer concede o que foi emitido para quem o tiver em mãos.
- Os três são segredos enviados em toda requisição: precisam de HTTPS, ficam em cabeçalhos e não em URLs, e devem ficar fora de logs e do código.

Resposta modelo: Basic é simples, mas expõe uma senha de longa duração em cada chamada, então só serve sobre HTTPS e para casos de baixo risco. Chaves de API são fáceis de emitir e revogar por aplicação, mas costumam dar acesso amplo. Tokens bearer podem ser de curta duração e com escopo, o que limita o estrago de um vazamento. Sem nenhuma credencial a Practice API responde 401 com um cabeçalho WWW-Authenticate que cita os esquemas Basic e Bearer.

Erro comum: Chamar Base64 de criptografia, ou colocar chaves e tokens na query string.

Pergunta de acompanhamento: Um token vazou em um arquivo de log. O que você faz primeiro?

Lições: [Autenticação Basic e API keys](../../modules/m05/basic-and-api-keys/README.pt-BR.md), [Bearer tokens](../../modules/m05/bearer-tokens/README.pt-BR.md), [HTTPS e certificados](../../modules/m05/https-tls/README.pt-BR.md)

Verificação na Practice API, status 401:

```bash
curl -i http://127.0.0.1:8080/lab/whoami
```

### Pleno 1 · Como você paginaria uma coleção grande, e quando escolheria cursores em vez de offsets?

Pontos-chave:

- Paginação por offset é simples e permite pular para uma página, mas os itens se deslocam quando os dados mudam e offsets profundos ficam lentos.
- Paginação por cursor devolve um token opaco que marca uma posição em uma ordenação estável, então as páginas continuam consistentes enquanto os dados mudam.
- Em ambos os casos o servidor limita o tamanho da página, valida os parâmetros e diz ao cliente como obter a próxima página.

Resposta modelo: Para dados pequenos ou que mudam pouco, limit e offset bastam e são fáceis de usar. Para coleções grandes ou movimentadas, use um cursor montado a partir da chave de ordenação e de um desempate único, para que inserções e exclusões não pulem nem repitam itens e o banco possa buscar direto em vez de varrer. Sempre limite o tamanho e rejeite valores inválidos: a Practice API responde 400 para limit=101 porque o máximo é 100.

Erro comum: Expor um id cru do banco como cursor, ou permitir páginas sem limite de tamanho.

Pergunta de acompanhamento: Como manter a paginação por cursor estável quando o cliente também pede uma ordenação?

Lições: [Paginação](../../modules/m04/pagination/README.pt-BR.md), [Filtros, ordenação e busca](../../modules/m04/filtering-sorting/README.pt-BR.md)

Verificação na Practice API, status 400:

```bash
curl -i 'http://127.0.0.1:8080/products?limit=101'
```

### Pleno 2 · Para que servem ETags, e como as requisições condicionais as usam?

Pontos-chave:

- Um ETag é um validador que identifica uma versão de uma representação.
- Em leituras, If-None-Match permite ao servidor responder 304 Not Modified sem corpo quando a cópia do cliente ainda está atual.
- Em escritas, If-Match evita atualizações perdidas: o servidor responde 412 se a versão mudou, e pode exigir o cabeçalho com 428.

Resposta modelo: O servidor envia um ETag junto com a representação. Um cliente ou cache que já a tem revalida enviando If-None-Match com esse valor e recebe 304 sem corpo quando nada mudou, economizando banda. Em atualizações, o cliente envia If-Match com a versão que editou, para que duas pessoas não se sobrescrevam em silêncio. Na Practice API o recurso de catálogo devolve 304 quando você envia o ETag atual.

Erro comum: Achar que um 304 é um erro, ou usar ETags só para cache e ignorar o controle de concorrência.

Pergunta de acompanhamento: Qual é a diferença entre um ETag forte e um fraco?

Lições: [ETags e requisições condicionais](../../modules/m06/conditional-requests/README.pt-BR.md), [Fundamentos de cache HTTP](../../modules/m06/http-caching/README.pt-BR.md)

Verificação na Practice API, status 304:

```bash
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

### Pleno 3 · Explique no-cache, no-store, private e max-age no Cache-Control.

Pontos-chave:

- no-store proíbe guardar a resposta em qualquer cache; no-cache permite guardar, mas exige revalidação antes de cada reuso.
- private limita o armazenamento ao cache do próprio usuário, enquanto public permite caches compartilhados como proxies e CDNs.
- max-age dá o tempo de validade em segundos; depois dele o cache precisa revalidar, normalmente com um ETag.

Resposta modelo: Escolha pela sensibilidade e pela frequência de mudança. Dados sensíveis, como dados de conta ou tokens, usam no-store. Dados personalizados, mas inofensivos, podem ser private com um max-age curto. Dados públicos que mudam pouco, como um catálogo, podem ser public com max-age maior e um ETag, para que os caches revalidem de forma barata. no-cache é a escolha certa quando a resposta pode ser guardada, mas precisa ser sempre conferida antes.

Erro comum: Acreditar que no-cache significa não guardar em cache, ou marcar respostas personalizadas como public.

Pergunta de acompanhamento: Por que uma resposta que muda conforme o cabeçalho Origin ou Accept-Encoding precisa trazer Vary?

Lições: [Diretivas Cache-Control](../../modules/m06/cache-control/README.pt-BR.md), [Fundamentos de cache HTTP](../../modules/m06/http-caching/README.pt-BR.md)

### Pleno 4 · Como um cliente deve repetir requisições que falharam sem piorar a situação?

Pontos-chave:

- Repetir só falhas que podem ser temporárias, como tempo esgotado, 429, 502, 503 e 504, e nunca a maioria dos outros 4xx.
- Repetir só requisições idempotentes, ou tornar um POST repetível com uma Idempotency-Key.
- Esperar com backoff exponencial e jitter, respeitar o Retry-After, limitar o número de tentativas e definir um tempo limite em cada requisição.

Resposta modelo: Uma política de retry decide o que repetir, quanto esperar e quando parar. Sem tempo limite um cliente pode travar para sempre; sem backoff e jitter muitos clientes repetem no mesmo instante e sobrecarregam um servidor que já está com problemas. Quando o servidor envia Retry-After, use-o no lugar do seu próprio atraso. Em escritas, uma chave de idempotência permite ao servidor reconhecer uma requisição repetida e devolver o resultado original em vez de agir duas vezes.

Erro comum: Repetir imediatamente em um laço apertado, ou repetir um POST que talvez já tenha dado certo.

Pergunta de acompanhamento: Por que adicionar jitter ao backoff ajuda quando muitos clientes falham ao mesmo tempo?

Lições: [Retries e backoff exponencial](../../modules/m06/retries-backoff/README.pt-BR.md), [Timeouts](../../modules/m06/timeouts/README.pt-BR.md), [Chaves de idempotência e retries seguros](../../modules/m04/idempotency-keys/README.pt-BR.md)

### Pleno 5 · O que existe dentro de um JWT, e o que um servidor precisa verificar antes de confiar nele?

Pontos-chave:

- Um JWT tem um cabeçalho, um payload com claims e uma assinatura, cada um codificado em Base64url; o payload pode ser lido por qualquer um, não é cifrado.
- Verificar a assinatura com uma chave e um algoritmo que o servidor escolheu de antemão, e rejeitar alg none.
- Conferir as claims: exp e nbf para o tempo, iss para o emissor, aud para esta API e os escopos para a ação.

Resposta modelo: Um JWT é um conjunto assinado de claims: qualquer um consegue decodificá-lo, mas só quem tem a chave produz uma assinatura válida. O servidor nunca deve deixar o token escolher o algoritmo, precisa validar expiração, emissor e audiência e depois autorizar a requisição pelos escopos. Como um JWT continua válido até expirar, use tempos de vida curtos e não ponha segredos no payload. A Practice API responde 401 a um token cujo cabeçalho diz alg none.

Erro comum: Dizer que um JWT é cifrado, ou decodificar o payload sem verificar a assinatura.

Pergunta de acompanhamento: Como você revogaria o acesso antes de um JWT expirar?

Lições: [JSON Web Tokens: estrutura e armadilhas](../../modules/m05/jwt/README.pt-BR.md)

Verificação na Practice API, status 401:

```bash
curl -i -H 'Authorization: Bearer eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJhdWQiOiJpbnZlbnRvcnkiLCJleHAiOjQxMDI0NDQ4MDAsImlzcyI6InByYWN0aWNlLWFwaSIsInNjb3BlIjoicmVhZCIsInN1YiI6ImxlYXJuZXIifQ.' http://127.0.0.1:8080/lab/jwt
```

### Pleno 6 · O que é CORS, o que ele protege e o que é uma requisição preflight?

Pontos-chave:

- CORS permite que um servidor flexibilize a política de mesma origem do navegador para origens escolhidas, por meio de Access-Control-Allow-Origin e cabeçalhos relacionados.
- Ele é aplicado só pelos navegadores; curl e servidores o ignoram, então não é controle de acesso da API.
- Para métodos ou cabeçalhos além dos simples, o navegador primeiro envia um preflight OPTIONS e só envia a requisição real se a resposta permitir.

Resposta modelo: A política de mesma origem impede uma página de ler respostas de outra origem; CORS é como a API libera origens confiáveis. Um preflight é uma requisição OPTIONS com Origin e Access-Control-Request-Method, e o navegador confere os cabeçalhos de permissão na resposta. Com credenciais a origem precisa ser listada exatamente, nunca com curinga. Na Practice API o preflight para DELETE devolve 204, mas sem nenhum cabeçalho Access-Control-Allow, então o navegador bloqueia o DELETE.

Erro comum: Tratar CORS como segurança do lado do servidor, ou corrigir erros liberando todas as origens com credenciais.

Pergunta de acompanhamento: Por que uma requisição funciona no curl, mas falha no navegador com erro de CORS?

Lições: [Cross-Origin Resource Sharing (CORS)](../../modules/m05/cors/README.pt-BR.md)

Verificação na Practice API, status 204:

```bash
curl -i -X OPTIONS -H 'Origin: http://localhost:3000' -H 'Access-Control-Request-Method: DELETE' http://127.0.0.1:8080/lab/cors
```

### Pleno 7 · Como você adicionaria rate limiting a uma API, e como os clientes devem reagir a ele?

Pontos-chave:

- Limitar por identidade, como chave de API, usuário ou endereço IP, com um algoritmo como token bucket ou janelas fixas ou deslizantes.
- Quando o limite for atingido, responder 429 Too Many Requests com Retry-After e, se quiser, publicar a cota em cabeçalhos de rate limit.
- Os clientes esperam o que foi indicado, fazem backoff e espalham suas requisições em vez de repetir na hora.

Resposta modelo: Rate limiting protege a capacidade e a justiça entre clientes e freia abusos como credential stuffing. Conte as requisições por cliente em um armazenamento compartilhado, para que todas as instâncias vejam os mesmos totais, use limites mais rígidos em endpoints caros ou sensíveis e devolva 429 com Retry-After para que clientes bem comportados saibam quando voltar. Os clientes devem tratar 429 como sinal para desacelerar, não como falha para repetir na hora.

Erro comum: Contar por instância de servidor, fazendo os limites se multiplicarem com as réplicas, ou devolver 503 ou 403 em vez de 429.

Pergunta de acompanhamento: Como um token bucket permite rajadas curtas mantendo uma taxa média estável?

Lições: [Rate limiting e proteção contra abuso](../../modules/m05/rate-limiting/README.pt-BR.md), [Retries e backoff exponencial](../../modules/m06/retries-backoff/README.pt-BR.md)

### Pleno 8 · Como você desenharia respostas de erro consistentes, e quando usar 400 ou 422?

Pontos-chave:

- Usar um formato único em todo lugar, como problem details da RFC 9457 com type, title, status, detail e instance, servido como application/problem+json.
- 400 é para uma requisição que o servidor não consegue interpretar ou com parâmetros inválidos; 422 é para um conteúdo bem formado que viola regras de validação.
- As mensagens ajudam o cliente a corrigir a requisição, apontam o campo e nunca vazam stack traces ou detalhes internos.

Resposta modelo: Os clientes devem conseguir tratar todo erro do mesmo jeito: o código de status para a categoria, um type estável para decidir o que fazer e um detail legível. JSON quebrado ou um parâmetro de query inválido recebe 400; JSON válido com tipo errado, campo faltando ou valor fora da faixa recebe 422, de preferência citando o campo. Na Practice API um preço enviado como texto devolve 422 com um detail dizendo que priceCents precisa ser inteiro.

Erro comum: Devolver 200 com uma flag de erro no corpo, ou um formato de erro diferente por endpoint.

Pergunta de acompanhamento: Como você informaria vários campos inválidos em uma única resposta problem details?

Lições: [Projetando erros consistentes](../../modules/m04/error-design/README.pt-BR.md), [Problem Details (RFC 9457)](../../modules/m02/problem-details/README.pt-BR.md), [Validando payloads de requisição](../../modules/m03/validating-payloads/README.pt-BR.md)

Verificação na Practice API, status 422:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":"2990","quantity":25}' http://127.0.0.1:8080/products
```

### Sênior 1 · Como evoluir uma API pública sem quebrar os clientes existentes?

Pontos-chave:

- Preferir mudanças aditivas, como campos opcionais ou endpoints novos; remover, renomear ou mudar o significado de um campo quebra clientes.
- Quando uma quebra for inevitável, publicar uma nova versão, no caminho, em um cabeçalho ou no tipo de mídia, e manter as duas por um tempo.
- Anunciar a descontinuação com prazo e cabeçalhos como Deprecation e Sunset, e detectar quebras cedo com testes de contrato.

Resposta modelo: A maior parte da evolução deve ser compatível com versões anteriores: clientes ignoram campos desconhecidos, então adicionar é seguro e remover ou restringir não é. Versões no caminho são visíveis e fáceis de rotear; versões em cabeçalho ou tipo de mídia mantêm as URLs estáveis; escolha uma e aplique de forma consistente. Uma mudança que quebra precisa de guia de migração, dados de uso para ver quem ainda chama a versão antiga e data de desligamento. Testes de contrato e um diff de OpenAPI no CI barram quebras acidentais antes do lançamento.

Erro comum: Subir a versão a cada mudança, ou mudar o comportamento em silêncio mantendo a mesma versão.

Pergunta de acompanhamento: Adicionar um novo valor a um enum é uma mudança que quebra? Para quem?

Lições: [Versionamento e evolução](../../modules/m04/versioning/README.pt-BR.md), [Testes de contrato e mocks](../../modules/m07/contract-testing/README.pt-BR.md)

### Sênior 2 · Quais riscos de segurança de API você procuraria primeiro em uma revisão de design?

Pontos-chave:

- Autorização quebrada em nível de objeto: toda requisição deve verificar se o chamador pode acessar aquele objeto específico, não só se está autenticado.
- Mass assignment e exposição excessiva de dados: aceitar só os campos que o cliente pode definir e devolver só os que ele pode ver.
- Autenticação quebrada, autorização em nível de função, falta de rate limit e consumo inseguro de outras APIs.

Resposta modelo: Comece pela autorização, porque é a classe mais comum e mais danosa: trocar um id na URL não pode revelar dados de outra pessoa, e funções de administração precisam de verificações próprias. Depois valide a entrada contra um schema rígido que rejeite campos desconhecidos, para que o cliente não consiga definir id, papel ou preço por conta própria. Acrescente rate limit, credenciais de curta duração e logs seguros. A Practice API rejeita com 422 um produto novo que traga o campo id, porque o id é definido pelo servidor.

Erro comum: Confiar em ids escondidos ou no front-end para controlar o acesso, ou ligar o JSON da requisição direto nos modelos do banco.

Pergunta de acompanhamento: Como você testaria uma API em busca de autorização quebrada em nível de objeto?

Lições: [Riscos comuns de segurança em APIs](../../modules/m05/api-security-risks/README.pt-BR.md), [Descrevendo dados com JSON Schema](../../modules/m03/json-schema/README.pt-BR.md)

Verificação na Practice API, status 422:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25,"id":7}' http://127.0.0.1:8080/products
```

### Sênior 3 · Como desenhar webhooks seguros e confiáveis?

Pontos-chave:

- Assinar cada entrega, por exemplo com HMAC SHA-256 sobre o id do evento, o timestamp e o corpo bruto, e comparar assinaturas em tempo constante.
- Rejeitar timestamps antigos para impedir replays, e eliminar duplicatas pelo id do evento, porque a entrega é pelo menos uma vez.
- Quem recebe responde 2xx rápido e processa depois; quem envia repete com backoff e oferece uma forma de reenviar eventos perdidos.

Resposta modelo: Um endpoint de webhook é uma URL pública, então quem recebe precisa provar que cada chamada veio do remetente e é recente: verificar a assinatura sobre os bytes exatos recebidos, conferir a janela do timestamp e registrar os ids de eventos já processados. Remetentes repetem em falhas e tempos esgotados, então o mesmo evento pode chegar duas vezes e os handlers precisam ser idempotentes. Na Practice API uma entrega sem o cabeçalho Webhook-Signature é rejeitada com 400.

Erro comum: Verificar a assinatura sobre um JSON reserializado em vez do corpo bruto, ou fazer trabalho lento antes de responder.

Pergunta de acompanhamento: Como você trocaria o segredo de assinatura do webhook sem perder entregas?

Lições: [Webhooks e callbacks](../../modules/m06/webhooks/README.pt-BR.md)

Verificação na Practice API, status 400:

```bash
curl -i -H 'Content-Type: application/json' -H 'Webhook-Id: evt_0001' -H 'Webhook-Timestamp: 1798200000' -d '{"type":"stock.low","productId":3,"quantity":4}' http://127.0.0.1:8080/lab/webhooks
```

### Sênior 4 · Uma requisição está lenta em algum ponto entre vários serviços. Como tornar isso rastreável?

Pontos-chave:

- Dar um id a cada requisição, aceitar um id recebido que seja válido, devolvê-lo na resposta e repassá-lo a cada chamada seguinte.
- Escrever logs estruturados com esse id, método, caminho, status e duração, e nunca registrar segredos ou tokens.
- Adicionar métricas de taxa, erros e duração, e traces distribuídos com spans, por exemplo usando o cabeçalho traceparent.

Resposta modelo: A correlação é o centro: um id que aparece na mensagem de erro do cliente, nos logs do gateway e em todo log de serviço permite seguir uma única requisição. Valide ids recebidos e substitua os malformados, para que um atacante não injete texto nos logs. Métricas dizem que a latência subiu; traces dizem qual salto está lento. Na Practice API um X-Request-ID válido é aceito com 200 e volta no cabeçalho X-Request-ID da resposta e no corpo.

Erro comum: Registrar corpos inteiros e cabeçalhos Authorization, ou criar um id novo em cada serviço.

Pergunta de acompanhamento: Em qual percentil de latência você colocaria alertas, e por que não na média?

Lições: [Request IDs, logs e observabilidade](../../modules/m06/observability/README.pt-BR.md), [Diagnosticando requisições com falha](../../modules/m02/diagnosing-failures/README.pt-BR.md)

Verificação na Practice API, status 200:

```bash
curl -i -H 'X-Request-ID: checkout-42' http://127.0.0.1:8080/lab/trace
```

### Sênior 5 · Quando você escolheria REST, GraphQL, gRPC ou WebSockets?

Pontos-chave:

- REST sobre HTTP serve para APIs públicas orientadas a recursos e ganha de graça o cache do HTTP, os códigos de status e ferramentas amplas.
- GraphQL permite que os clientes peçam exatamente os campos de que precisam em dados relacionados, ao custo de cache mais difícil e de controlar o custo das consultas.
- gRPC serve para chamadas internas entre serviços com contratos rígidos e streaming, e WebSockets servem para mensagens em tempo real nos dois sentidos.

Resposta modelo: Comece pelos consumidores e pelo tráfego. Muitos clientes externos e leituras cacheáveis favorecem REST. Vários front-ends que precisam de formatos diferentes do mesmo grafo favorecem GraphQL, com limites de profundidade e custo. Chamadas entre serviços de baixa latência com clientes gerados favorecem gRPC sobre HTTP/2. Envio pelo servidor e fluxos tipo chat favorecem WebSockets, ou server-sent events para atualizações em um só sentido. Times costumam combinar, por exemplo gRPC por dentro e REST na borda.

Erro comum: Escolher um estilo porque está na moda, ou afirmar que um é simplesmente mais rápido ou melhor em todos os casos.

Pergunta de acompanhamento: Como tratar erros e autorização em GraphQL, em que a maioria das respostas volta com 200?

Lições: [GraphQL, gRPC e WebSockets comparados](../../modules/m07/other-api-styles/README.pt-BR.md), [Princípios e restrições do REST](../../modules/m04/rest-principles/README.pt-BR.md)

### Sênior 6 · Desenhe um endpoint de criação de pedidos que possa ser repetido com segurança. Como funcionam as chaves de idempotência?

Pontos-chave:

- O cliente gera uma chave única por operação e a envia no cabeçalho Idempotency-Key, reaproveitando-a em cada nova tentativa.
- O servidor guarda a chave com uma impressão da requisição e a resposta, e devolve essa resposta em uma repetição.
- A mesma chave com outra requisição é um erro, requisições simultâneas com a mesma chave são serializadas e as chaves expiram depois de um prazo.

Resposta modelo: POST não é idempotente, então um tempo esgotado deixa o cliente sem saber se o pedido existe. Com uma chave de idempotência, a primeira requisição é processada e o resultado é guardado de forma atômica junto com a chave; uma repetição com a mesma chave e o mesmo corpo recebe a resposta guardada em vez de um segundo pedido. Um corpo diferente com a mesma chave é rejeitado, e um lock ou uma restrição de unicidade resolve duas tentativas que chegam juntas. Na Practice API a primeira requisição com uma chave cria o produto com 201.

Erro comum: Gerar a chave no servidor, ou guardar a chave separada do resultado, de modo que uma queda os deixe inconsistentes.

Pergunta de acompanhamento: Por quanto tempo você guardaria as chaves de idempotência, e o que decide isso?

Lições: [Chaves de idempotência e retries seguros](../../modules/m04/idempotency-keys/README.pt-BR.md), [Métodos seguros, idempotentes e cacheáveis](../../modules/m01/safe-idempotent-cacheable/README.pt-BR.md)

Verificação na Practice API, status 201:

```bash
curl -i -H 'Idempotency-Key: order-2026-0001' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### Sênior 7 · Uma dependência upstream fica lenta. Como impedir que ela derrube sua API junto?

Pontos-chave:

- Definir tempo limite em toda chamada de saída, menor que o orçamento de quem chamou, para liberar threads e conexões.
- Usar circuit breaker e bulkheads para falhar rápido e isolar a dependência lenta, e limitar retries para não multiplicar a carga.
- Devolver o status certo: 502 para uma resposta ruim do upstream, 503 com Retry-After quando sobrecarregado e 504 quando o upstream estourou o tempo.

Resposta modelo: Uma dependência lenta é pior que uma fora do ar, porque as requisições se acumulam e esgotam recursos. Dê a cada salto um prazo que caiba no orçamento total, pare de chamar a dependência por um tempo quando os erros passarem de um limite e mantenha pools separados para que uma dependência não esgote as outras. Retries em todas as camadas multiplicam o tráfego, então repita em um só lugar e com backoff. Degrade quando possível, por exemplo servindo dados em cache. Um gateway que desiste de esperar responde 504, como mostra o laboratório da Practice API.

Erro comum: Usar tempos limite padrão ou infinitos, ou repetir em todas as camadas, de modo que uma falha vire muitas.

Pergunta de acompanhamento: Como você escolheria o valor do tempo limite de uma chamada a uma dependência?

Lições: [Timeouts](../../modules/m06/timeouts/README.pt-BR.md), [Retries e backoff exponencial](../../modules/m06/retries-backoff/README.pt-BR.md), [5xx Erros do servidor](../../modules/m02/server-errors/README.pt-BR.md)

Verificação na Practice API, status 504:

```bash
curl -i http://127.0.0.1:8080/lab/status/504
```

### Sênior 8 · Quais fluxos OAuth 2.0 você usaria para uma aplicação de página única, um app móvel e um serviço de backend, e onde entra o OpenID Connect?

Pontos-chave:

- Apps de navegador e móveis são clientes públicos: usar o fluxo authorization code com PKCE; os grants implicit e password estão descontinuados.
- Um backend que chama outro serviço em nome próprio usa o fluxo client credentials, com segredo ou chave guardados no servidor.
- OAuth concede acesso com access tokens limitados por escopo e audiência; o OpenID Connect adiciona um ID token que diz ao cliente quem é o usuário.

Resposta modelo: OAuth 2.0 é autorização delegada: o usuário aprova no servidor de autorização, e o cliente recebe um access token para uma API e escopos definidos. Clientes públicos não conseguem guardar segredos, então o PKCE amarra o código ao cliente que iniciou o fluxo. Serviços sem usuário usam client credentials. OIDC é a camada de identidade por cima, com o ID token e um endpoint userinfo. APIs validam access tokens, nunca ID tokens, e conferem os escopos em toda chamada.

Erro comum: Chamar OAuth de protocolo de autenticação, ou enviar ID tokens às APIs como se fossem access tokens.

Pergunta de acompanhamento: Onde uma aplicação de página única deve guardar seus tokens, e quais são as compensações?

Lições: [Conceitos de OAuth 2.0 e OpenID Connect](../../modules/m05/oauth-oidc-overview/README.pt-BR.md), [Bearer tokens](../../modules/m05/bearer-tokens/README.pt-BR.md)

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Desafios](../../challenges/README.pt-BR.md) · [Próxima: Simulado de entrevista Junior](../mocks/junior/README.pt-BR.md)
