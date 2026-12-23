# Contrato de integração com o Learning Hub 1.0.0

[English](integration-contract.md) · [Português](integration-contract.pt-BR.md) · [Español](integration-contract.es.md)

Status: integrado. O registry do Learning Hub lista este guia com um lock na v1.0.0 (PR 18 daquele repositório), e o README vincula os outros guias e o [registro de guias relacionados](related-guides.pt-BR.md). O site não muda.

## 1. O que o guia fornece

Um commit deste repositório público, identificado pelo SHA-1 completo de 40 caracteres e pela sua tree. Os dados canônicos são `curriculum/manifest.json` (IDs estáveis das entradas, ordem, títulos, objetivos, pré-requisitos, senioridade e os três caminhos localizados de cada entrada), `curriculum/assessments.json` (quizzes, desafios, perguntas de entrevista e simulados por ID estável de registro), `reference/catalog.json` (12 categorias, 100 entradas) e `practice-api/openapi.json` (Practice API 0.8.0). Todo caminho de página localizada vem do manifest; a navegação segue a ordem do manifest. Consumidores usam ID do guia, tipo da entidade e ID estável como chave e nunca deduzem IDs de títulos ou caminhos.

## 2. O lock de revisão

Um lock é JSON UTF-8 estrito conforme `schemas/revision-lock.schema.json`: `lockVersion` 1.0.0, `guideId` http-api-study-guide, `revision` e `tree` completos em minúsculas, `versions` com `manifest` 0.1.0 e `practiceApi` 0.8.0, e `blobs` com exatamente os IDs de blob Git dos cinco arquivos de dados acima. Chaves duplicadas, campos extras ou ausentes, outras versões, revisões abreviadas ou simbólicas e constantes fora do JSON são rejeitados. Um lock só é confiável quando o mantenedor aprovou sua revisão exata; um lock coerente vindo de fonte não confiável não é autorização.

## 3. Como um snapshot é aceito

O consumidor roda a partir de ferramentas confiáveis, nunca a partir do snapshot. Ele lê objetos Git por ID completo de um banco de objetos local, com objetos de substituição, fetch preguiçoso e protocolos de rede desligados, confere que a revisão é um commit cuja tree é a tree fixada, lista a tree inteira e rejeita qualquer entrada que não seja arquivo regular (modo 100644), qualquer caminho inseguro, reservado ou em colisão e qualquer snapshot acima de 1.024 arquivos, 16 MiB no total, 2 MiB por arquivo ou dos limites de tempo. A listagem é lida em partes e o Git é interrompido assim que um limite é ultrapassado, e uma entrada da tree não pode passar de 4.096 bytes, então um repositório pequeno com subárvores compartilhadas não consegue fazer o consumidor guardar uma listagem enorme. Os blobs fixados precisam bater. Cada blob é gravado, depois de conferido o hash, em uma pasta de staging nova e privada; o inventário do staging precisa ser exatamente igual à tree. Os validadores confiáveis rodam então sobre os bytes do staging: o schema do snapshot precisa ser igual ao das ferramentas, versões e ID do guia precisam bater com o lock, e as verificações de currículo, referência e avaliações precisam passar. A pasta é removida antes de o comando terminar, e o repositório de origem não é modificado.

## 4. Handoff

Comando, rodado a partir de um checkout confiável deste guia: `python -m scripts.learning_hub_consumer --repository CAMINHO --lock CAMINHO`. Saída 0 imprime uma linha PASS com a revisão, número de arquivos, bytes, entradas e um digest do inventário; saída 1 imprime um único motivo limitado. O lock de referência em `tests/fixtures/learning-hub/reference-lock.json` fixa a revisão publicada da v1.0.0 só para testes e CI. Um consumidor futuro mantém seu último lock aceito e só troca para um novo depois que ele passar (`choose`, no mesmo módulo, mostra a regra). A revisão do release, sua tag e a revisão revisada das ferramentas são registradas à parte, depois dos próprios gates. Fora do escopo aqui: entradas de registry ou catálogo, adaptadores, trilhas de carreira, renderização no site, progresso do aluno, verificação de assinatura e qualquer aquisição pela rede; cada item exige aprovação separada.
