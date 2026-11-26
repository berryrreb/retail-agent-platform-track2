# Retail Material Design 3 (M3) v2.0 — Especificación de Diseño (`DESIGN.md`)

Este documento define el sistema visual obligatorio para el **Portal de Gobierno, Arquitectura PSA y Bandeja Human-in-the-Loop (`L4`)** en el Track 2. Mantiene la identidad institucional cálida basada en **Material Design 3 (Material You)** con soporte nativo para **Modo Claro (Light)** y **Modo Oscuro (Dark)**.

---

## 1. Reglas de Identidad Visual (Anti-Generic AI UI)

1. **Identidad Institucional**:
   - **PROHIBIDO**: Gradientes violeta/morado/cian genéricos, fondos `#0f172a` o sombras neón.
   - **OBLIGATORIO**: Franja superior de 4px con Rojo Carmesí (`#C8102E` / `#D51B24`) y Amarillo Oro (`#F6A800`), superficies tonales cálidas M3 y tipografía ejecutiva con `font-variant-numeric: tabular-nums` para montos en MXN, latencias y probabilidades calibradas.
2. **Tokens Cromáticos M3**:
   - **Light (`[data-theme="light"]`)**:
     - `--md-sys-color-primary`: `#C8102E` | `--md-sys-color-on-primary`: `#FFFFFF`
     - `--md-sys-color-primary-container`: `#FFDAD8` | `--md-sys-color-on-primary-container`: `#410006`
     - `--md-sys-color-secondary`: `#855300` | `--md-sys-color-secondary-container`: `#FFDEA8`
     - `--md-sys-color-brand-yellow`: `#F6A800`
     - `--md-sys-color-background`: `#FAF8F6` | `--md-sys-color-surface`: `#FFFFFF`
     - `--md-sys-color-surface-container-low`: `#F5F2EF` | `--md-sys-color-surface-container`: `#EFEBE7`
   - **Dark (`[data-theme="dark"]`)**:
     - `--md-sys-color-primary`: `#FFB3AF` | `--md-sys-color-on-primary`: `#68000F`
     - `--md-sys-color-primary-container`: `#930019` | `--md-sys-color-on-primary-container`: `#FFDAD8`
     - `--md-sys-color-secondary`: `#FABC2A` | `--md-sys-color-secondary-container`: `#643E00`
     - `--md-sys-color-background`: `#161212` | `--md-sys-color-surface`: `#1F1A1A`
     - `--md-sys-color-surface-container-low`: `#262020` | `--md-sys-color-surface-container`: `#2E2727`

---

## 2. Nuevos Componentes Visuales del Track 2 (Seguridad, A2A, Agent Registry y Cola L4)

Además de las pestañas de **Dictamen PSA**, **Diagramas C4 (Mermaid)**, **Cotizador Determinista (`/quote`)** y **Sesiones & Memory Bank**, la versión 2.0 incorpora **3 componentes visuales clave de plataforma**:

### 2.1 Telemetría en Vivo del Escudo `Model Armor + Cloud DLP` (Por Mensaje)
Debajo del encabezado de cada respuesta del agente en el chat, renderiza una barra compacta expandible (`.armor-telemetry-bar`):
- **Estado `SAFE` (Verde `#146C2E` / `#81C995`)**: `"Escudo Model Armor (us-west1): Prompt Limpio"`.
- **Estado `SANITIZED_DLP` (Azul Petróleo `#00639B` / `#7FCFFF`)**: Muestra cuántos hallazgos fueron des-identificados antes de tocar a Gemini y sus chips de `InfoType`, por ejemplo: `DLP Enmascaró: CREDIT_CARD_NUMBER (1), MEXICO_CURP_NUMBER (1), EMAIL_ADDRESS (2)`.
- **Estado `BLOCKED_THREAT` (Rojo Alerta `#B3261E` / `#F2B8B5`)**: Tarjeta de bloqueo gobernado cuando Model Armor intercepta *Prompt Injection*, *Jailbreak* o *Malicious URI*, indicando `0 tokens de modelo consumidos` y el `correlation_id` de auditoría.

### 2.2 Trazas Multi-Agente (`A2A v1.0`) y Descubrimiento en `Agent Registry`
Diferencia visualmente los chips de ejecución en el panel conversacional:
- **Chip `MCP Tool` (Ámbar)**: Herramienta invocada en `mcp-retail-core-<id>`, mostrando `risk_level`, `idempotency_key` y el recurso origen en `Agent Registry`.
- **Chip `Delegación A2A v1.0` (Rojo Institucional Outlined)**: Muestra cuando el Orquestador en `Agent Runtime` delegó el sub-análisis al **Agente de Dominio Expansión** vía su `AgentCard` (`/.well-known/agent.json`) cumpliendo las Reglas 5 y 7 del Blueprint.
- **Chip `Clasificación L0–L4 (gemini-4-hydrogen)`**: Muestra el nivel de riesgo clasificado (`L0`–`L4`), el modelo de alta velocidad utilizado y la justificación de umbral.

### 2.3 Pestaña 5: Bandeja `Propose & Approve` (`L4`) & Catálogo `Agent Registry`
1. **Tabla Interactiva de Propuestas `L4` Retenidas en BigQuery (`cola_aprobaciones_l4`)**:
   - Columnas: `Folio Propuesta`, `Proyecto / Dominio`, `Monto MXN`, `Idempotency Key`, `Estado` (`PENDING_HUMAN_APPROVAL_L4`, `APPROVED_BY_HUMAN`, `REJECTED_BY_HUMAN`), `Aprobador` y acciones.
   - Para filas en `PENDING_HUMAN_APPROVAL_L4`, muestra campo obligatorio de **Justificación del Aprobador** + botones M3 **Aprobar (`#146C2E`)** y **Rechazar (`#B3261E`)** que actualizan el estado auditable en BigQuery.
2. **Visor de Capacidades Descubiertas en `Google Cloud Agent Registry (us-west1)`**:
   - Lista en vivo los servidores MCP, herramientas (`toolspec.json`), agentes A2A y revisiones de skills (`SkillRevision`) registrados por el participante.
