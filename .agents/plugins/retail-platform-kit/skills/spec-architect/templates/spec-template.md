# Especificación Técnica: <NOMBRE_DEL_COMPONENTE>

- **ID de Módulo:** `<01 | 02 | 03>-<slug>`
- **STATUS:** `DRAFT` <!-- Cambiar a APPROVED únicamente tras validación de arb-spec-reviewer -->
- **Owner Squad:** Arquitectura & Plataforma de Interconexión IA
- **Región GCP:** `us-west1` (Oregon) | **Ruteo Modelos:** `global` / `us-west1`
- **Nivel Máximo de Riesgo:** `<L0 | L1 | L2 | L3 | L4 (Propose & Approve)>`

---

## 1. Objetivo de Negocio y Alcance de Dominio
Describe qué problema resuelve, qué dominios del catálogo toca y qué **NO** debe hacer este componente (respetando Reglas 3, 5 y 7 del Blueprint).

## 2. Brechas Heredadas que Resuelve (Trazabilidad de Handoff)
Lista los defectos o pendientes documentados en `HANDOFF.md` que quedan corregidos con este diseño.

## 3. Arquitectura en Gemini Enterprise Agent Platform (`us-west1`)
- **Runtime / Hosting:** (`Agent Runtime` / `Cloud Run --no-allow-unauthenticated`)
- **Identidad:** `sa-psa-<PARTICIPANT_ID>@<PROJECT_ID>.iam.gserviceaccount.com` (Cero API Keys)
- **Descubrimiento:** Registro y consumo en `Google Cloud Agent Registry (us-west1)`
- **Seguridad:** Callbacks `Model Armor (modelarmor.us-west1.rep.googleapis.com)` + `Cloud DLP Advanced SDP`

## 4. Contratos de Interfaz (Inputs / Outputs / Esquemas)
Documenta las rutas, payloads JSON, manejo de errores e idempotencia (`idempotency_key` + `correlation_id`).

## 5. Criterios de Aceptación y Casos `adk eval`
1. [ ] Criterio funcional y de trayectoria de herramientas.
2. [ ] Criterio de seguridad (`Model Armor + DLP`) y frontera `L4`.
3. [ ] Criterio FinOps y limpieza aislada por `<PARTICIPANT_ID>`.
