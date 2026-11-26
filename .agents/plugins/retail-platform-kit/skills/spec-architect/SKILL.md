---
name: spec-architect
description: >-
  Guía el diseño Spec-Driven de agentes, servidores MCP (toolspec.json para Agent Registry) y flujos A2A v1.0.
  Úsalo cuando el usuario diseñe o complete archivos en specs/ antes de implementar código en services/.
---

# Skill: Diseño Spec-Driven de Componentes Agénticos (`@spec-architect`)

Utiliza este skill durante la **Misión 2** (o al diseñar cualquier nueva capacidad) para transformar requerimientos de negocio en contratos ejecutables dentro de `specs/`.

## Plantillas de Referencia (Progressive Disclosure)
Lee estas plantillas bajo demanda cuando vayas a redactar o completar una especificación:
- Plantilla de `spec.md`: [templates/spec-template.md](./templates/spec-template.md)
- Plantilla de `toolspec.json` (compatible con `gcloud agent-registry services create`): [templates/toolspec-template.json](./templates/toolspec-template.json)
- Plantilla de evaluación `.evalset.json` (compatible con `adk eval`): [templates/evalset-template.json](./templates/evalset-template.json)

## Flujo de Trabajo Spec-Driven

1. **Inspección de Brechas Previas**:
   - Revisa `HANDOFF.md` y cualquier código preliminar (como `services/mcp_retail_core/server_draft.py`) para listar explícitamente los defectos heredados que la nueva especificación debe corregir.
2. **Definición de Contratos Exactos**:
   - Para **Servidores MCP (`specs/01-mcp-retail-core/`)**:
     - Define en `toolspec.json` las herramientas con sus esquemas JSON completos (`get_retail_capability_map`, `calculate_deterministic_quote`, `evaluate_store_opening_readiness`, `list_l4_approvals`, `resolve_l4_approval`), asegurando que toda escritura exija `idempotency_key` y devuelva los metadatos del Contrato Mínimo MCP (`risk_level`, `execution_pattern`, `correlation_id`, `owner_domain`).
   - Para **Agentes A2A (`specs/02-expansion-a2a-agent/`)**:
     - Define el contrato de la `AgentCard` (`/.well-known/agent.json`), qué herramientas consume desde `Agent Registry` y qué estructura devuelve al Orquestador.
   - Para **Orquestador en Agent Runtime y Portal (`specs/03-psa-orchestrator-runtime/`)**:
     - Define el escudo de 3 capas (`Model Armor + Cloud DLP` en `us-west1`), el ruteo exclusivo con la familia **Gemini 4** (`gemini-4-neon` orquestador, `gemini-4-carbon` auditor ARB y `gemini-4-hydrogen` clasificador `L0–L4` y agente de dominio), la delegación `RemoteA2aAgent` y el contrato JSON exacto entre el backend del portal y `static/app.js` (para que jamás ocurra deriva entre UI y API).
3. **Compuerta de Aprobación ARB (`STATUS: APPROVED`)**:
   - Invoca al subagente `arb-spec-reviewer` para auditar las 3 carpetas de `specs/`.
   - Solo cuando `arb-spec-reviewer` confirme cumplimiento total, actualiza la cabecera de cada `spec.md` a `STATUS: APPROVED` (lo cual desbloquea automáticamente el hook `PreToolUse` sobre `services/`).
