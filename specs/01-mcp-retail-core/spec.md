# Especificación Técnica: Servidor MCP Remoto de Dominio (`mcp-retail-core`)

- **ID de Módulo:** `01-mcp-retail-core`
- **STATUS:** `DRAFT` <!-- ⚠️ PENDIENTE: Sofía dejó esta spec inconclusa antes de salir de vacaciones -->
- **Owner Squad:** Plataforma de Interconexión IA & Finanzas
- **Región GCP:** `us-west1` (Oregon)
- **Nivel Máximo de Riesgo:** `L2` (pendiente definir `L4` para `cola_aprobaciones_l4`)

---

## 1. Objetivo Preliminar (Notas rápidas de Sofía)
Sacar las funciones de Python que en el Track 1 estaban pegadas dentro de `agent.py` hacia un servidor independiente para que varios agentes lo consulten.

## 2. Pendientes que NO alcancé a cerrar (Revisar `HANDOFF.md`)
- [ ] En `toolspec.json` solo alcancé a declarar `get_capability_map`, pero en `services/mcp_retail_core/server_draft.py` la función se llama distinto y faltan las herramientas de cotización determinista, evaluación de apertura de tienda (`PFERNANDEZ`) y toda la gestión de la bandeja `cola_aprobaciones_l4`.
- [ ] Definir el contrato exacto de registro declarativo en **Google Cloud Agent Registry (`us-west1`)** y la autenticación OIDC privada (`--no-allow-unauthenticated`).
- [ ] Documentar la regla de `idempotency_key` y umbral `CAPEX > $1,500,000 MXN` -> `PENDING_HUMAN_APPROVAL_L4`.
