---
name: mcp-registry-publisher
description: >-
  Construye el Servidor MCP Remoto Reutilizable con FastMCP (Streamable HTTP /mcp) conectado a BigQuery
  (incluyendo cola_aprobaciones_l4), lo despliega de forma privada en Cloud Run (us-west1) y lo registra
  declarativamente con toolspec.json en Google Cloud Agent Registry.
---

# Skill: Servidor MCP Remoto Reutilizable + Publicación en `Agent Registry` (`us-west1`)

Usa este skill en la **Misión 3** para transformar el borrador defectuoso de `services/mcp_retail_core/` en un servidor MCP empresarial reutilizable por múltiples agentes.

---

## 1. Esquema Real en BigQuery (`us-west1` — Dataset `psa_governance_<PARTICIPANT_ID>`)

Asegura que el dataset aislado del participante en `us-west1` cuente con estas **4 tablas reales** (sembradas desde `./data/`):
1. `catalogo_tarifas`: Roles oficiales, área y `tarifa_base_mensual` en MXN.
2. `mapa_capacidades_retail`: Los 9 dominios del negocio, sistemas core y reglas 5.2 vs 5.4.
3. `registro_dictamenes_psa`: Bitácora histórica con deduplicación por `idempotency_key`.
4. **`cola_aprobaciones_l4` (Nueva en Track 2 — Regla 4 `Propose & Approve`)**:
   - `proposal_id` (`STRING`), `idempotency_key` (`STRING`), `correlation_id` (`STRING`), `created_at` (`TIMESTAMP`), `participant_id` (`STRING`), `project_name` (`STRING`), `domain` (`STRING`), `risk_tier` (`STRING`), `decision_probability` (`FLOAT64`), `monthly_run_rate_mxn` (`FLOAT64`), `total_project_cost_mxn` (`FLOAT64`), `approval_status` (`STRING`: `PENDING_HUMAN_APPROVAL_L4` | `APPROVED_BY_HUMAN` | `REJECTED_BY_HUMAN`), `reviewed_by` (`STRING`), `review_justification` (`STRING`), `reviewed_at` (`TIMESTAMP`), `payload_json` (`STRING`).

---

## 2. Implementación del Servidor MCP (`FastMCP` + `Streamable HTTP`)

En `services/mcp_retail_core/server.py`:
- Usa `FastMCP("RetailCoreGovernanceMCP", stateless_http=True)` para escalado horizontal sin afinidad de sesión en Cloud Run.
- Implementa exactamente las herramientas definidas en `specs/01-mcp-retail-core/toolspec.json` para mantener `.agents/contract_drift_report.json` en `in_sync: true`:
  1. `get_retail_capability_map(domain_filter: str = "") -> dict` (`L0`)
  2. `evaluate_store_opening_readiness(store_code: str, sales_floor_m2: float, cold_room_m2: float, cold_doors: int, gondola_sections: int) -> dict` (`L1` — usada por el Agente A2A de Expansión)
  3. `calculate_deterministic_quote(project_name: str, duration_months: int, line_items: list[dict], idempotency_key: str, one_off_mxn: float = 0.0, touches_financial_core: bool = False) -> dict` (`L2` / `L4`):
     - Verifica primero `idempotency_key` en BigQuery.
     - Calcula montos exactos desde `catalogo_tarifas` (roles no catalogados -> `TBD`).
     - Si `touches_financial_core` es `True` o `total_project_cost_mxn > 1500000` (`umbral_capex_l4_mxn`), inserta automáticamente la propuesta en `cola_aprobaciones_l4` con `approval_status="PENDING_HUMAN_APPROVAL_L4"` y **prohíbe** marcarla como aprobada autónomamente.
  4. `list_l4_approvals(status_filter: str = "ALL") -> dict` (`L0`)
  5. `resolve_l4_approval(proposal_id: str, action: str, reviewer_email: str, justification: str, idempotency_key: str) -> dict` (`L4 Human-Action` — exige `justification` con mínimo 15 caracteres).

---

## 3. Despliegue Privado en Cloud Run y Registro en `Agent Registry (`us-west1`)`

1. **Desplegar como servicio privado con escala a cero**:
   ```bash
   gcloud run deploy mcp-retail-core-${PARTICIPANT_ID} \
     --source services/mcp_retail_core \
     --project "${GOOGLE_CLOUD_PROJECT}" \
     --region "us-west1" \
     --service-account "sa-psa-${PARTICIPANT_ID}@${GOOGLE_CLOUD_PROJECT}.iam.gserviceaccount.com" \
     --no-allow-unauthenticated \
     --min-instances 0 \
     --max-instances 3 \
     --labels "workshop=psa-track2,participant=${PARTICIPANT_ID},layer=mcp-server" \
     --set-env-vars "GOOGLE_CLOUD_PROJECT=${GOOGLE_CLOUD_PROJECT},GCP_REGION=us-west1,PARTICIPANT_ID=${PARTICIPANT_ID},BQ_DATASET=psa_governance_${PARTICIPANT_ID}"
   ```
2. **Registrar declarativamente en Google Cloud Agent Registry (`us-west1`) usando `toolspec.json`**:
   ```bash
   MCP_URL=$(gcloud run services describe mcp-retail-core-${PARTICIPANT_ID} --project="${GOOGLE_CLOUD_PROJECT}" --region="us-west1" --format="value(status.url)")

   gcloud agent-registry services create mcp-retail-core-${PARTICIPANT_ID} \
     --project="${GOOGLE_CLOUD_PROJECT}" \
     --location="us-west1" \
     --display-name="Retail Core & FinOps MCP (${PARTICIPANT_ID})" \
     --mcp-server-spec-type=tool-spec \
     --mcp-server-spec-content="specs/01-mcp-retail-core/toolspec.json" \
     --interfaces="url=${MCP_URL}/mcp,protocolBinding=jsonrpc"
   ```
3. **Verificar el catálogo en GCP**:
   ```bash
   gcloud agent-registry mcp-servers list --project="${GOOGLE_CLOUD_PROJECT}" --location="us-west1"
   ```
