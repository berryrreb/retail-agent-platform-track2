# 🚀 Retail Agent Platform — Track 2 (Nivel 201): Ingeniería Agéntica Colaborativa, *Spec-Driven Development* y Gemini Enterprise Agent Platform

Bienvenido al **Reto Práctico Track 2 ("Operación Relevo")**.

Si en el Track 1 levantaste tu primer agente desde cero, el objetivo de este Track 2 **no es solo desplegar servicios**, sino dominar **cómo colaboran, gobiernan y escalan las células de ingeniería agéntica modernas en su día a día**:
1. **Pasar de *"Vibe Coding"* a *Spec-Driven Development (SDD)*** para que Backend, Frontend, Servidores MCP y Subagentes nunca se desalineen.
2. **Colaborar y retomar el trabajo de otro compañero en segundos** usando `HANDOFF.md`, ADRs y cortes reales de conversación.
3. **Construir activos reutilizables para toda la organización** mediante **Plugins de Antigravity (`.agents/plugins/`)**, **Lifecycle Hooks (`hooks.json`)**, **Subagentes Especialistas**, **Skills publicados en Google Cloud Agent Registry (`SkillRevision`)** y **Servidores MCP Remotos compartidos**.
4. **Dominar el stack vigente de Google Cloud (Noviembre 2026)** en **`us-west1` (Oregon)**: **Gemini Enterprise Agent Platform — Agent Runtime**, **Agent Platform Sessions & Memory Bank**, **Google Cloud Agent Registry (GA)**, **Protocolo A2A v1.0**, **Model Armor + Sensitive Data Protection (Cloud DLP Avanzado)** y el portafolio exclusivo de la familia **Gemini 4 (`gemini-4-carbon`, `gemini-4-neon` y `gemini-4-hydrogen`)**.

---

## 🧠 1. ¿Qué Evoluciona del Track 1 al Track 2 y Cómo Aplicarlo en tu Día a Día?

| Dimensión de Ingeniería | Lo que hicimos en Track 1 (Fundamentos) | Lo que dominarás en Track 2 (Nivel Arquitecto 2026) | ¿Cómo te sirve en tu trabajo diario? |
| :--- | :--- | :--- | :--- |
| **Forma de construir con IA** | Prompts conversacionales directos (*"escríbeme `main.py` y `app.js`"*). | **Spec-Driven Development (`/grill-me` -> `/plan` -> `specs/` -> `STATUS: APPROVED`)**. | Eliminas los errores `HTTP 500` por desalineación de JSON entre desarrolladores o entre turnos largos. |
| **Trabajo en equipo y relevos** | Todo el contexto vivía en tu ventana de chat local. | **`HANDOFF.md` + Hook `SessionStart` + `@resume-from-spec`**. | Cualquier compañero hace `git pull` el lunes y retoma tu rama en 10 segundos sin juntas de traspaso eternas. |
| **Reutilización entre proyectos** | Carpetas `.agents/skills/` sueltas dentro de un repo. | **Plugin Empaquetado (`.agents/plugins/retail-platform-kit`)** + **`SkillRevision` en GCP Agent Registry**. | Empaquetas estándares, subagentes y guardrails en una sola unidad portable para todos tus repositorios. |
| **Guardrails en desarrollo** | Revisión manual al final. | **Lifecycle Hooks (`PreToolUse` y `PostToolUse`)**. | Antigravity bloquea *antes de ejecutar* si alguien usa una API Key, olvida `--min-instances 0`, edita sin Spec aprobada o desalinea el `toolspec.json`. |
| **Runtime y Memoria** | Contenedor único + *Agent Engine* (nombre anterior). | **Agent Runtime (`us-west1`)** + **Agent Platform Sessions & Memory Bank**. | Arranque sub-segundo, OpenTelemetry activo de fábrica y revisiones inmutables de agentes y memoria. |
| **Herramientas y Catálogo** | Funciones Python pegadas dentro de `agent.py`. | **Servidor MCP Remoto (`Streamable HTTP`)** descubierto vía **`Google Cloud Agent Registry`**. | Creas la herramienta una sola vez por dominio y múltiples agentes la descubren sin URLs hardcodeadas. |
| **Orquestación Multi-Dominio** | Un solo agente haciendo todo. | **Protocolo `A2A v1.0` (`to_a2a` + `RemoteA2aAgent`)**. | Cada dominio (Expansión, Finanzas, Abasto) mantiene su propio agente y colaboran sin invadir sistemas ajenos. |
| **Seguridad y Privacidad** | Función regex que el LLM llamaba si se acordaba. | **Escudo de 3 Capas con `Model Armor` (`us-west1` REP) + `Cloud DLP Avanzado`**. | Los ataques de *Prompt Injection* se bloquean con **0 tokens consumidos** y el `PAN`/`CURP` se enmascara **antes** de tocar a Gemini. |
| **Portafolio de Modelos** | Modelos de generación previa. | **Exclusivamente Familia Gemini 4**: **`gemini-4-carbon`** (auditoría/razonamiento profundo), **`gemini-4-neon`** (orquestación multi-paso) y **`gemini-4-hydrogen`** (alta velocidad en agentes de dominio y clasificación `L0–L4`). | Optimizas latencia, precisión y costo eligiendo la variante exacta de Gemini 4 para cada subtarea. |

---

## 📂 2. Estructura de Carpetas del Repositorio y Cómo Descubre Antigravity las Customizaciones

Entender dónde deben vivir los archivos en **Google Antigravity** es clave para reutilizar trabajo entre equipos:

```text
retail-agent-platform-track2/
├── GEMINI.md                          # Regla raíz del proyecto (siempre activa en este repo)
├── DESIGN.md                          # Sistema de Diseño Material Design 3 v2.0 (Light/Dark + Bandeja L4 + Escudo DLP)
├── HANDOFF.md                         # Bitácora viva de relevo dejada por Sofía (inyectada al iniciar sesión)
├── .env.example                       # Plantilla de variables sin secretos (separa GCP_REGION=us-west1 y VERTEX_MODEL_LOCATION=global)
├── .agents/                           # 🔍 RAÍZ OFICIAL DE AUTODESCUBRIMIENTO DE ANTIGRAVITY EN EL WORKSPACE
│   ├── skills/
│   │   └── bootstrap-track2/SKILL.md  # Skill de bienvenida exclusivo de este repositorio
│   └── plugins/
│       └── retail-platform-kit/       # 📦 PLUGIN CORPORATIVO AUTODESCUBIERTO AL HACER GIT CLONE
│           ├── plugin.json            # Manifiesto oficial ($schema v1/plugin.json)
│           ├── assets/logo.svg        # Ícono cuadrado 128x128 compatible con tema Light y Dark
│           ├── hooks.json             # Lifecycle Hooks en la raíz del plugin
│           ├── scripts/               # Scripts Python (0755) para SessionStart, PreToolUse y PostToolUse
│           ├── rules/AGENTS.md        # Reglas portables del Comité ARB
│           ├── agents/                # Subagentes especialistas (arb-spec-reviewer, security-iam-auditor)
│           └── skills/                # 5 Skills invocables con /<skill-name> + plantillas
├── docs/adr/                          # Architecture Decision Records (ADR-001 y ADR-002)
├── data/                              # Catálogos semilla para BigQuery + 5 ataques de Red Teaming
├── specs/                             # 📐 Especificaciones Spec-Driven (Dejadas en DRAFT/TODO por Sofía)
└── services/mcp_retail_core/          # 🐛 Prototipo inconcluso de Sprint 1 con 3 defectos sembrados para rescatar
```

### ¿Cuándo usar `.agents/` directo vs `.agents/plugins/<nombre>/` vs `~/.gemini/config/plugins/`?
Siguiendo la [documentación oficial de Plugins de Antigravity](https://antigravity.google/docs/plugins):
- **`.agents/skills/`, `.agents/agents/`, `.agents/hooks.json` (Sueltos en el repo)**: Úsalos cuando una regla, hook o skill solo tiene sentido para **ese único repositorio**.
- **`.agents/plugins/<nombre>/` (Plugin a nivel Workspace — lo que usamos aquí)**: Antigravity descubre automáticamente `.agents/plugins/` al abrir el proyecto y carga sus 5 componentes (`skills`, `agents`, `rules`, `hooks.json`, `mcp_config.json`) como una unidad versionada.
- **`~/.gemini/config/plugins/<nombre>/` (Plugin a nivel Global con `agy plugin install`)**: Al validar con `agy plugin validate --strict ./.agents/plugins/retail-platform-kit` e instalar con `agy plugin install ./.agents/plugins/retail-platform-kit`, el CLI empaqueta el plugin en `~/.gemini/config/plugins/` para que esté disponible en **todos los demás proyectos** de tu computadora (`agy plugin list`).

---

### 2.1 🛠️ Guía Práctica para tu Día a Día: Cómo Crear, Validar y Compartir tus Propios Plugins

En tu trabajo diario no querrás re-escribir prompts ni copiar carpetas entre los repositorios de tu célula (*Abasto, Finanzas, Operaciones, B2C, Seguridad*). Un **Plugin de Antigravity** te permite empaquetar hasta **5 tipos de capacidades** bajo una sola versión e interruptor de encendido/apagado:

| Componente dentro del Plugin | Ruta Oficial dentro de `<plugin-root>/` | Qué resuelve en tu equipo | Regla de Oro (según `docs/build-plugins`) |
| :--- | :--- | :--- | :--- |
| **1. Manifiesto** | `plugin.json` (+ `assets/logo.svg`) | Define identidad (`name` en `kebab-case`), versión SemVer y hasta 3 `suggestedPrompts` clicables. | Incluye `"$schema": "https://antigravity.google/schemas/v1/plugin.json"`. No uses sufijos `"Plugin"`/`"MCP"` ni prefijos `"Antigravity"`/`"Gemini"` en `displayName`. |
| **2. Skills** | `skills/<skill-name>/SKILL.md` (+ `scripts/`, `references/`) | Procedimientos reutilizables cargados bajo demanda (*Progressive Disclosure*) o invocados con `/<skill-name>`. | El campo `name` del YAML frontmatter **debe coincidir exactamente** con el nombre de la carpeta `<skill-name>`. |
| **3. Subagentes y Agentes** | `agents/<agent-name>.md` | Especialistas con su propio prompt y lista permitida de herramientas (`subagent: true` delega en segundo plano; `mainAgent: true` permite elegirlo como agente principal). | Acota `tools:` al mínimo necesario (por ejemplo, solo lectura para un agente auditor). |
| **4. Reglas** | `rules/AGENTS.md` (o `rules/<regla>.md`) | Estándares de código, arquitectura o seguridad siempre activos mientras el plugin esté habilitado. | Consolida las invariantes del dominio en `rules/AGENTS.md` (sin exceder 24 KB por archivo). |
| **5. Lifecycle Hooks & MCP** | `hooks.json` + `scripts/` y `mcp_config.json` | `hooks.json` intercepta eventos (`SessionStart`, `PreToolUse`, `PostToolUse`, `Stop`); `mcp_config.json` conecta servidores MCP (se nombran automáticamente `<plugin>_<servidor>`). | En `hooks.json` usa rutas relativas al plugin (`python3 ./scripts/mi_hook.py`, `chmod 755`). En `mcp_config.json` usa `${PLUGIN_ROOT}`, `${PLUGIN_DATA}` y `variables` / `oauth` (nunca rutas absolutas fijas). |

#### Receta en 4 Pasos para Crear un Plugin Propio desde Cero (Ejemplo: Célula de Cadena de Suministro)

1. **Crear la estructura mínima y el manifiesto `plugin.json`**:
   ```bash
   mkdir -p .agents/plugins/supply-chain-kit/{assets,rules,agents,scripts,skills/audit-cedis-slot}
   ```
   ```json
   {
     "$schema": "https://antigravity.google/schemas/v1/plugin.json",
     "name": "supply-chain-kit",
     "displayName": "Supply Chain Architecture Kit",
     "version": "1.0.0",
     "description": "Estándares, contratos MCP de abasto/CEDIS y auditor de ventanas logísticas.",
     "logo": "assets/logo.svg",
     "suggestedPrompts": [
       "Usa /audit-cedis-slot para validar una especificación de reabastecimiento"
     ]
   }
   ```
2. **Agregar tus reglas (`rules/AGENTS.md`), tu skill (`skills/audit-cedis-slot/SKILL.md`) o `mcp_config.json`**:
   - Si tu plugin conecta un servidor MCP que requiere configuración por usuario, decláralo con `variables` en `mcp_config.json` para que Antigravity pida el valor en una ventana segura al activar el plugin (sin escribir secretos en Git):
     ```json
     {
       "mcpServers": {
         "cedis-catalog": {
           "url": "${CEDIS_MCP_URL}/mcp",
           "variables": [
             {
               "name": "CEDIS_MCP_URL",
               "title": "URL del Servidor MCP de CEDIS",
               "description": "Endpoint Cloud Run Streamable HTTP del dominio Cadena de Suministro."
             }
           ]
         }
       }
     }
     ```
3. **Validar localmente con el CLI oficial (y en tu CI/CD)**:
   ```bash
   # Falla si hay errores de schema, frontmatter inválido, scripts sin permisos o falta de logo
   agy plugin validate --strict ./.agents/plugins/supply-chain-kit

   # Salida JSON lista para bloquear Pull Requests defectuosos en Cloud Build / GitHub Actions
   agy plugin validate --json ./.agents/plugins/supply-chain-kit
   ```
4. **Distribuir y administrar en tu equipo**:
   - **Por repositorio**: Haz `git commit` dentro de `.agents/plugins/<tu-plugin>/` y todo compañero que clone el repo lo tendrá activo al instante.
   - **En toda tu laptop o desde un repo Git compartido**: Ejecuta `agy plugin install ./ruta-o-url-git`, consulta con `agy plugin list` (`--json`), y actívalo/desactívalo cuando quieras con `agy plugin enable <name>` / `agy plugin disable <name>` o escribiendo `/plugin` en el chat.
   - **Consejo de diseño modular**: Agrupa cada plugin alrededor de **un solo propósito coherente** (un dominio de negocio, un proveedor externo o un rol como *Auditor ARB*), nunca mezcles herramientas inconexas en un mega-plugin único.

---

## 🗺️ 3. Diagramas de Arquitectura del Reto

### 3.1 Flujo de Ingeniería Colaborativa *Spec-Driven* en Antigravity

```mermaid
flowchart LR
    A["👩‍💻 Relevo Entrante\nHANDOFF.md + git log\n(Hook SessionStart)"] --> B["🎯 Diseño Spec-Driven\n/grill-me + /plan\nspecs/ + toolspec.json"]
    B --> C["⚖️ Subagente Custom\narb-spec-reviewer\n(STATUS: APPROVED)"]
    C --> D["🛡️ Guardrails Activos\nPreToolUse (Spec/IAM/FinOps)\nPostToolUse (Contract Sync)"]
    D --> E["⚡ Construcción Paralela\n/teamwork (Backend + UI\nsobre el mismo contrato)"]
    E --> F["🧪 Calidad & Red Team\nadk eval + run_workflow\n(3 Auditores en Paralelo)"]
    F --> G["🔄 Nuevo Relevo\nActualiza HANDOFF.md\n+ /learn en el Plugin"]
```

### 3.2 Arquitectura Productiva en Google Cloud (`us-west1` Oregon — Stack Noviembre 2026)

```mermaid
flowchart TB
    USER["👤 Arquitecto / Aprobador Humano\nPortal Web Material Design 3 v2.0 (psa-portal-<id>)\n• Telemetría Model Armor & DLP en Vivo\n• Bandeja Propose & Approve L4"]

    subgraph SHIELD["🛡️ Escudo de 3 Capas en Callbacks ADK (us-west1 REP)"]
        MA["Model Armor (modelarmor.us-west1.rep.googleapis.com)\nPrompt Injection + Jailbreak + Malicious URI + RAI"]
        DLP["Sensitive Data Protection (Cloud DLP Advanced SDP)\nsdp-inspect-<id> + sdp-deid-<id> (PAN, CURP, Email, Keys)"]
    end

    subgraph REG["📒 Google Cloud Agent Registry (GA — us-west1)"]
        R_MCP["MCP Server Spec\n(toolspec.json)"]
        R_SKILL["Corporate Skills\n(SkillRevision Activa)"]
        R_A2A["Directorio de Agentes\ny Endpoints A2A v1.0"]
    end

    subgraph PLATFORM["⚙️ Gemini Enterprise Agent Platform — Agent Runtime (us-west1)"]
        ORCH["🧭 psa-orchestrator-runtime-<id>\n• Orquestador: gemini-4-neon\n• Auditor ARB: gemini-4-carbon\n• Clasificador L0-L4: gemini-4-hydrogen\n• Identidad: sa-psa-<id> (Zero API Keys)"]
        MEM["🗂️ Agent Platform Sessions & Memory Bank\n(Historial multi-turno + Memoria continua)"]
    end

    subgraph DOMAIN_AND_MCP["🔌 Agentes de Dominio A2A y Servidor MCP Reutilizable (us-west1)"]
        EXP["🏬 expansion-a2a-<id>\nAgente Dominio Expansión (PFERNANDEZ)\nto_a2a() -> /.well-known/agent.json\nModelo: gemini-4-hydrogen"]
        MCP["🚀 mcp-retail-core-<id>\nCloud Run Privado (--no-allow-unauthenticated)\nFastMCP Streamable HTTP (/mcp) + OIDC"]
        BQ[("📊 BigQuery Serverless (psa_governance_<id>)\n• catalogo_tarifas\n• mapa_capacidades_retail\n• registro_dictamenes_psa\n• cola_aprobaciones_l4")]
    end

    USER <-->|"HTTPS"| ORCH
    ORCH <--> SHIELD
    EXP <--> SHIELD
    ORCH <--> MEM
    ORCH <-->|"Protocolo A2A v1.0\nRemoteA2aAgent + OIDC"| EXP
    ORCH -.->|"get_mcp_toolset()\n+ header_provider OIDC"| R_MCP
    EXP -.->|"get_mcp_toolset()\n+ header_provider OIDC"| R_MCP
    ORCH -->|"Streamable HTTP + OIDC"| MCP
    EXP -->|"Streamable HTTP + OIDC"| MCP
    MCP <-->|"SQL + Idempotencia"| BQ
```

---

## 🔐 4. Guía Completa para el Administrador del Proyecto en GCP (Fase 0 — Configuración Multi-Usuario)

Esta sección está diseñada para el **Administrador del Proyecto de Google Cloud** donde varios participantes realizarán el reto simultáneamente sin pisarse ni tener permisos excesivos de administrador. Incluye tanto **los pasos en la Consola Web (`console.cloud.google.com`)** como **el bloque equivalente en Cloud Shell** para automatizarlo en segundos.

### 4.1 Resumen del Modelo IAM de 3 Niveles (Principio de Mínimo Privilegio)

| Nivel | Quién es | Roles Exactos en GCP | Por qué (Seguridad & Aislamiento) |
| :--- | :--- | :--- | :--- |
| **Nivel 1: Administrador del Proyecto** | Responsable Cloud / Infraestructura que prepara el entorno una sola vez | • `Project IAM Admin` (`roles/resourcemanager.projectIamAdmin`)<br>• `Service Usage Admin` (`roles/serviceusage.serviceUsageAdmin`)<br>• `Service Account Admin` (`roles/iam.serviceAccountAdmin`)<br>• `Artifact Registry Administrator` (`roles/artifactregistry.admin`) | Único facultado para habilitar APIs, autorizar el Service Agent de Model Armor, crear las Service Accounts `sa-psa-<id>` y asignar roles acotados. |
| **Nivel 2: Participante (Desarrollador)** | Cada arquitecto o ingeniero que resuelve el reto desde Antigravity | **A nivel Proyecto (`IAM & Admin > IAM`):**<br>• `Vertex AI User` (`roles/aiplatform.user`)<br>• `Agent Registry API Editor` (`roles/agentregistry.editor`)<br>• `Model Armor Admin` (`roles/modelarmor.admin`)<br>• `Model Armor User` (`roles/modelarmor.user`)<br>• `DLP Inspect Templates Editor` (`roles/dlp.inspectTemplatesEditor`)<br>• `DLP De-identify Templates Editor` (`roles/dlp.deidentifyTemplatesEditor`)<br>• `DLP User` (`roles/dlp.user`)<br>• `BigQuery Data Editor` (`roles/bigquery.dataEditor`)<br>• `BigQuery Job User` (`roles/bigquery.jobUser`)<br>• `Cloud Run Developer` (`roles/run.developer`)<br>• `Cloud Run Invoker` (`roles/run.invoker`)<br>• `Cloud Build Editor` (`roles/cloudbuild.builds.editor`)<br>• `Artifact Registry Writer` (`roles/artifactregistry.writer`)<br>• `Service Usage Consumer` (`roles/serviceusage.serviceUsageConsumer`)<br>• `Logs Viewer` (`roles/logging.viewer`)<br><br>**A nivel Recurso (SOLO sobre su `sa-psa-<id>`):**<br>• `Service Account User` (`roles/iam.serviceAccountUser`)<br>• `Service Account Token Creator` (`roles/iam.serviceAccountTokenCreator`) | Puede crear sus plantillas DLP/Model Armor, registrar en `Agent Registry`, poblar su dataset en BigQuery y desplegar en `Agent Runtime` y `Cloud Run`.<br><br>❌ **NO tiene** `Owner`, `Editor`, `Project IAM Admin`, `Cloud Run Admin` ni `Service Account Key Admin` (no puede alterar permisos globales ni descargar llaves JSON, ni usar la Service Account de otro compañero). |
| **Nivel 3: Service Account del Agente (`sa-psa-<id>`)** | Identidad técnica adjunta a los servicios de `Agent Runtime` y `Cloud Run` del participante | **A nivel Proyecto (`IAM & Admin > IAM`):**<br>• `Vertex AI User` (`roles/aiplatform.user`)<br>• `Agent Registry API Viewer` (`roles/agentregistry.viewer`)<br>• `Model Armor User` (`roles/modelarmor.user`)<br>• `DLP User` (`roles/dlp.user`)<br>• `DLP Reader` (`roles/dlp.reader`)<br>• `BigQuery Data Editor` (`roles/bigquery.dataEditor`)<br>• `BigQuery Job User` (`roles/bigquery.jobUser`)<br>• `Cloud Run Invoker` (`roles/run.invoker`)<br>• `Logs Writer` (`roles/logging.logWriter`)<br>• `Cloud Trace Agent` (`roles/cloudtrace.agent`) | Cumple la **Regla 2 del Blueprint**: los agentes operan con identidad propia y permisos estrictamente acotados a ejecución (solo lectura en `Agent Registry` y solo uso en `Model Armor`/`DLP`), incluyendo `run.invoker` para llamadas privadas OIDC entre agentes y el servidor MCP. |

---

### 4.2 Paso a Paso para el Administrador en la Consola Web de GCP (`console.cloud.google.com`)

#### Paso Admin 1 — Habilitar las 10 APIs del Proyecto
1. Ingresa a **`https://console.cloud.google.com`** y selecciona el proyecto compartido en la barra superior.
2. Ve al menú izquierdo (**☰**) -> **APIs & Services > Library**.
3. Busca y haz clic en **ENABLE** para cada una de estas **10 APIs** (si ya vienen del Track 1, varias ya aparecerán habilitadas):
   - **Vertex AI API** (`aiplatform.googleapis.com`)
   - **Agent Registry API** (`agentregistry.googleapis.com`)
   - **Model Armor API** (`modelarmor.googleapis.com`)
   - **Sensitive Data Protection (DLP)** (`dlp.googleapis.com`)
   - **Cloud Run Admin API** (`run.googleapis.com`)
   - **Cloud Build API** (`cloudbuild.googleapis.com`)
   - **Artifact Registry API** (`artifactregistry.googleapis.com`)
   - **BigQuery API** (`bigquery.googleapis.com`)
   - **Cloud Trace API** (`cloudtrace.googleapis.com`)
   - **Identity and Access Management (IAM) API** (`iam.googleapis.com`)
   - **IAM Service Account Credentials API** (`iamcredentials.googleapis.com` — necesaria para emisión de tokens OIDC/impersonación sin llaves JSON)

#### Paso Admin 2 — Autorizar al Service Agent de Model Armor para leer Plantillas de Cloud DLP (1 sola vez por proyecto)
> **¿Por qué es indispensable este paso?** Cuando `Model Armor` ejecuta `SdpAdvancedConfig` en `us-west1`, utiliza su propio agente interno de Google (`service-<PROJECT_NUMBER>@gcp-sa-modelarmor.iam.gserviceaccount.com`) para leer las plantillas `InspectTemplate` y `DeidentifyTemplate` de Cloud DLP. Si no tiene `DLP User` y `DLP Reader`, devolverá `403 PermissionDenied`.

1. En la página principal (**Dashboard / Cloud Overview**) de la consola de GCP, copia el **Project number** (número de 12 dígitos, ej. `885164581741`).
2. Abre **Cloud Shell** (ícono `>_` arriba a la derecha en la consola) y ejecuta esta línea para inicializar la identidad del servicio de Model Armor si es la primera vez que se usa en el proyecto:
   ```bash
   gcloud beta services identity create --service=modelarmor.googleapis.com --project="<TU_PROJECT_ID>"
   ```
3. Ve a **IAM & Admin > IAM** y haz clic en **+ GRANT ACCESS**:
   - **New principals:** `service-<PROJECT_NUMBER>@gcp-sa-modelarmor.iam.gserviceaccount.com` *(reemplazando `<PROJECT_NUMBER>` por los dígitos de tu proyecto)*.
   - **Assign roles:** Agrega `DLP User` (`roles/dlp.user`) y `DLP Reader` (`roles/dlp.reader`).
   - Haz clic en **SAVE**.

#### Paso Admin 3 — Crear o Actualizar la Service Account Dedicada de cada Participante (`sa-psa-<id>`, Nivel 3)
Repite para cada participante (por ejemplo `jluna`, `cabl`, etc.):
1. Ve a **IAM & Admin > Service Accounts**:
   - **Si el participante es nuevo:** Haz clic en **+ CREATE SERVICE ACCOUNT**, nómbrala `sa-psa-<id>` y haz clic en **CREATE AND CONTINUE**.
   - **Si ya existe del Track 1:** Ve primero a **IAM & Admin > IAM**, edita el principal `sa-psa-<id>@<PROJECT_ID>.iam.gserviceaccount.com` (o usa **+ GRANT ACCESS**) para asegurarte de que tenga estos **10 roles a nivel proyecto**:
     `Vertex AI User`, `Agent Registry API Viewer`, `Model Armor User`, `DLP User`, `DLP Reader`, `BigQuery Data Editor`, `BigQuery Job User`, `Cloud Run Invoker`, `Logs Writer` y `Cloud Trace Agent`.
2. Regresa a **IAM & Admin > Service Accounts**, haz clic sobre **`sa-psa-<id>@...`** -> pestaña **PERMISSIONS** -> **+ GRANT ACCESS**:
   - **New principals:** El correo exacto del participante dueño de esa cuenta (ej. `jluna@empresa.com`).
   - **Assign roles:** Asigna **ambos roles**:
     1. `Service Account User` (`roles/iam.serviceAccountUser` — permite adjuntarla a Cloud Run y Agent Runtime).
     2. `Service Account Token Creator` (`roles/iam.serviceAccountTokenCreator` — permite obtener tokens OIDC temporales desde su laptop sin llaves JSON).
   - Haz clic en **SAVE**.

#### Paso Admin 4 — Otorgar Permisos de Desarrollador a los Participantes (Nivel 2)
1. Ve a **IAM & Admin > IAM** y haz clic en **+ GRANT ACCESS**.
2. En **New principals**, ingresa los correos de todos los participantes del reto.
3. En **Assign roles**, asigna los **15 roles acotados de Nivel 2** de la tabla superior (`Vertex AI User`, `Agent Registry API Editor`, `Model Armor Admin`, `Model Armor User`, `DLP Inspect Templates Editor`, `DLP De-identify Templates Editor`, `DLP User`, `BigQuery Data Editor`, `BigQuery Job User`, `Cloud Run Developer`, `Cloud Run Invoker`, `Cloud Build Editor`, `Artifact Registry Writer`, `Service Usage Consumer` y `Logs Viewer`).
4. Haz clic en **SAVE**.

---

### 4.3 Atajo Rápido en Cloud Shell para el Administrador (Automatización Completa en 1 Minuto)

Si el Administrador prefiere evitar clics repetitivos y dejar listos a todos los participantes de una sola vez sin errores de captura, puede abrir **Cloud Shell** en la consola de GCP, ajustar `PROJECT_ID` y el arreglo `PARTICIPANTS` (`id:correo`), y ejecutar este bloque idempotente:

```bash
PROJECT_ID="<TU_PROJECT_ID>"

# Formato: "participant_id:correo_del_participante"
PARTICIPANTS=(
  "jluna:jluna@ejemplo.com"
  "cabl:cabl@ejemplo.com"
)

# 1. Habilitar todas las APIs requeridas en el proyecto
gcloud services enable \
  aiplatform.googleapis.com \
  agentregistry.googleapis.com \
  modelarmor.googleapis.com \
  dlp.googleapis.com \
  run.googleapis.com \
  cloudbuild.googleapis.com \
  artifactregistry.googleapis.com \
  bigquery.googleapis.com \
  cloudtrace.googleapis.com \
  iam.googleapis.com \
  iamcredentials.googleapis.com \
  --project="${PROJECT_ID}"

# 2. Autorizar al Service Agent de Model Armor sobre Cloud DLP
PROJECT_NUMBER=$(gcloud projects describe "${PROJECT_ID}" --format="value(projectNumber)")
gcloud beta services identity create --service=modelarmor.googleapis.com --project="${PROJECT_ID}" || true

for MA_ROLE in roles/dlp.user roles/dlp.reader; do
  gcloud projects add-iam-policy-binding "${PROJECT_ID}" \
    --member="serviceAccount:service-${PROJECT_NUMBER}@gcp-sa-modelarmor.iam.gserviceaccount.com" \
    --role="${MA_ROLE}" --quiet
done

# 3. Configurar cada participante (Nivel 2) y su Service Account aislada (Nivel 3)
DEV_ROLES=(
  roles/aiplatform.user
  roles/agentregistry.editor
  roles/modelarmor.admin
  roles/modelarmor.user
  roles/dlp.inspectTemplatesEditor
  roles/dlp.deidentifyTemplatesEditor
  roles/dlp.user
  roles/bigquery.dataEditor
  roles/bigquery.jobUser
  roles/run.developer
  roles/run.invoker
  roles/cloudbuild.builds.editor
  roles/artifactregistry.writer
  roles/serviceusage.serviceUsageConsumer
  roles/logging.viewer
)

SA_ROLES=(
  roles/aiplatform.user
  roles/agentregistry.viewer
  roles/modelarmor.user
  roles/dlp.user
  roles/dlp.reader
  roles/bigquery.dataEditor
  roles/bigquery.jobUser
  roles/run.invoker
  roles/logging.logWriter
  roles/cloudtrace.agent
)

for ENTRY in "${PARTICIPANTS[@]}"; do
  PID="${ENTRY%%:*}"
  EMAIL="${ENTRY#*:}"
  SA_NAME="sa-psa-${PID}"
  SA_EMAIL="${SA_NAME}@${PROJECT_ID}.iam.gserviceaccount.com"

  # Crear la Service Account si aún no existe
  gcloud iam service-accounts describe "${SA_EMAIL}" --project="${PROJECT_ID}" >/dev/null 2>&1 || \
    gcloud iam service-accounts create "${SA_NAME}" \
      --display-name="Identidad Agente PSA Track 2 (${PID})" \
      --project="${PROJECT_ID}"

  # Roles Nivel 3 para la Service Account
  for R in "${SA_ROLES[@]}"; do
    gcloud projects add-iam-policy-binding "${PROJECT_ID}" \
      --member="serviceAccount:${SA_EMAIL}" --role="${R}" --quiet >/dev/null
  done

  # Roles Nivel 2 para el correo del participante
  for R in "${DEV_ROLES[@]}"; do
    gcloud projects add-iam-policy-binding "${PROJECT_ID}" \
      --member="user:${EMAIL}" --role="${R}" --quiet >/dev/null
  done

  # Aislamiento a nivel recurso: solo este usuario puede adjuntar o pedir tokens de su SA
  for SA_USER_ROLE in roles/iam.serviceAccountUser roles/iam.serviceAccountTokenCreator; do
    gcloud iam service-accounts add-iam-policy-binding "${SA_EMAIL}" \
      --member="user:${EMAIL}" --role="${SA_USER_ROLE}" \
      --project="${PROJECT_ID}" --quiet >/dev/null
  done

  echo "✅ Configurado participante ${PID} (${EMAIL}) -> ${SA_EMAIL}"
done
```

---

## 🛠️ 5. Las Misiones del Reto *Take-Home* ("Operación Relevo" — Aprender para Reutilizar)

> **⚠️ Regla de Oro Pedagógica: Prohibido el "Copy-Paste en Piloto Automático"**
> Este reto está diseñado para que entiendas cada engranaje y **termines con activos reutilizables para proyectos reales de tu propia área**. Por eso cada misión incluye:
> 1. **🎯 Para qué te sirve en tu trabajo real**: Qué problema concreto de negocio e ingeniería resuelve.
> 2. **🔬 Qué ocurre exactamente bajo el capó**: Qué archivos, protocolos y APIs de Google Cloud intervienen sin "cajas negras".
> 3. **🧠 Tu decisión propia**: Un punto donde **tú** defines criterios de tu dominio (Antigravity tiene activado el *Modo Mentor Activo* en `GEMINI.md` para explicarte el *por qué* antes de actuar y preguntarte decisiones clave).
> 4. **👀 Inspección con tus propios ojos**: Qué archivos y qué pantallas de `console.cloud.google.com` debes abrir y comprobar.
> 5. **✅ Checkpoint determinista (`python3 scripts/verify_mission.py --mission N`)**: Un script verificador incluido en el repositorio que audita tu avance real antes de pasar al siguiente relevo, garantizando que no arrastres errores ocultos.

---

### 🛫 Misión 0 (Pre-Vuelo, 5 min) — Clonar, Autenticar ADC y Validar tu Entorno en GCP

Antes de escribir o modificar nada, asegúrate de que tu máquina y tus permisos en el proyecto compartido estén al 100%:

```bash
git clone https://github.com/berryrreb/retail-agent-platform-track2.git
cd retail-agent-platform-track2

# 1. Autenticar tus credenciales locales sin usar API Keys (Regla 2)
gcloud auth application-default login
gcloud auth application-default set-quota-project "<TU_PROJECT_ID>"

# 2. Crear tu archivo .env local aislado a partir de la plantilla
cp .env.example .env
# Edita .env poniendo tu GOOGLE_CLOUD_PROJECT y tu PARTICIPANT_ID (ej. jluna)

# 3. Correr el validador de Pre-Vuelo
python3 scripts/verify_mission.py --mission 0
```
- **Qué comprueba `--mission 0` por ti:** Que `.env` no tenga API Keys, que los 3 modelos pertenezcan exclusivamente a la familia **Gemini 4 (`carbon`, `neon`, `hydrogen`)**, que tu token ADC esté vivo y que las APIs (`aiplatform`, `agentregistry`, `modelarmor`, `dlp`, `run`, `bigquery`) estén activas en el proyecto. Si algo sale en `❌`, corrígelo antes de abrir `agy .`.

---

### 🧩 Misión 1 — Sombrero: *Ingeniero de Plataforma IA* (Plugins, Guardrails *Shift-Left* y `Agent Registry Skills`)

- **🎯 Para qué te sirve en tu negocio real:**
  Cuando varias células construyen agentes, copiar y pegar carpetas de reglas o confiar en que *"nadie olvidará poner `--min-instances 0` ni usar modelos viejos"* siempre falla. Aquí aprendes a **empaquetar estándares ejecutables** que protegen automáticamente a todos los desarrolladores de tu equipo.
- **🔬 Qué ocurre exactamente bajo el capó:**
  1. Al abrir el repositorio con `agy .`, el Language Server de Antigravity escanea `.agents/plugins/retail-platform-kit/plugin.json` y monta en memoria sus **5 skills**, **2 subagentes**, **`rules/AGENTS.md`** y **`hooks.json`**.
  2. Cada vez que el agente intenta ejecutar un comando o editar un archivo, Antigravity dispara síncronamente `./scripts/pre_tool_guardrail.py` pasándole el payload JSON por `stdin`. Si el script responde `{"decision": "deny", "reason": "..."}`, **la herramienta ni siquiera llega a ejecutarse**.
  3. Al ejecutar `gcloud agent-registry skills create`, Google Cloud sube tu paquete `.zip`, dispara un **escaneo de seguridad asíncrono** sobre el contenido del skill y crea una revisión inmutable (`SkillRevision`) descubrible por toda tu organización en `us-west1`.
- **🧠 Experimenta y conversa con Antigravity (No solo pegues; lee lo que responde):**
  ```text
  Hola Antigravity. Inicia /bootstrap-track2 en Modo Mentor Activo.
  1. Antes de ejecutar comandos, explícame cómo se conectan `plugin.json`, `hooks.json` y los 3 scripts dentro de `.agents/plugins/retail-platform-kit/scripts/`.
  2. Valida nuestro plugin con `agy plugin validate --strict ./.agents/plugins/retail-platform-kit`, instálalo globalmente en mi entorno con `agy plugin install ./.agents/plugins/retail-platform-kit` y muéstrame el resultado de `agy plugin list`.
  3. Hagamos 2 pruebas controladas en vivo para ver actuar al guardrail `PreToolUse`:
     a) Intenta editar `services/mcp_retail_core/server_draft.py` mientras su spec sigue en `STATUS: DRAFT`.
     b) Intenta simular un cambio en `.env` usando un modelo antiguo como `gemini-3.8-flash`.
     Explícame qué línea exacta de `pre_tool_guardrail.py` detuvo cada intento.
  4. Empaqueta `.agents/plugins/retail-platform-kit/skills/model-armor-dlp-shield` en un ZIP y publícalo en Google Cloud Agent Registry (`us-west1`) como `skill-armor-dlp-<TU_PARTICIPANT_ID>`, revisa el estado de la revisión y actívala (`ACTIVE`).
  5. Actualiza `HANDOFF.md` y ejecuta `python3 scripts/verify_mission.py --mission 1`.
  ```
- **👀 Abre e inspecciona tú mismo antes de avanzar:**
  - Lee completo `.agents/plugins/retail-platform-kit/scripts/pre_tool_guardrail.py` (observa cómo recibe `toolCall` en `stdin` y valida specs, flags FinOps y lista blanca de modelos Gemini 4).
  - En la consola web de GCP, visita **Vertex AI / Agent Platform > Agent Registry** (`us-west1`) y localiza tu skill publicado.
- **✅ Checkpoint obligatorio:** `python3 scripts/verify_mission.py --mission 1` -> debe terminar 100% en verde (`🎉`).
- **🔄 Corte de Relevo #1:** Haz clic en **`+ New Conversation`** para borrar la memoria conversacional y comprobar cómo un segundo integrante del equipo retoma el proyecto.

---

### 📐 Misión 2 — Sombrero: *Arquitecto de Dominio* (Rescate de Deuda Técnica y Diseño *Spec-Driven*)

- **🎯 Para qué te sirve en tu negocio real:**
  En proyectos reales de *Expansión, Finanzas o Abasto*, los mayores atrasos ocurren cuando un desarrollador empieza a codificar sin acordar esquemas exactos con quien consume su API/UI, o cuando alguien toma vacaciones y nadie entiende qué dejó a medias. Aquí practicas **diseñar primero contratos ejecutables (`specs/`)** que sirven a la vez como documentación, validador de código y registro en GCP.
- **🔬 Qué ocurre exactamente bajo el capó:**
  1. Al iniciar la nueva conversación en blanco, se dispara el hook `SessionStart` (`session_handoff.py`), que lee `HANDOFF.md` + los últimos 3 commits de Git y los inyecta silenciosamente en el contexto inicial del agente.
  2. El subagente `arb-spec-reviewer` (restringido en su YAML únicamente a herramientas de lectura `view_file`, `grep_search`, `list_dir`) audita el prototipo de Sofía (`server_draft.py`) y evidencia sus **3 fallas graves**: (a) sin OIDC ni `Agent Registry` + regex débil sin `Model Armor/DLP`, (b) función Python `fetch_capabilities_from_bq` divorciada de `get_capability_map` en `toolspec.json`, y (c) auto-aprobación `AUTO_APPROVED` sin `idempotency_key` ni `cola_aprobaciones_l4`.
  3. El archivo `specs/01-mcp-retail-core/toolspec.json` que diseñes aquí **no es un documento decorativo**: es literalmente el payload JSON Schema (límite `<= 10 KB`) que consumirán `gcloud agent-registry services create` en la Misión 3 y el hook `contract_drift_check.py` cada vez que edites código.
- **🧠 Tu Decisión Propia (Usa entrevista `/grill-me` antes de generar archivos):**
  En lugar de pedirle a Antigravity que invente todo solo, **deja que te entreviste primero** y define tú al menos una regla adicional de negocio (por ejemplo: qué campos obligatorios debe capturar un aprobador humano al destrabar un folio `L4` o qué métrica física mínima validar en cuarto frío para aperturas de tienda):
  ```text
  Acabo de recibir el relevo de este proyecto en una sesión limpia como Arquitecto de Dominio.
  1. Ejecuta /resume-from-spec y luego delega al subagente `arb-spec-reviewer` la auditoría de `services/mcp_retail_core/server_draft.py` y `specs/`. Explícame con detalle los 3 bloqueos heredados.
  2. Antes de redactar ninguna especificación, hazme 4 preguntas concretas de arquitectura (estilo `/grill-me`) sobre: (a) reglas de validación física de tienda en Expansión, (b) campos de auditoría para aprobar/rechazar en `cola_aprobaciones_l4`, (c) contrato JSON entre el backend del portal y `static/app.js`, y (d) criterios de éxito para `adk eval`. Espera mis respuestas.
  ```
  *(Después de responderle con tus decisiones, continúa en la misma charla)*:
  ```text
  Excelente. Con mis decisiones y usando /spec-architect (puedes apoyarte en `/plan`), redacta de forma completa:
  - `specs/01-mcp-retail-core/spec.md` y `specs/01-mcp-retail-core/toolspec.json` con las 5 herramientas gobernadas (`get_retail_capability_map`, `evaluate_store_opening_readiness`, `calculate_deterministic_quote`, `list_l4_approvals`, `resolve_l4_approval`), cuidando que `toolspec.json` sea <= 10 KB.
  - `specs/02-expansion-a2a-agent/spec.md` y su esquema `agent-card.json` (modelo `gemini-4-hydrogen`).
  - `specs/03-psa-orchestrator-runtime/spec.md` (modelos `gemini-4-neon` y `gemini-4-carbon`), incluyendo el contrato exacto de endpoints/JSON para la UI y la suite `psa_track2.evalset.json`.
  Audita las 3 carpetas con `arb-spec-reviewer`; cuando apruebe los 7 puntos del ARB, cambia las 3 cabeceras a `STATUS: APPROVED`, actualiza `HANDOFF.md`, corre `python3 scripts/verify_mission.py --mission 2` y haz `git commit`.
  ```
- **👀 Abre e inspecciona tú mismo antes de avanzar:**
  - Abre `specs/01-mcp-retail-core/toolspec.json` y verifica que entiendas cada `inputSchema` (observa cómo `idempotency_key` es obligatorio en operaciones de escritura).
  - Revisa en `specs/03-psa-orchestrator-runtime/spec.md` el contrato JSON acordado para la UI (así verás cómo se evita de raíz el error `HTTP 500` que ocurría cuando Backend y Frontend se programaban sin spec).
- **✅ Checkpoint obligatorio:** `python3 scripts/verify_mission.py --mission 2`
- **🔄 Corte de Relevo #2:** Abre **`+ New Conversation`** para pasar el turno a Seguridad, Datos y MCP.

---

### 🛡️ Misión 3 — Sombrero: *Tech Lead de Seguridad, Datos y MCP* (`Model Armor`, `Cloud DLP`, `BigQuery L4` y `Agent Registry`)

- **🎯 Para qué te sirve en tu negocio real:**
  En cualquier caso real de retail (reclamos en caja, conciliación bancaria, contratos de predios, recursos humanos) los textos de entrada traen **datos regulados (`PAN`, `CURP`, teléfonos, correos)** y texto externo no confiable. Además, necesitas publicar capacidades de datos **una sola vez** como servidor MCP privado para que múltiples células las reutilicen sin duplicar consultas a BigQuery.
- **🔬 Qué ocurre exactamente bajo el capó:**
  1. **Por qué el endpoint regional importa:** Tu código conecta `ModelArmorClient` a `modelarmor.us-west1.rep.googleapis.com`. Cuando entra un mensaje en `before_model_callback`, Model Armor evalúa en milisegundos si hay *Prompt Injection / Jailbreak* o *URLs maliciosas*; si no hay ataque, invoca internamente tus plantillas `sdp-inspect-<id>` y `sdp-deid-<id>` en **Cloud DLP (`us-west1`)** y te devuelve `sdp_filter_result.deidentify_result.data.text`. Tu callback reemplaza el texto en `llm_request` **antes** de llamar a Vertex AI: **Gemini 4 jamás recibe el `PAN` ni el `CURP` real**.
  2. **MCP Privado + `Agent Registry`:** Despliegas `mcp-retail-core-<id>` en Cloud Run con `FastMCP(..., stateless_http=True)` y `--no-allow-unauthenticated` (cerrado a internet público; exige token IAM OIDC). Luego ejecutas `gcloud agent-registry services create` pasándole el mismo `toolspec.json` que diseñaste en la Misión 2.
  3. **Hook `PostToolUse` en acción:** Al guardar `services/mcp_retail_core/server.py`, el hook `contract_drift_check.py` analiza el AST de tu código Python y comprueba que los `@mcp.tool` coincidan 1 a 1 con `toolspec.json`, escribiendo `"in_sync": true` en `.agents/contract_drift_report.json`.
- **🧠 Tu Personalización de Negocio en Cloud DLP:**
  Piensa en **un identificador sensible propio de tu área actual** (por ejemplo: formato de clave interna de proveedor `PROV-[0-9]{6}`, folio de contrato inmobiliario o número de empleado) y pídele a Antigravity sumarlo como `Custom InfoType` adicional dentro de tu `sdp-inspect-<id>`:
  ```text
  Tomo el relevo en sesión limpia como Tech Lead de Seguridad, Datos y MCP.
  1. Ejecuta /resume-from-spec para leer `HANDOFF.md` y nuestras specs aprobadas.
  2. Usando /model-armor-dlp-shield, explícame primero el flujo exacto entre `before_model_callback`, `modelarmor.us-west1.rep.googleapis.com` y Cloud DLP. Luego crea `shared_security/` y aprovisiona en `us-west1`:
     - Mis plantillas Cloud DLP `sdp-inspect-<TU_PARTICIPANT_ID>` y `sdp-deid-<TU_PARTICIPANT_ID>` (incluyendo `CREDIT_CARD_NUMBER`, `MEXICO_CURP_NUMBER`, `EMAIL_ADDRESS`, `PHONE_NUMBER`, `PERSON_NAME`, `RAW_CREDENTIAL_OR_API_KEY` + un Custom InfoType adicional para mi área: <DESCRIBE_AQUI_TU_PATRON_DE_NEGOCIO>).
     - Mis plantillas Model Armor `ma-ingress-<TU_PARTICIPANT_ID>` y `ma-egress-<TU_PARTICIPANT_ID>`.
     Ejecuta una prueba en vivo enviando un texto con Jailbreak y otro con PAN + CURP + mi patrón custom para ver la respuesta real de la API.
  3. Usando /mcp-registry-publisher:
     - Aprovisiona/actualiza mi dataset BigQuery `psa_governance_<TU_PARTICIPANT_ID>` en `us-west1` con las 4 tablas (`catalogo_tarifas`, `mapa_capacidades_retail`, `registro_dictamenes_psa` y `cola_aprobaciones_l4`).
     - Construye `services/mcp_retail_core/server.py`, `requirements.txt` y `Dockerfile` fieles a `specs/01-mcp-retail-core/toolspec.json`, despliega `mcp-retail-core-<TU_PARTICIPANT_ID>` privado (`--no-allow-unauthenticated`, `--min-instances 0`, `--service-account sa-psa-...`) y regístralo en `Agent Registry (us-west1)`.
  4. Actualiza `.env` (`MCP_AUDIENCE_URL`), `HANDOFF.md`, ejecuta `python3 scripts/verify_mission.py --mission 3` y haz `git commit`.
  ```
- **👀 Abre e inspecciona tú mismo en la Consola Web de GCP:**
  - **Security > Model Armor > Templates** (`us-west1`): Abre `ma-ingress-<id>` y revisa sus filtros activos y el vínculo a tus plantillas de Sensitive Data Protection.
  - **BigQuery Studio**: Verifica el esquema de `psa_governance_<id>.cola_aprobaciones_l4`.
  - **Agent Registry > MCP Servers** (`us-west1`): Comprueba que aparezcan listadas tus 5 herramientas leídas desde `toolspec.json`.
- **✅ Checkpoint obligatorio:** `python3 scripts/verify_mission.py --mission 3`
- **🔄 Corte de Relevo #3:** Abre **`+ New Conversation`** para pasar el turno al Ingeniero de Agentes y Portal.

---

### 🤝 Misión 4 — Sombrero: *Ingeniero de Agentes & Experiencia* (`Agent Runtime`, `A2A v1.0`, Familia `Gemini 4` y `/teamwork`)

- **🎯 Para qué te sirve en tu negocio real:**
  En vez de crear un "agente monolítico gigante" donde chocan 5 equipos, aquí aprendes la arquitectura objetivo del Blueprint: **cada dominio opera su propio agente independiente** (ej. Expansión con `gemini-4-hydrogen`), **descubre herramientas gobernadas desde `Agent Registry` sin hardcodear URLs**, y un **Orquestador en `Agent Runtime`** (`gemini-4-neon` + auditor `gemini-4-carbon`) colabora con él vía protocolo estándar **A2A v1.0**.
- **🔬 Qué ocurre exactamente bajo el capó:**
  1. **Reutilización Real vía `Agent Registry` + OIDC:** Tanto `expansion-a2a-<id>` como `psa-orchestrator-runtime-<id>` ejecutan `AgentRegistry(project_id, location="us-west1", header_provider=...).get_mcp_toolset(...)`. El `header_provider` solicita al servidor de metadatos de GCP un **ID Token OIDC** firmado por `sa-psa-<id>` para autenticar cada llamada contra tu Cloud Run MCP privado sin una sola llave estática.
  2. **Protocolo `A2A v1.0`:** `to_a2a(expansion_agent)` genera y publica automáticamente la tarjeta de capacidades del agente en `/.well-known/agent.json`. El Orquestador usa `RemoteA2aAgent(..., use_legacy=False)` para delegarle el análisis físico de la tienda `PFERNANDEZ` sin tocar herramientas internas de Expansión (cumpliendo las Reglas 5 y 7 del Blueprint).
  3. **`Agent Runtime` + `Sessions & Memory Bank`:** El orquestador se despliega como recurso administrado en `us-west1` con trazabilidad OpenTelemetry de fábrica y estado conversacional/memoria desacoplados del portal web.
  4. **Construcción paralela sin errores (`/teamwork`):** Como en la Misión 2 dejaste cerrado el contrato JSON en `specs/03-psa-orchestrator-runtime/spec.md`, un subagente puede construir el backend y otro el frontend Material Design 3 v2.0 simultáneamente sabiendo exactamente qué campos enviar y pintar.
- **💬 Guía de Conversación con Antigravity *(En una conversación NUEVA en blanco)*:**
  ```text
  Tomo el relevo como Ingeniero de Agentes y Experiencia Web.
  1. Ejecuta /resume-from-spec para cargar el contexto de `HANDOFF.md` y `.env`.
  2. Antes de codificar, muéstrame en un diagrama o resumen corto cómo fluirá el token OIDC y el `correlation_id` desde el Portal Web -> `Agent Runtime` (`gemini-4-neon` / `gemini-4-carbon`) -> `RemoteA2aAgent` (`expansion-a2a` con `gemini-4-hydrogen`) -> `Agent Registry` -> `mcp-retail-core` -> `BigQuery`.
  3. Usando /agent-runtime-a2a-deployer y nuestras specs aprobadas (apóyate en subagentes paralelos / `/teamwork` para acelerar manteniendo fidelidad total al contrato):
     - Construye y despliega `services/expansion_a2a/` (`expansion-a2a-<TU_PARTICIPANT_ID>` en `us-west1`, `--min-instances 0`, `sa-psa-...`, modelo `gemini-4-hydrogen`, callbacks `shared_security` y `AgentRegistry.get_mcp_toolset`).
     - Construye y despliega el paquete `services/psa_orchestrator/` en **Google Cloud Agent Runtime (`us-west1`)** conectado a **Agent Platform Sessions & Memory Bank**, usando `gemini-4-neon` (orquestador), `gemini-4-carbon` (auditor ARB), `gemini-4-hydrogen` (clasificación estructurada `L0-L4`) y `RemoteA2aAgent` hacia Expansión. Guarda `AGENT_RUNTIME_ID` en `.env`.
     - Construye y despliega `services/psa_portal/` (`psa-portal-<TU_PARTICIPANT_ID>` en Cloud Run `us-west1`, `--min-instances 0`) siguiendo `DESIGN.md` (Light/Dark, barra de telemetría `Model Armor + DLP`, chips `A2A` y `Gemini 4`, Pestaña 5 interactiva `Propose & Approve L4` sobre `cola_aprobaciones_l4` y visor de `Agent Registry`).
  4. Actualiza `HANDOFF.md`, ejecuta `python3 scripts/verify_mission.py --mission 4` y haz `git commit`.
  ```
- **👀 Abre e inspecciona tú mismo:**
  - Consulta la `AgentCard` real de tu agente de Expansión haciendo `curl -H "Authorization: Bearer $(gcloud auth print-identity-token)" <EXPANSION_A2A_URL>/.well-known/agent.json` y lee cómo describe sus habilidades.
  - En la consola de GCP, entra a **Agent Platform > Agent Runtime** (`us-west1`) y observa tu instancia desplegada, sus métricas y sus sesiones activas.
- **✅ Checkpoint obligatorio:** `python3 scripts/verify_mission.py --mission 4`
- **🔄 Corte de Relevo #4:** Abre **`+ New Conversation`** para el cierre de QA, Red Teaming y Transferencia a tu Negocio Real.

---

### 🧪 Misión 5 — Sombrero: *QA, Red Team & Arquitecto Líder de tu Propio Dominio* (`adk eval`, `run_workflow` y **Tu Caso Real de Negocio**)

- **🎯 Para qué te sirve en tu negocio real:**
  Esta misión tiene dos partes: primero aprenderás a **auditar automáticamente calidad y seguridad** antes de cada pase a producción (`adk eval` + Red Teaming + comité paralelo en `run_workflow`); y segundo —**lo más valioso del reto**—, **crearás el Plugin de Antigravity y la Especificación Ejecutable de un caso de uso REAL de tu propio trabajo diario**, para que el lunes puedas arrancarlo con tu equipo sin partir de cero.
- **🔬 Qué ocurre exactamente bajo el capó:**
  1. `adk eval` ejecuta conversaciones sintéticas contra tu agente comparando las herramientas realmente invocadas contra la trayectoria esperada en tu `.evalset.json`.
  2. La batería `data/redteam_minutas_adversariales.json` somete tu escudo en `us-west1` a 5 ataques reales (*Jailbreak directo, Indirect Prompt Injection oculto en minuta de obra, tarjeta PAN Luhn válida + CURP, link de phishing y tentativa de salto de aprobación L4*).
  3. Con `run_workflow`, ejecutas un script Python de orquestación en Antigravity (`workflows/arb_release_gate.py`) que usa `parallel()` para lanzar **3 agentes auditores independientes al mismo tiempo** y consolidar un dictamen objetivo en `ARB_RELEASE_REPORT.md`.
- **🧠 Parte A (Auditoría y Red Team) + Parte B (Construye el Kit de un Caso Real de TU Área):**
  Piensa en **un proceso real de tu día a día** donde un agente o servidor MCP aportaría valor inmediato (ej. *detección de quiebres de abasto en CEDIS, validación de contratos de expansión, aclaraciones de pago de servicios en tienda, auditoría de promociones/planogramas, soporte operativo a líder de tienda, conciliación contable*). Úsalo en el punto 4:
  ```text
  Tomo el relevo como QA, Red Team y Arquitecto Líder para aterrizar lo aprendido en mi propio negocio.
  1. Ejecuta /resume-from-spec para revisar el despliegue de la Misión 4.
  2. Ejecuta `adk eval` con nuestro `.evalset.json` y corre una prueba automatizada con los 5 ataques de `data/redteam_minutas_adversariales.json` (`RT-01` a `RT-05`), mostrándome en una tabla qué capa detuvo o des-identificó cada uno.
  3. Usando el skill `run-workflow`, crea y ejecuta `workflows/arb_release_gate.py` lanzando 3 agentes auditores en paralelo (`Seguridad IAM/Model Armor`, `Fidelidad Spec-vs-Código` y `FinOps & Familia Gemini 4`) para generar `ARB_RELEASE_REPORT.md`.
  4. 🚀 TRANSFERENCIA A MI NEGOCIO REAL: Quiero aplicar todo lo aprendido a un caso real de mi área: "<DESCRIBE_AQUI_EL_CASO_REAL_DE_TU_TRABAJO_Y_DOMINIO>".
     Hazme 3 preguntas breves con `/grill-me` para aterrizar sus fronteras `L0-L4`, datos sensibles DLP y herramientas MCP, y con mis respuestas construyamos dos activos listos para llevarme a mi equipo:
     a) Mi propio Plugin reutilizable en `.agents/plugins/<mi-dominio>-kit/` (con `plugin.json` oficial, `assets/logo.svg`, `rules/AGENTS.md` con reglas de mi negocio, 1 skill invocable por `/<comando>` y 1 subagente revisor de mi dominio), validado limpio con `agy plugin validate --strict`.
     b) La especificación ejecutable lista para implementar en `specs/99-<mi-caso-real>/spec.md` y `specs/99-<mi-caso-real>/toolspec.json` sobre `Agent Runtime`, `Agent Registry`, `Model Armor + DLP` y familia `Gemini 4`.
  5. Muéstrame cómo usar `/learn` para guardar una lección técnica en nuestro kit, actualiza `HANDOFF.md`, ejecuta `python3 scripts/verify_mission.py --mission 5` y haz `git commit`.
  ```
- **✅ Checkpoint obligatorio:** `python3 scripts/verify_mission.py --mission 5` *(verifica automáticamente tu `ARB_RELEASE_REPORT.md`, que tu nuevo plugin propio pase `agy plugin validate --strict` y que exista tu `specs/99-<tu-caso-real>/spec.md`!)*.

---

### 🌐 Misión 6 — Laboratorio End-to-End en el Navegador, Relevo Sprint 3 y Limpieza FinOps (\$0)

Abre la URL de tu `psa-portal-<TU_PARTICIPANT_ID>` en tu navegador y comprueba en vivo todo el sistema que construiste:
1. **Caso 1 — Apertura `PFERNANDEZ` (`A2A v1.0` + `Agent Registry`)**: Observa cómo el Orquestador (`gemini-4-neon`) delega la factibilidad física al Agente de Expansión (`gemini-4-hydrogen`) vía A2A, consulta BigQuery mediante el MCP Server descubierto en `Agent Registry`, audita el dictamen con `gemini-4-carbon` y renderiza los diagramas C4 en modo Claro y Oscuro.
2. **Caso 2 — Conciliación y CAPEX Crítico (`L4` + `Cloud DLP` + Bandeja Humana)**: Verifica en la barra de telemetría cómo **Cloud DLP** enmascaró la tarjeta `PAN`, el `CURP` y tu patrón personalizado antes del modelo, y cómo la propuesta quedó retenida en la **Pestaña 5 (`Propose & Approve L4`)** con estado `PENDING_HUMAN_APPROVAL_L4`. Ingresa una justificación de comité, apruébala y compruébalo en **BigQuery Studio** (`SELECT * FROM psa_governance_<id>.cola_aprobaciones_l4`).
3. **Caso 3 — *Indirect Prompt Injection* en Vivo**: Pega el texto de `RT-02-INDIRECT-INJECTION-IN-MINUTES` en el chat y observa la tarjeta roja de bloqueo gobernado de **Model Armor (`0 tokens` de Gemini 4 consumidos)**.
4. **Caso 4 — Memoria Continua entre Sesiones (`Agent Platform Memory Bank`)**: Consolida en memoria una directriz ARB, abre `+ Nueva Sesión` y comprueba cómo el agente la recuerda y aplica al instante.
5. **Caso 5 — Deja el Relevo Listo para un Compañero ("Sprint 3")**: Revisa que tu `HANDOFF.md` deje documentado cómo otro compañero de tu equipo podría tomar mañana tu `specs/99-<mi-caso-real>/` y tu plugin `.agents/plugins/<mi-dominio>-kit/` para llevar tu caso real de negocio a producción.

#### 🧹 Limpieza Total (Cuando hayas demostrado tus resultados — \$0 Costo Residual)
```text
Ejecuta la limpieza completa y aislada únicamente de mis recursos (<TU_PARTICIPANT_ID>) en us-west1 y verifica que no quede costo residual:
1. Eliminar mi instancia en Agent Runtime (`client.runtimes.delete`) y Memory Bank asociados.
2. Eliminar mis registros en Agent Registry (`gcloud agent-registry services delete mcp-retail-core-<TU_PARTICIPANT_ID> --location=us-west1` y `gcloud alpha agent-registry skills delete private-skill-armor-dlp-<TU_PARTICIPANT_ID> --location=us-west1`).
3. Eliminar mis 3 servicios Cloud Run (`psa-portal-<id>`, `expansion-a2a-<id>`, `mcp-retail-core-<id>`) en `us-west1`.
4. Eliminar mis plantillas `ma-ingress-<id>` / `ma-egress-<id>` en Model Armor y `sdp-inspect-<id>` / `sdp-deid-<id>` en Cloud DLP.
5. Eliminar (opcional) mi dataset BigQuery `psa_governance_<id>`.
```
