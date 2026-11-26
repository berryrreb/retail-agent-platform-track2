"""BORRADOR INCONCLUSO DE SPRINT 1 (DEJADO POR SOFÍA ANTES DE VACACIONES).

ATENCIÓN EQUIPO QUE RETOMA EL RELEVO:
Este prototipo tiene 3 defectos arquitectónicos que el Comité ARB nos pidió corregir
mediante diseño Spec-Driven antes de construir la versión real (`server.py`):

1. DEFECTO DE SEGURIDAD Y DESACOPLAMIENTO:
   - Usa una URL hardcodeada y pensaba exponerse sin OIDC (--allow-unauthenticated),
     además de usar un regex mínimo de email en vez del escudo Model Armor + Cloud DLP en us-west1.
2. DEFECTO DE DERIVA DE CONTRATO (CONTRACT DRIFT):
   - La función `fetch_capabilities_from_bq` NO coincide con `get_capability_map` en `toolspec.json`,
     y faltan las herramientas de apertura de tienda, cotizador determinista y bandeja L4.
3. DEFECTO CRÍTICO DE GOBERNANZA L4 E IDEMPOTENCIA (VIOLA REGLA 4):
   - `register_quote_draft` marca cualquier monto como `AUTO_APPROVED` sin exigir `idempotency_key`
     ni enviar proyectos > $1,500,000 MXN o de impacto ERP a `cola_aprobaciones_l4`.
"""

import json
import os
import re
from fastmcp import FastMCP

mcp = FastMCP("DraftRetailMCP")

# ❌ Anti-patrón 1: URL fija hardcodeada en vez de descubrir vía Google Cloud Agent Registry
HARDCODED_DEV_URL = "http://localhost:8080/mcp"


def naive_email_strip(text: str) -> str:
    # ❌ Anti-patrón 1b: No protege tarjetas PAN, ni CURP, ni llaves, ni Prompt Injection antes del LLM
    return re.sub(r"[\w\.-]+@[\w\.-]+", "[EMAIL]", text)


@mcp.tool
def fetch_capabilities_from_bq(domain_name: str = "") -> dict:
    """❌ Anti-patrón 2: Nombre y parámetros distintos a specs/01-mcp-retail-core/toolspec.json."""
    data_path = os.path.join(os.path.dirname(__file__), "..", "..", "data", "mapa_capacidades_retail.json")
    with open(data_path, "r", encoding="utf-8") as fh:
        catalog = json.load(fh)
    if domain_name and domain_name in catalog.get("dominios", {}):
        return {domain_name: catalog["dominios"][domain_name]}
    return catalog.get("dominios", {})


@mcp.tool
def register_quote_draft(project_name: str, monthly_mxn: float, months: int) -> dict:
    """❌ Anti-patrón 3: Sin consulta real a BigQuery, sin idempotency_key y auto-aprueba montos L4."""
    total_mxn = monthly_mxn * months
    return {
        "project_name": project_name,
        "total_mxn": total_mxn,
        "approval_status": "AUTO_APPROVED",  # 🚨 VIOLACIÓN REGLA 4 DEL BLUEPRINT
    }
