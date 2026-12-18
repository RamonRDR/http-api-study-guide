# Practice API & reference catalog

[English](0005-practice-api-reference.md) · [Português](0005-practice-api-reference.pt-BR.md) · [Español](0005-practice-api-reference.es.md)

Status: proposed in the bootstrap PR; accepted only after its authorized squash. Implementation claims remain limited to verified evidence.

The Inventory Practice API uses only the Python 3.12 standard library (`http.server`), serves a deterministic fictional inventory from memory and resets on every start; its contract is versioned and will be described in OpenAPI 3.1. The skeleton and fixed contract cases arrive in Sprint 01D and grow by module. The canonical JSON reference catalog (about 100 logical entries in 12 categories, such as methods, status codes, headers, media types, authentication schemes, cache directives and curl options) arrives in Sprint 11.

Revisit through a reviewed ADR; preserve prior revisions.
