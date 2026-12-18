# API de prática e catálogo de referência

[English](0005-practice-api-reference.md) · [Português](0005-practice-api-reference.pt-BR.md) · [Español](0005-practice-api-reference.es.md)

Status: proposto no PR de bootstrap; aceito somente após o squash autorizado. Alegações de implementação ficam limitadas à evidência verificada.

A Inventory Practice API usa apenas a biblioteca padrão do Python 3.12 (`http.server`), serve um inventário fictício e determinístico em memória e é reiniciada a cada execução; seu contrato é versionado e será descrito em OpenAPI 3.1. O esqueleto e os casos fixos de contrato chegam na Sprint 01D e crescem por módulo. O catálogo canônico de referência em JSON (cerca de 100 entradas lógicas em 12 categorias, como métodos, status codes, cabeçalhos, media types, esquemas de autenticação, diretivas de cache e opções do curl) chega na Sprint 11.

Revisar por meio de um ADR revisado; preservar as revisões anteriores.
