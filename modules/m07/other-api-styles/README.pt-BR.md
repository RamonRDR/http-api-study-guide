# GraphQL, gRPC e WebSockets comparados

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar REST com GraphQL, gRPC e WebSockets e escolher conforme o caso de uso

## Pré-requisitos

[Testes de contrato e mocks](../contract-testing/README.pt-BR.md). Inicie uma Practice API nova antes dos exemplos (Ctrl+C e inicie de novo): eles supõem os dados originais e contadores ainda não usados. Coloque entre aspas as URLs com ? ou &, para o shell repassá-las sem mudanças.

## Conceitos

REST sobre HTTP não é a única forma de construir uma API. O GraphQL expõe um único endpoint para o qual o cliente envia uma consulta indicando exatamente os campos que quer. O gRPC define serviços e mensagens em Protocol Buffers e os chama sobre HTTP/2 com mensagens binárias compactas. Os WebSockets transformam uma conexão HTTP em um canal de longa duração em que os dois lados mandam mensagens quando quiserem.

```text
Style       Transport and format            Good for
REST        HTTP methods on resources, JSON  public APIs, caching, simple tooling
GraphQL     one POST endpoint, a query       clients choosing exactly the fields they need
gRPC        HTTP/2, Protocol Buffers         fast typed calls between internal services
WebSockets  one long-lived two-way channel   live updates: chat, dashboards, games
```

Cada escolha troca uma coisa por outra. O GraphQL evita buscar dados demais ou de menos, mas dificulta o cache HTTP e o rate limiting, porque tudo é um POST para uma URL. O gRPC é rápido e fortemente tipado, mas precisa de clientes gerados e é difícil de usar em navegadores. Os WebSockets entregam dados na hora, mas mantêm uma conexão aberta por cliente e escapam das ferramentas de requisição e resposta que você aprendeu. Muitos sistemas combinam os estilos: REST para recursos públicos, gRPC internamente, WebSockets ou server-sent events para atualizações ao vivo.

## Exemplos

Com REST, uma página que mostra nomes e quantidades busca produtos inteiros, talvez em várias requisições:

```bash
curl -s 'http://127.0.0.1:8080/products?limit=2'
curl -s http://127.0.0.1:8080/products/1
```

Um cliente GraphQL enviaria uma única consulta com só os campos de que precisa, e um serviço gRPC declara a chamada em um arquivo .proto. São apenas ilustrações; a Practice API fala REST:

```text
query {
  product(id: 1) { name quantity }
}
```

```text
service Inventory {
  rpc GetProduct (GetProductRequest) returns (Product);
}
message GetProductRequest { int32 id = 1; }
```

## Resultados esperados

A requisição da página devolve dois produtos completos com dados de paginação, e o produto único devolve `{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"}`: a página só precisava de nome e quantidade, então a maior parte dos campos viajou à toa. Um servidor GraphQL responderia à consulta acima com data.product contendo só name e quantity.

## Erros comuns

Escolher um estilo porque está na moda em vez de pelas necessidades dos clientes. Supor que o GraphQL dispensa a autorização por campo. Usar WebSockets para dados que mudam uma vez por hora. Expor gRPC diretamente a navegadores sem um gateway.

## Segurança

Todo estilo precisa das mesmas proteções: autenticação, autorização em cada campo ou chamada, validação de entrada, limites de profundidade de consulta e de tamanho de mensagem, e timeouts. Uma linguagem de consulta flexível facilita mandar requisições caras, então limite-as.

## Atividade guiada

Para cada cenário escolha REST, GraphQL, gRPC ou WebSockets e justifique em duas frases: um catálogo público de produtos, uma tela de aplicativo móvel que junta produtos, estoque e avaliações, um serviço de estoque chamado milhares de vezes por segundo por outros serviços e um painel de armazém que mostra as mudanças de estoque ao vivo.

## Resumo

REST, GraphQL, gRPC e WebSockets resolvem problemas diferentes; escolha pelos clientes, pelo formato dos dados, pelo desempenho e pela necessidade de tempo real, e mantenha segurança e limites em todo estilo.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Testes de contrato e mocks](../contract-testing/README.pt-BR.md)
