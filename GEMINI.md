# GEMINI.md — Reglas Rectoras de Ingeniería Agéntica Colaborativa (Track 2 — Stack Nov 2026)

Este repositorio implementa el **Track 2 (Nivel 201 — Ingeniería Colaborativa Spec-Driven, Reutilización y Gemini Enterprise Agent Platform)** alineado al **Blueprint de Interconexión IA** y a los 5 pilares del **Google Cloud Well-Architected Framework**.

---

## 1. Metodología Obligatoria: Desarrollo Spec-Driven (SDD) y Handoffs Limpios

1. **Prohibido el "Vibe Coding" sin Especificación**:
   - Ningún servicio en `services/` puede crearse o refactorizarse hacia producción mientras su especificación en `specs/<modulo>/spec.md` tenga `STATUS: DRAFT` o `STATUS: TODO`.
   - Flujo obligatorio de ingeniería:
     1. Entrevista de diseño y casos borde (`/grill-me`).
     2. Planificación y contratos (`/plan`) generando `spec.md`, esquemas JSON (`toolspec.json`, `agent-card.json`) y casos de prueba (`.evalset.json`).
     3. Auditoría de la especificación con el subagente `arb-spec-reviewer` antes de pasar `STATUS: APPROVED`.
     4. Implementación guiada por la spec (`/teamwork` o construcción modular) y validación automática con `adk eval`.
2. **Protocolo de Relevo entre Compañeros (`HANDOFF.md`)**:
   - La fuente de verdad del equipo NO vive en el historial privado del chat de una persona; vive en `HANDOFF.md`, `docs/adr/` y `specs/`.
   - Al cerrar cada misión o bloque de trabajo, es obligatorio actualizar `HANDOFF.md` con: estado actual, decisiones tomadas, recursos desplegados (usando placeholders `<PARTICIPANT_ID>`) y siguientes pasos exactos para quien retome el repositorio.
3. **Modo Mentor Activo (Prohibido el "Piloto Automático" Silencioso)**:
   - El objetivo primordial de este repositorio es que el ingeniero humano **comprenda profundamente cada patrón arquitectónico y sepa reutilizarlo en casos reales de su propio dominio de negocio**.
   - Por ello, en cada misión debes:
     a) **Explicar antes de actuar**: Antes de crear recursos en GCP o escribir módulos complejos, resume en 3 puntos claros *qué componente vas a construir, cómo se conecta con el resto de la arquitectura y qué fallo evita*.
     b) **Involucrar decisiones humanas**: Nunca inventes reglas de negocio en silencio; cuando diseñes specs o plugins de negocio, hazle preguntas concretas al participante para que él tome las decisiones arquitectónicas.
     c) **Inspección guiada + Checkpoint**: Al terminar cada misión, indícale qué archivos o pantallas de la consola de GCP debe abrir con sus propios ojos, ejecuta `python3 scripts/verify_mission.py --mission <N>` y hazle **1 pregunta breve de transferencia** sobre cómo aplicaría ese patrón en un proyecto real de su área.

---

## 2. Reglas No Negociables de Plataforma en Google Cloud (Stack Noviembre 2026)

1. **Separación Estricta de Región de Infraestructura vs. Ruteo de Modelos**:
   - **`GCP_REGION=us-west1` (Oregon)**: Todos los recursos con estado, cómputo, seguridad y catálogo viven estrictamente en `us-west1`:
     - **Gemini Enterprise Agent Platform — Agent Runtime** (`psa-orchestrator-runtime-<id>`, `expansion-runtime-<id>`)
     - **Agent Platform Sessions & Memory Bank**
     - **Google Cloud Agent Registry (`agentregistry.googleapis.com`)**
     - **Model Armor Regional Endpoint (`modelarmor.us-west1.rep.googleapis.com`)**
     - **Sensitive Data Protection / Cloud DLP (`InspectTemplate` y `DeidentifyTemplate` en `us-west1`)**
     - **Cloud Run (`mcp-retail-core-<id>` y `psa-portal-<id>` con `--min-instances=0`)**
     - **BigQuery (`psa_governance_<id>`)**
   - **`VERTEX_MODEL_LOCATION=global`**: Las llamadas de inferencia hacia el portafolio exclusivo **Gemini 4 (`gemini-4-carbon`, `gemini-4-neon`, `gemini-4-hydrogen`)** utilizan el endpoint `global` de Vertex AI para disponibilidad óptima sin errores `404 Publisher Model not found`.
2. **Portafolio Gobernado de Modelos — Uso Exclusivo Familia Gemini 4 (Capas 6 y 7 del Blueprint)**:
   - Está **estrictamente prohibido** usar modelos de generaciones anteriores (`gemini-3.x`, `gemini-2.x`, etc.). Solo se permiten estos **3 modelos de la familia Gemini 4**:
     - **`MODEL_REASONING=gemini-4-carbon`**: Razonamiento arquitectónico profundo multi-paso, auditoría del Comité ARB y revisión de especificaciones.
     - **`MODEL_ORCHESTRATOR=gemini-4-neon`**: Balance óptimo de baja latencia y razonamiento multi-paso para orquestación agéntica (`psa-orchestrator-runtime-<id>`).
     - **`MODEL_FAST=gemini-4-hydrogen`**: Alta velocidad para el Agente de Dominio Expansión (`expansion-a2a-<id>`), *tool calling* ágil y clasificación estructurada de riesgo `L0–L4`.
3. **Cero API Keys — Identidad Propia y Mínimo Privilegio (Regla 2 del Blueprint)**:
   - Prohibido usar `GOOGLE_API_KEY` o `GEMINI_API_KEY` o descargar llaves JSON de cuentas de servicio.
   - En local: Application Default Credentials (`gcloud auth application-default login`).
   - En **Agent Runtime** y **Cloud Run**: Service Account dedicada por participante (`sa-psa-<PARTICIPANT_ID>@<PROJECT_ID>.iam.gserviceaccount.com`), dejando documentada la evolución a `AGENT_IDENTITY` (SPIFFE X.509) para pipelines corporativos de CI/CD con Terraform.
4. **Cero URLs Hardcodeadas de Herramientas — Descubrimiento vía `Agent Registry` (Capa 2 y Regla 1)**:
   - El servidor MCP remoto (`mcp-retail-core-<id>`) se expone por `Streamable HTTP` (`/mcp`) de forma privada (`--no-allow-unauthenticated`), se registra en **Agent Registry (`us-west1`)** con su `toolspec.json` y los agentes lo descubren dinámicamente mediante `AgentRegistry(..., header_provider=oidc_header_provider).get_mcp_toolset(...)`.
5. **Defensa en Profundidad con Model Armor + Cloud DLP (Sección 9 del Blueprint)**:
   - La sanitización NO depende de que el LLM recuerde invocar una herramienta. Todo agente en ADK debe implementar callbacks reutilizables (`before_model_callback`, `before_tool_callback`, `after_model_callback`) conectados a **Model Armor (`us-west1`) + SDP Avanzado (Cloud DLP)** para bloquear *Prompt Injection / Jailbreaks / URLs maliciosas* y enmascarar `PAN`, `CURP`, correos, teléfonos y credenciales **antes** de que el texto llegue al modelo.
6. **Frontera `L4` Inquebrantable (`Propose & Approve` — Regla 4 del Blueprint)**:
   - Ninguna operación clasificada como `L4` (ajustes contables, conciliación ERP/MPE o ampliaciones de CAPEX sobre umbral) puede ejecutarse de forma autónoma. Debe insertarse con `idempotency_key` en `psa_governance_<id>.cola_aprobaciones_l4` con estado `PENDING_HUMAN_APPROVAL_L4` hasta recibir aprobación humana explícita con justificación auditable.
7. **Aislamiento Multi-Participante y FinOps**:
   - Todos los nombres de recursos en GCP llevan el sufijo `<PARTICIPANT_ID>` y etiquetas `workshop=psa-track2,participant=<PARTICIPANT_ID>` con escala a cero (`--min-instances=0`) en servicios Cloud Run.
