# Auditoría

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

Estado actual: candidato de la Sprint 01D; 01B y 01C están cerradas, nada sobre la 01D es aceptación final.

Baseline verificada el 2026-12-18 mediante la API de GitHub: repositorio público, licencia MIT, rama predeterminada `main` con un único commit raíz firmado por GitHub (verificación válida) y autoría noreply; archivos README, LICENSE y la plantilla `.gitignore` de Python de GitHub. Descripción y sitio web definidos; cero topics. Configuración: solo squash merge, eliminación automática de ramas activada, auto-merge desactivado. El mantenedor creó el ruleset activo `main protection` (29872073) antes del bootstrap: destino en la rama predeterminada, lista de bypass vacía, eliminación y force push bloqueados, pull request obligatorio con cero aprobaciones e hilos de revisión resueltos, squash como único método de merge, historial lineal y una regla de status checks obligatorios con política estricta y lista vacía hasta que existan los nombres reales. Cero pull requests, ejecuciones de workflow, tags o releases antes del bootstrap. Ninguna release, tag, topics, activación de consumidor ni cambio entre repositorios está autorizado.

- Base: `262543d9b4ccae536a0df6a76d405f21821f8406`
- Tree: `9cf078693ab34ebb96c213862debc6314c11e18e`
- Repositorio: `RamonRDR/http-api-study-guide`
- Perfil: Standard

El bootstrap usa la biblioteca estándar de Python solo para mantenedores. El smoke del CI ejecuta casos fijos en loopback; clientes HTTP, versiones y plataformas más allá de los runners del CI no están certificados. Resultados de CI, Codex Review, auditoría previa al merge y evidencias posteriores siguen pendientes.

## Cierre de las Sprints 01B y 01C

El PR #1 pasó el CI de los tres runners (ejecución 50217451054), el Codex Review en el HEAD exacto sin hallazgos y la auditoría previa al merge separada; tras autorización explícita se incorporó por squash como `a3b5879e712c368912580c99ba40edf67bec7927` (árbol `e0f21cbf21f1d2deeb3b72093f57541bf3976dfd`, padre único, firma verificada). El CI posterior al merge en `main` pasó (ejecución 50218118762) y la rama de origen se eliminó. Luego el mantenedor añadió `Repository Quality (ubuntu-latest)`, `Repository Quality (windows-latest)` y `Repository Quality (macos-latest)` como checks obligatorios estrictos; el readback los confirmó. Observación: las pruebas unitarias en macOS tardan unos 37 segundos frente a 2–4 segundos en los demás; por investigar, no es bloqueo.

## Candidato de la Sprint 01D

Añade el manifest planificado (11 módulos, 93 entradas, cero publicadas), el schema y el validador de la biblioteca estándar con 24 fixtures negativas, los contratos preliminares trilingües, el esqueleto de la Inventory Practice API 0.1.0 con dataset ficticio y ocho casos fijos de contrato comprobados con `urllib` y curl, y los pasos de CI para ambos. El workflow ahora se ejecuta en todo pull request para que los PRs apilados se comprueben antes de apuntar a `main`. CI, Codex Review, auditoría previa al merge y evidencia posterior al merge siguen pendientes.
