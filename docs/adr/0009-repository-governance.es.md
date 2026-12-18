# Gobernanza del repositorio y CI

[English](0009-repository-governance.md) · [Português](0009-repository-governance.pt-BR.md) · [Español](0009-repository-governance.es.md)

Estado: propuesto en el PR de bootstrap; aceptado solo después del squash autorizado. Las afirmaciones de implementación se limitan a la evidencia verificada.

Cada PR: aprobar alcance, verificar baseline, rama autorizada, implementar/probar, PR, logs de Actions, Codex Review en el HEAD exacto, corregir y revalidar hallazgos, Final Pre-Merge Audit separada, autorización explícita de squash, squash, verificar CI de main/commit/tree/parent/rama/protección después del merge, cierre. Sin push directo a main, auto-merge, bypass, force push ni hilos de revisión pendientes. Conventional Commits en inglés; autoría noreply del mantenedor; verificar metadatos reales. Señal verde no es permiso. El mantenedor creó el ruleset activo `main protection` antes del PR de bootstrap (PR obligatorio, solo squash, historial lineal, conversaciones resueltas, sin bypass, sin force push ni eliminación de main, eliminación automática de ramas); los checks obligatorios estrictos los añade el administrador solo después de que sus nombres reales aparecen en el CI, con readback antes de continuar. Nunca desactivar checks para hacer merge.

Revisar mediante un ADR revisado; preservar las revisiones anteriores.
