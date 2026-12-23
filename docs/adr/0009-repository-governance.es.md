# Gobernanza del repositorio y CI

[English](0009-repository-governance.md) · [Português](0009-repository-governance.pt-BR.md) · [Español](0009-repository-governance.es.md)

Estado: propuesto en el PR de bootstrap; aceptado solo después del squash autorizado. Las afirmaciones de implementación se limitan a la evidencia verificada.

Cada PR: aprobar alcance, verificar baseline, rama autorizada, implementar/probar, PR, logs de Actions, Codex Review en el HEAD exacto, corregir y revalidar hallazgos, Final Pre-Merge Audit separada, autorización explícita de squash, squash, verificar CI de main/commit/tree/parent/rama/protección después del merge, cierre. Sin push directo a main, auto-merge, bypass, force push ni hilos de revisión pendientes. Conventional Commits en inglés; autoría noreply del mantenedor; verificar metadatos reales. Señal verde no es permiso. El mantenedor creó el ruleset activo `main protection` antes del PR de bootstrap (PR obligatorio, solo squash, historial lineal, conversaciones resueltas, sin bypass, sin force push ni eliminación de main, eliminación automática de ramas); los checks obligatorios estrictos los añade el administrador solo después de que sus nombres reales aparecen en el CI, con readback antes de continuar. Nunca desactivar checks para hacer merge.

Revisión del 2026-12-23, aceptada solo después del squash autorizado: Repository Quality se verifica y es obligatorio en Ubuntu y Windows en cada pull request y en `main`. En macOS se ejecuta cada semana en `main` y manualmente antes de cada release, y no es un check obligatorio. Motivo: en los repositorios de las guías, muchas veces GitHub no tenía un runner de macOS disponible, y algunos jobs se cancelaron antes de empezar. Consecuencia: un error que solo ocurre en macOS puede encontrarse después de un merge. Una release necesita una ejecución manual del commit exacto aprobada en los tres sistemas.

Revisar mediante un ADR revisado; preservar las revisiones anteriores.
