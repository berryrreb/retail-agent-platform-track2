# Especificación Técnica: Orquestador PSA v2 en Agent Runtime + Portal Human-in-the-Loop L4

- **ID de Módulo:** `03-psa-orchestrator-runtime`
- **STATUS:** `TODO` <!-- ⚠️ Esqueleto vacío dejado por Sofía: completar con /grill-me, /plan y /spec-architect -->
- **Owner Squad:** Arquitectura Empresarial & Comité ARB
- **Región GCP:** `us-west1` (Oregon) | **Model Routing Familia Gemini 4:** `global`

---

## Pendiente de Especificar en Misión 2
1. Arquitectura sobre **Gemini Enterprise Agent Platform — Agent Runtime (`us-west1`)** conectada a **Agent Platform Sessions & Memory Bank**, usando exclusivamente la familia **Gemini 4** (`gemini-4-neon` para orquestación, `gemini-4-carbon` para auditoría ARB y `gemini-4-hydrogen` para clasificación ágil `L0–L4`).
2. Escudo de 3 capas con **Model Armor (`modelarmor.us-west1.rep.googleapis.com`)** + **Cloud DLP Advanced SDP** (`sdp-inspect-<id>` / `sdp-deid-<id>`).
3. Clasificación estructurada `L0–L4` con `gemini-4-hydrogen`, delegación `RemoteA2aAgent` al Agente de Expansión y descubrimiento MCP en `Agent Registry`.
4. Contrato JSON exacto entre Backend y `static/app.js` (incluyendo Telemetría Model Armor/DLP, Bandeja `cola_aprobaciones_l4` y Visor `Agent Registry`) + suite `adk eval`.
