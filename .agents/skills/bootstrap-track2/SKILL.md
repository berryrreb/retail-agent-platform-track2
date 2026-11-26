---
name: bootstrap-track2
description: >-
  Guía inicial del repositorio Track 2 cuando el participante abre el proyecto por primera vez.
  Valida e instala el plugin retail-platform-kit con agy plugin validate / agy plugin install,
  demuestra los Lifecycle Hooks y publica un skill en Google Cloud Agent Registry (Misión 1).
---

# Skill de Arranque: Bienvenida a la Operación Relevo (Track 2)

Usa este skill cuando el participante acabe de clonar el repositorio e inicie la **Misión 1**.

## Pasos Guiados para la Misión 1

1. **Explicar la Estructura Oficial de Plugins en Antigravity (`https://antigravity.google/docs/plugins`)**:
   - Muestra al participante cómo está estructurado `.agents/plugins/retail-platform-kit/`:
     - `plugin.json` (con `$schema` oficial), `assets/logo.svg`, `README.md`, `rules/AGENTS.md`, `hooks.json` + `scripts/*.py` (`0755`), `agents/*.md` (2 subagentes con `subagent: true` y `mainAgent: true`) y `skills/*/SKILL.md` (invocables con `/<skill-name>`).
   - Explica la diferencia entre:
     - **Workspace-level (`.agents/plugins/retail-platform-kit/`)**: Se autodescubre apenas clonas y abres este repositorio.
     - **Global-level (`~/.gemini/config/plugins/retail-platform-kit/`)**: Al instalarlo con `agy plugin install ./.agents/plugins/retail-platform-kit`, queda disponible en todos los demás proyectos de tu máquina.
2. **Validar e Instalar con el CLI Oficial `agy plugin`**:
   - Ejecuta y explica los comandos oficiales:
     ```bash
     chmod +x ./.agents/plugins/retail-platform-kit/scripts/*.py
     agy plugin validate --strict ./.agents/plugins/retail-platform-kit
     agy plugin install ./.agents/plugins/retail-platform-kit
     agy plugin list
     ```
3. **Probar los Guardrails `PreToolUse` en Vivo**:
   - Demuestra cómo `./scripts/pre_tool_guardrail.py` bloquea automáticamente cualquier intento de editar código `.py` dentro de `services/mcp_retail_core/` mientras `specs/01-mcp-retail-core/spec.md` siga en `STATUS: DRAFT`, o un `gcloud run deploy` sin `--min-instances 0`.
4. **Publicar un Skill Gobernado en Google Cloud Agent Registry (`us-west1`)**:
   - Empaqueta `.agents/plugins/retail-platform-kit/skills/model-armor-dlp-shield/` en un archivo `.zip` temporal y regístralo en **Agent Registry**:
     ```bash
     gcloud agent-registry skills create skill-armor-dlp-${PARTICIPANT_ID} \
       --project="${GOOGLE_CLOUD_PROJECT}" \
       --location="us-west1" \
       --display-name="Escudo Model Armor + DLP (${PARTICIPANT_ID})" \
       --description="Callbacks reutilizables de seguridad pre/post LLM en us-west1" \
       --target-state=disabled \
       --payload="/tmp/skill-armor-dlp-${PARTICIPANT_ID}.zip"
     ```
   - Consulta la revisión con `gcloud agent-registry skills revisions list` / `describe` y actívalo con `--target-state=ACTIVE`.
