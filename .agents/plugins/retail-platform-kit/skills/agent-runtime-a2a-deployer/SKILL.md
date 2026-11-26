---
name: agent-runtime-a2a-deployer
description: >-
  Construye y despliega agentes multi-dominio en Gemini Enterprise Agent Platform — Agent Runtime (us-west1)
  con Agent Platform Sessions & Memory Bank, descubrimiento dinámico de MCP en Agent Registry con OIDC
  header_provider, protocolo A2A v1.0 (to_a2a / RemoteA2aAgent) y uso exclusivo de la familia Gemini 4
  (gemini-4-carbon, gemini-4-neon y gemini-4-hydrogen).
---

# Skill: Orquestación en `Agent Runtime`, `Agent Registry`, Protocolo `A2A v1.0` y Familia `Gemini 4`

Usa este skill en la **Misión 4** para construir los agentes desacoplados sobre el stack vigente de **Gemini Enterprise Agent Platform (Noviembre 2026)** utilizando exclusivamente la familia **Gemini 4 (`carbon`, `neon`, `hydrogen`)**.

---

## 1. Portafolio Gobernado Exclusivo Gemini 4 (Ruteo por Tarea)

Lee siempre los modelos desde variables de entorno (`VERTEX_MODEL_LOCATION=global` para inferencia sobre Vertex AI con ADC/Service Account, cero API keys):
- **`MODEL_REASONING = os.getenv("MODEL_REASONING", "gemini-4-carbon")`**: Razonamiento profundo multi-paso y auditoría del Comité ARB.
- **`MODEL_ORCHESTRATOR = os.getenv("MODEL_ORCHESTRATOR", "gemini-4-neon")`**: Orquestación agéntica multi-paso de baja latencia en `psa-orchestrator-runtime-<id>`.
- **`MODEL_FAST = os.getenv("MODEL_FAST", "gemini-4-hydrogen")`**: Ejecución de alta velocidad en `expansion-a2a-<id>` y clasificación estructurada de riesgo `L0–L4`.

---

## 2. Descubrimiento Dinámico del Servidor MCP desde `Agent Registry` + Token OIDC

Ningún agente debe tener la URL de Cloud Run del servidor MCP escrita a mano en su código. Usa `AgentRegistry` de `google-adk[a2a,agent-identity,mcp]` inyectando un `header_provider` OIDC para autenticar contra el servicio privado `--no-allow-unauthenticated`:

```python
import google.auth
import google.auth.transport.requests
from google.oauth2 import id_token
from google.adk.integrations.agent_registry import AgentRegistry

def build_oidc_header_provider(target_audience_base_url: str):
    def _provider(_context=None) -> dict[str, str]:
        auth_req = google.auth.transport.requests.Request()
        try:
            token = id_token.fetch_id_token(auth_req, target_audience_base_url)
            return {"Authorization": f"Bearer {token}"}
        except Exception:
            creds, _ = google.auth.default()
            creds.refresh(auth_req)
            id_tok = getattr(creds, "id_token", None) or creds.token
            return {"Authorization": f"Bearer {id_tok}"}
    return _provider

def discover_domain_mcp_toolset(project_id: str, participant_id: str, mcp_audience_url: str):
    registry = AgentRegistry(
        project_id=project_id,
        location="us-west1",
        header_provider=build_oidc_header_provider(mcp_audience_url),
    )
    return registry.get_mcp_toolset(
        mcp_server_name=f"mcpServers/mcp-retail-core-{participant_id}"
    )
```

---

## 3. Clasificación Estructurada de Frontera de Riesgo `L0–L4` con `gemini-4-hydrogen`

Antes de ejecutar acciones de escritura o cotización, utiliza **`gemini-4-hydrogen`** con salida estructurada Pydantic sobre Vertex AI (`vertexai=True`, cero API keys) combinada con la regla dura de umbral (`CAPEX > $1,500,000 MXN` -> `L4`):

```python
import os
from google import genai
from google.genai import types
from pydantic import BaseModel, Field

class RiskAssessment(BaseModel):
    risk_tier: str = Field(description="Uno de: L0, L1, L2, L3, L4")
    touches_critical_finance: bool = Field(description="True si toca ajustes ERP, corresponsalías o CAPEX > $1,500,000 MXN")
    rationale: str = Field(description="Justificación breve basada en la Regla 4 del Blueprint")

def classify_initiative_risk(project_id: str, summary_text: str, model_location: str = "global") -> dict:
    client = genai.Client(vertexai=True, project=project_id, location=model_location)
    model_fast = os.getenv("MODEL_FAST", "gemini-4-hydrogen")
    resp = client.models.generate_content(
        model=model_fast,
        contents=f"Clasifica el nivel de riesgo L0-L4 según el Blueprint de Interconexión IA:\n\n{summary_text}",
        config=types.GenerateContentConfig(
            temperature=0.0,
            response_mime_type="application/json",
            response_schema=RiskAssessment,
        ),
    )
    parsed: RiskAssessment = resp.parsed
    return {
        "risk_tier": "L4" if parsed.touches_critical_finance else parsed.risk_tier,
        "touches_critical_finance": parsed.touches_critical_finance,
        "rationale": parsed.rationale,
        "model_used": model_fast,
    }
```

---

## 4. Interconexión Multi-Agente con Protocolo `A2A v1.0` (Reglas 5 y 7)

1. **Agente de Dominio Expansión (`services/expansion_a2a/`)**:
   - Usa `MODEL_FAST = "gemini-4-hydrogen"` + callbacks de `Model Armor + DLP` + herramientas `get_retail_capability_map` y `evaluate_store_opening_readiness` descubiertas desde `Agent Registry`.
   - Expón su interfaz estándar **A2A v1.0** con `to_a2a(expansion_agent)` (sirviendo automáticamente `/.well-known/agent.json`).
2. **Orquestador PSA v2 en `Agent Runtime` (`services/psa_orchestrator/`)**:
   - Usa `MODEL_ORCHESTRATOR = "gemini-4-neon"` y subagente validador ARB en `MODEL_REASONING = "gemini-4-carbon"`.
   - Conecta al Agente de Expansión como subagente remoto vía:
     ```python
     from google.adk.agents.remote_a2a_agent import RemoteA2aAgent, AGENT_CARD_WELL_KNOWN_PATH

     expansion_remote_agent = RemoteA2aAgent(
         name="expansion_domain_agent",
         description="Agente especialista del dominio Expansión para validar factibilidad física de tienda, cuarto frío y abasto inicial.",
         agent_card=f"{EXPANSION_A2A_URL}{AGENT_CARD_WELL_KNOWN_PATH}",
         use_legacy=False,
     )
     ```
   - Despliégalo en **Agent Runtime (`us-west1`)** usando `agentplatform.Client(project=PROJECT_ID, location="us-west1")` (`client.runtimes.create(..., config={"display_name": f"psa-orchestrator-runtime-{PARTICIPANT_ID}", "service_account": f"sa-psa-{PARTICIPANT_ID}@{PROJECT_ID}.iam.gserviceaccount.com"})`) o `agents-cli deploy`, vinculándolo a **Agent Platform Sessions** y **Agent Platform Memory Bank**.
