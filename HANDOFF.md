# 📋 Bitácora Viva de Relevo de Ingeniería (`HANDOFF.md`)

> **Propósito de este archivo:** En un equipo que construye con **Spec-Driven Development (SDD)** en Antigravity, el contexto **nunca** debe quedarse encerrado en el chat local de una persona. Cada vez que un integrante cierra un bloque o misión, actualiza este archivo para que el siguiente compañero (o tu siguiente sesión limpia con `@resume-from-spec`) retome el proyecto en segundos sin perder decisiones ni romper contratos.

---

## 🕒 Última Actualización — Cierre Parcial de Sprint 1 (Relevo Inicial)
- **Autora saliente:** Sofía M. (*Arquitecta de Plataforma — saliendo de vacaciones*)
- **Estado Global del Proyecto:** `🟡 EN RELEVO — REQUIERE RESCATE SPEC-DRIVEN ANTES DE IMPLEMENTAR`
- **Región Objetivo GCP:** `us-west1` (Oregon) | **Ruteo Familia Gemini 4 (`carbon`, `neon`, `hydrogen`):** `global`

---

## 1. ¿Qué sí dejé listo antes de irme?
1. **Reglas y Decisiones Arquitectónicas (`GEMINI.md`, `DESIGN.md`, `docs/adr/`)**:
   - Acordamos con el Comité ARB migrar del agente monolítico del Track 1 hacia **Gemini Enterprise Agent Platform** actualizada a noviembre 2026:
     - **Agent Runtime (`us-west1`)** + **Agent Platform Sessions & Memory Bank**.
     - **Google Cloud Agent Registry (`us-west1`)** como catálogo único para descubrir nuestro servidor MCP (`toolspec.json`), agentes A2A y skills corporativos (`SkillRevision`).
     - **Defensa en Profundidad (`ADR-002`)** con **Model Armor (`modelarmor.us-west1.rep.googleapis.com`)** + **Sensitive Data Protection / Cloud DLP Avanzado** (`InspectTemplate` + `DeidentifyTemplate`) en callbacks de ADK.
2. **Datasets Semilla y Suite de Red Teaming (`data/`)**:
   - Catálogo de tarifas v2026.11 (`umbral_capex_l4_mxn = $1,500,000 MXN`), mapa de los 9 dominios actualizado, casos multi-dominio y **5 ataques reales de Red Teaming** en `data/redteam_minutas_adversariales.json`.
3. **Plugin Corporativo Autodescubrible (`.agents/plugins/retail-platform-kit/`)**:
   - Dejé el paquete ubicado en `.agents/plugins/retail-platform-kit/` siguiendo el estándar oficial (`plugin.json` con `$schema`, `assets/logo.svg`, `rules/AGENTS.md`, `hooks.json` + `scripts/*.py`, los 2 subagentes `arb-spec-reviewer` y `security-iam-auditor`, y los 5 skills) para que Antigravity lo cargue automáticamente al abrir el repo. En la **Misión 1** lo validarás con `agy plugin validate --strict`, lo instalarás globalmente con `agy plugin install` y publicarás su skill de seguridad en `Agent Registry`.

---

## 2. ⚠️ ¿Qué quedó incompleto o con deuda técnica y necesitas rescatar?
Por prisas del viernes cometí el mismo error del Track 1: empecé a escribir `services/mcp_retail_core/server_draft.py` sin terminar las especificaciones en `specs/`. El pre-check del ARB nos marcó **3 bloqueos críticos**:
1. **Especificaciones inconclusas (`specs/`)**:
   - `specs/01-mcp-retail-core/spec.md` sigue en `STATUS: DRAFT` y `toolspec.json` solo tiene 1 herramienta mal nombrada (`get_capability_map` vs `fetch_capabilities_from_bq`).
   - `specs/02-expansion-a2a-agent/spec.md` y `specs/03-psa-orchestrator-runtime/spec.md` están en `STATUS: TODO`.
2. **Prototipo `server_draft.py` inseguro y sin frontera `L4`**:
   - No consulta BigQuery real, no valida `idempotency_key`, usa un regex básico de correo en vez de `Model Armor + Cloud DLP`, y marca cotizaciones millonarias como `AUTO_APPROVED` (violando la Regla 4 `Propose & Approve` y omitiendo la tabla `cola_aprobaciones_l4`).
3. **Aún no existen `services/expansion_a2a/`, `services/psa_orchestrator/` ni `workflows/arb_release_gate.py`**.

---

## 3. 🎯 Orden Exacto para quien tome este Relevo (Tus 6 Misiones)
- [ ] **Misión 1 (Ingeniero de Plataforma):** Configurar tu `.env` aislado (`<PARTICIPANT_ID>`), verificar el plugin autodescubierto en `.agents/plugins/retail-platform-kit/`, probar en vivo cómo los hooks bloquean malas prácticas y publicar tu primer `SkillRevision` en **Google Cloud Agent Registry (`us-west1`)**.
- [ ] **Misión 2 (Handoff #1 — Arquitecto de Dominio, en nueva conversación):** Auditar las brechas heredadas con `arb-spec-reviewer`, usar `/grill-me` y `/plan` con `@spec-architect` para completar las 3 carpetas de `specs/` (`spec.md`, `toolspec.json`, esquemas UI/API y `.evalset.json`), aprobarlas (`STATUS: APPROVED`), actualizar este `HANDOFF.md` y hacer commit.
- [ ] **Misión 3 (Handoff #2 — Tech Lead Seguridad & MCP, en nueva conversación):** Retomar con `@resume-from-spec`, aprovisionar tus plantillas reales de **Cloud DLP** y **Model Armor (`us-west1`)**, extender BigQuery (`cola_aprobaciones_l4`), desplegar `mcp-retail-core-<id>` privado con OIDC y registrarlo en **Agent Registry (`us-west1`)** + conectarlo a tu `mcp_config.json` local.
- [ ] **Misión 4 (Handoff #3 — Ingeniero de Agentes, en nueva conversación):** Retomar desde `HANDOFF.md` + `specs/` y usar `/teamwork` para construir el Agente de Expansión con **A2A v1.0** (`gemini-4-hydrogen`), desplegar el Orquestador PSA v2 en **Agent Runtime (`us-west1`)** (`gemini-4-neon` + auditor `gemini-4-carbon`) con **Sessions & Memory Bank**, y levantar el Portal Material Design 3 v2.0 con Bandeja `L4` y Telemetría de `Model Armor`.
- [ ] **Misión 5 (Handoff #4 — QA, Red Team & Release ARB, en nueva conversación):** Ejecutar `adk eval` (funcional + los 5 vectores de `redteam_minutas_adversariales.json`), correr un workflow paralelo de auditoría con `run_workflow` (`workflows/arb_release_gate.py`) y capturar un aprendizaje real en tu plugin usando `/learn`.
- [ ] **Misión 6 (Operación E2E & FinOps):** Ejecutar las pruebas extremo a extremo en la nube, documentar el relevo hacia un hipotético Sprint 3 en este `HANDOFF.md` y (cuando termines de demostrarlo) ejecutar la limpieza de recursos para \$0 residual.
