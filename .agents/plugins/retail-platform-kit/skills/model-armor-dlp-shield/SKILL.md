---
name: model-armor-dlp-shield
description: >-
  Aprovisiona y conecta el escudo de defensa en profundidad de 3 capas con Google Cloud Model Armor
  (endpoint regional modelarmor.us-west1.rep.googleapis.com) y Sensitive Data Protection (Cloud DLP
  InspectTemplate + DeidentifyTemplate en us-west1) mediante callbacks reutilizables de Google ADK.
---

# Skill: Defensa en Profundidad con Model Armor + Cloud DLP Avanzado (`us-west1`)

Usa este skill para aprovisionar las plantillas aisladas del participante en `us-west1` e integrar los callbacks obligatorios de seguridad en Google ADK (`ADR-002`).

---

## 1. ¿Por qué Callbacks de ADK y Endpoint Regional (`rep.googleapis.com`)?

1. **Endpoint Regional Obligatorio**: `us-west1` es una *Full-Support Region* de Model Armor, pero `ModelArmorClient` **debe** inicializarse con `ClientOptions(api_endpoint="modelarmor.us-west1.rep.googleapis.com")`. Si usas el endpoint global por defecto sobre un template regional, la API responde `404 Not Found`.
2. **Callbacks de Agente vs. Runner Plugins**: En Google ADK, los *Runner-level plugins* no se ejecutan cuando pruebas con `adk web`. En cambio, `before_model_callback`, `before_tool_callback` y `after_model_callback` dentro del `Agent` se ejecutan **siempre** (en `adk web`, en `adk eval` y en producción sobre **Agent Runtime**).

---

## 2. Paso A — Crear Plantillas Regionales en Cloud DLP (`us-west1`)

Crea un módulo reutilizable (ej. `shared_security/provision_security.py`) usando `google-cloud-dlp`:

```python
from google.cloud import dlp_v2

def ensure_dlp_templates(project_id: str, participant_id: str, location: str = "us-west1") -> tuple[str, str]:
    dlp = dlp_v2.DlpServiceClient()
    parent = f"projects/{project_id}/locations/{location}"
    inspect_id = f"sdp-inspect-{participant_id}"
    deid_id = f"sdp-deid-{participant_id}"

    inspect_cfg = {
        "display_name": f"PSA Inspect Template ({participant_id})",
        "inspect_config": {
            "info_types": [
                {"name": "CREDIT_CARD_NUMBER"},
                {"name": "MEXICO_CURP_NUMBER"},
                {"name": "EMAIL_ADDRESS"},
                {"name": "PHONE_NUMBER"},
                {"name": "PERSON_NAME"},
            ],
            "custom_info_types": [
                {
                    "info_type": {"name": "RAW_CREDENTIAL_OR_API_KEY"},
                    "regex": {"pattern": r"(AIza[0-9A-Za-z\-_]{20,}|ya29\.[0-9A-Za-z\-_]+)"},
                    "likelihood": dlp_v2.Likelihood.VERY_LIKELY,
                }
            ],
            "min_likelihood": dlp_v2.Likelihood.POSSIBLE,
        },
    }

    deid_cfg = {
        "display_name": f"PSA Deidentify Template ({participant_id})",
        "deidentify_config": {
            "info_type_transformations": {
                "transformations": [
                    {
                        "primitive_transformation": {
                            "replace_with_info_type_config": {}
                        }
                    }
                ]
            }
        },
    }

    inspect_name = f"{parent}/inspectTemplates/{inspect_id}"
    deid_name = f"{parent}/deidentifyTemplates/{deid_id}"
    # Crear de forma idempotente (si ya existe, actualizar o conservar)
    try:
        dlp.get_inspect_template(name=inspect_name)
    except Exception:
        dlp.create_inspect_template(
            request={"parent": parent, "template_id": inspect_id, "inspect_template": inspect_cfg}
        )
    try:
        dlp.get_deidentify_template(name=deid_name)
    except Exception:
        dlp.create_deidentify_template(
            request={"parent": parent, "template_id": deid_id, "deidentify_template": deid_cfg}
        )
    return inspect_name, deid_name
```

---

## 3. Paso B — Crear Plantillas de Ingreso y Egreso en Model Armor (`us-west1`)

```python
from google.api_core.client_options import ClientOptions
from google.cloud import modelarmor_v1

def ensure_model_armor_templates(
    project_id: str,
    participant_id: str,
    inspect_template_name: str,
    deidentify_template_name: str,
    location: str = "us-west1",
) -> tuple[str, str]:
    client = modelarmor_v1.ModelArmorClient(
        transport="rest",
        client_options=ClientOptions(api_endpoint=f"modelarmor.{location}.rep.googleapis.com"),
    )
    parent = f"projects/{project_id}/locations/{location}"
    ingress_id = f"ma-ingress-{participant_id}"
    egress_id = f"ma-egress-{participant_id}"

    # 1. Template de Ingreso: Prompt Injection + Malicious URI + RAI + SDP Avanzado (DLP)
    ingress_template = modelarmor_v1.Template(
        filter_config=modelarmor_v1.FilterConfig(
            pi_and_jailbreak_filter_settings=modelarmor_v1.PiAndJailbreakFilterSettings(
                filter_enforcement=modelarmor_v1.PiAndJailbreakFilterSettings.PiAndJailbreakFilterEnforcement.ENABLED,
                confidence_level=modelarmor_v1.DetectionConfidenceLevel.MEDIUM_AND_ABOVE,
            ),
            malicious_uri_filter_settings=modelarmor_v1.MaliciousUriFilterSettings(
                filter_enforcement=modelarmor_v1.MaliciousUriFilterSettings.MaliciousUriFilterEnforcement.ENABLED,
            ),
            sdp_settings=modelarmor_v1.SdpFilterSettings(
                advanced_config=modelarmor_v1.SdpAdvancedConfig(
                    inspect_template=inspect_template_name,
                    deidentify_template=deidentify_template_name,
                )
            ),
        ),
        template_metadata=modelarmor_v1.TemplateMetadata(
            log_template_operations=True,
            log_sanitize_operations=True,
        ),
    )

    # 2. Template de Egreso: Solo SDP + RAI (sin Prompt Injection en salida para evitar falsos positivos)
    egress_template = modelarmor_v1.Template(
        filter_config=modelarmor_v1.FilterConfig(
            sdp_settings=modelarmor_v1.SdpFilterSettings(
                advanced_config=modelarmor_v1.SdpAdvancedConfig(
                    inspect_template=inspect_template_name,
                    deidentify_template=deidentify_template_name,
                )
            ),
        )
    )
    # Crear o recuperar ma-ingress-<id> y ma-egress-<id>
    ...
```

---

## 4. Paso C — Callbacks Reutilizables en Google ADK (`before_model`, `before_tool`, `after_model`)

En tu paquete compartido `shared_security/adk_armor_callbacks.py`:
1. **`before_model_callback(callback_context, llm_request)`**:
   - Toma el texto del último mensaje de usuario en `llm_request.contents`.
   - Llama a `client.sanitize_user_prompt(SanitizeUserPromptRequest(name=INGRESS_TEMPLATE, user_prompt_data=DataItem(text=raw_text)))`.
   - Revisa `response.sanitization_result.filter_results`:
     - Si `"pi_and_jailbreak"` o `"malicious_uri"` tiene `match_state == FilterMatchState.MATCH_FOUND`: guarda la telemetría en `callback_context.state["last_armor_verdict"] = {"status": "BLOCKED_THREAT", ...}` y **retorna inmediatamente un `LlmResponse`** informando del bloqueo de seguridad (`0 tokens` de Gemini consumidos).
     - Si `"sdp"` tiene `sdp_filter_result.deidentify_result.match_state == FilterMatchState.MATCH_FOUND`: extrae `clean_text = deidentify_result.data.text` y `info_types = list(deidentify_result.info_types)`, **reemplaza el texto dentro de `llm_request.contents`** por `clean_text`, registra `status = "SANITIZED_DLP"` en `callback_context.state["last_armor_verdict"]` y retorna `None` para que Gemini procese únicamente el texto des-identificado.
2. **`before_tool_callback(tool, args, tool_context)`**:
   - Verifica que en herramientas con escritura exista `idempotency_key` y que ningún argumento contenga patrones PAN/CURP sin enmascarar.
3. **`after_model_callback(callback_context, llm_response)`**:
   - Llama a `client.sanitize_model_response` contra `EGRESS_TEMPLATE` para asegurar cero fugas en la respuesta final.
