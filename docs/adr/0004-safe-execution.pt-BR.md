# Execução segura e menor privilégio

[English](0004-safe-execution.md) · [Português](0004-safe-execution.pt-BR.md) · [Español](0004-safe-execution.es.md)

Status: proposto no PR de bootstrap; aceito somente após o squash autorizado. Alegações de implementação ficam limitadas à evidência verificada.

Os servidores de prática escutam somente em `127.0.0.1`, em portas efêmeras ou documentadas, sem direitos de administrador. Os dados são fictícios e os tokens são exemplos claramente marcados; nenhuma credencial, conta ou API de terceiros real é usada em lições, exercícios ou no CI, e proxies são ignorados no loopback. Os smoke tests rodam somente casos fixos; código do aluno nunca é executado no CI ou em servidor. Requisições destrutivas ou que mudam estado são explicadas com seu efeito e um caminho de reset.

Revisar por meio de um ADR revisado; preservar as revisões anteriores.
