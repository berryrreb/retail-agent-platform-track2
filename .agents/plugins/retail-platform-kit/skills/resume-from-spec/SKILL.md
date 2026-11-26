---
name: resume-from-spec
description: >-
  Protocolo estructurado de relevo (Handoff) para retomar el trabajo dejado por otro compañero o en una
  sesión previa usando HANDOFF.md, git log, docs/adr/ y specs/ sin perder contexto ni romper contratos.
---

# Skill: Protocolo de Relevo en Frío (`@resume-from-spec`)

Usa este skill cada vez que inicies una **nueva conversación limpia** asumiendo un nuevo rol del reto (*Arquitecto de Dominio*, *Tech Lead MCP*, *Ingeniero de Agentes* o *QA & Seguridad*).

## Pasos Obligatorios de Reconciliación de Contexto

1. **Lectura en Paralelo de Fuentes de Verdad**:
   En un solo turno, lee en paralelo:
   - `HANDOFF.md` (estado actual, misión activa, bloqueos y recursos creados).
   - `.env` (si existe, para conocer `GOOGLE_CLOUD_PROJECT`, `PARTICIPANT_ID`, IDs de `Model Armor`, `DLP` y `Agent Runtime`).
   - Los encabezados de `specs/*/spec.md` (`STATUS: TODO | DRAFT | APPROVED`) y `.agents/contract_drift_report.json` (si existe).
   - Ejecuta `git log --oneline -n 5 && git status -s` para conocer los últimos cambios reales en el repositorio.

2. **Reporte Ejecutivo de Recepción de Turno (Máximo 10 líneas)**:
   Presenta al participante un resumen claro con:
   - **Qué ya está completado y verificado**.
   - **Qué defectos, brechas o pendientes dejó el turno anterior** en `HANDOFF.md`.
   - **Cuál es el estado de aprobación de cada `spec.md`** (`TODO`, `DRAFT` o `APPROVED`).
   - **Acción inmediata propuesta** para la misión actual, respetando los guardrails de `hooks.json`.

3. **Cierre de Turno (Al terminar la Misión)**:
   Antes de pedirle al participante que abra `+ New Conversation` para el siguiente relevo:
   - Actualiza `HANDOFF.md` con la fecha/hora, el sombrero completado, los nombres de recursos en GCP (`us-west1`), decisiones técnicas tomadas y la lista exacta de tareas para el siguiente rol.
   - Verifica con `git status` y sugiere o ejecuta el `git commit` limpio del hito.
