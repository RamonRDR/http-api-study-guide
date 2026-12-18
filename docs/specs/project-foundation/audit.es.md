# Auditoría

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

Estado actual: candidato de la Sprint 01B; nada de lo siguiente es aceptación final.

Baseline verificada el 2026-12-18 mediante la API de GitHub: repositorio público, licencia MIT, rama predeterminada `main` con un único commit raíz firmado por GitHub (verificación válida) y autoría noreply; archivos README, LICENSE y la plantilla `.gitignore` de Python de GitHub. Descripción y sitio web definidos; cero topics. Configuración: solo squash merge, eliminación automática de ramas activada, auto-merge desactivado. El mantenedor creó el ruleset activo `main protection` (29872073) antes del bootstrap: destino en la rama predeterminada, lista de bypass vacía, eliminación y force push bloqueados, pull request obligatorio con cero aprobaciones e hilos de revisión resueltos, squash como único método de merge, historial lineal y una regla de status checks obligatorios con política estricta y lista vacía hasta que existan los nombres reales. Cero pull requests, ejecuciones de workflow, tags o releases antes del bootstrap. Ninguna release, tag, topics, activación de consumidor ni cambio entre repositorios está autorizado.

- Base: `262543d9b4ccae536a0df6a76d405f21821f8406`
- Tree: `9cf078693ab34ebb96c213862debc6314c11e18e`
- Repositorio: `RamonRDR/http-api-study-guide`
- Perfil: Standard

El bootstrap usa la biblioteca estándar de Python solo para mantenedores. El smoke del CI ejecuta casos fijos en loopback; clientes HTTP, versiones y plataformas más allá de los runners del CI no están certificados. Resultados de CI, Codex Review, auditoría previa al merge y evidencias posteriores siguen pendientes.
