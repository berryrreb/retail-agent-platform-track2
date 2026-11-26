# Reglas Corporativas Portables — Retail Agent Platform Kit (ARB 2026)

Siempre que este plugin esté habilitado en un repositorio que contenga `specs/` o `HANDOFF.md`, aplica obligatoriamente estos estándares:

1. **Ingeniería Spec-Driven (SDD)**:
   - Nunca implementes ni modifiques código productivo en `services/` si el archivo `spec.md` correspondiente en `specs/` no tiene `STATUS: APPROVED`.
   - Todo contrato de herramienta MCP debe declararse primero en `toolspec.json` para registrarse en **Google Cloud Agent Registry (`us-west1`)**.
2. **Handoff Continuo y Modo Mentor Activo**:
   - Al iniciar una sesión donde exista `HANDOFF.md`, revisa su estado antes de proponer cambios.
   - Nunca ejecutes toda una misión como "caja negra": explica brevemente el *por qué* técnico de cada pieza, pide al usuario tomar las decisiones de diseño clave, corre `python3 scripts/verify_mission.py --mission <N>` al cerrar cada misión y actualiza `HANDOFF.md` dejando claro cómo reutilizar lo construido en otros dominios del negocio.
3. **Seguridad, Portafolio Exclusivo Gemini 4 y Plataforma GCP (Noviembre 2026)**:
   - Infraestructura, datos, `Agent Runtime`, `Agent Registry`, `Model Armor` (`modelarmor.us-west1.rep.googleapis.com`) y `Cloud DLP` viven en **`us-west1` (Oregon)**.
   - **Portafolio exclusivo Gemini 4**: Usa únicamente **`gemini-4-carbon`** (razonamiento profundo y auditoría ARB), **`gemini-4-neon`** (orquestación agéntica multi-paso) y **`gemini-4-hydrogen`** (ejecución de alta velocidad en agentes de dominio y clasificación `L0–L4`) sobre Vertex AI (`GOOGLE_GENAI_USE_VERTEXAI=TRUE`, `VERTEX_MODEL_LOCATION=global`, cero API Keys). Está prohibido usar modelos `gemini-3.x` o anteriores.
   - Usa callbacks de ADK (`before_model_callback`, `before_tool_callback`, `after_model_callback`) para ejecutar **Model Armor + Cloud DLP** en local (`adk web`), en evaluación (`adk eval`) y en **Agent Runtime**.
   - Toda operación `L4` debe detenerse en estado `PENDING_HUMAN_APPROVAL_L4` en BigQuery (`cola_aprobaciones_l4`).
