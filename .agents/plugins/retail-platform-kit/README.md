# Retail Agent Platform Kit (`retail-platform-kit` v2.0.0)

Este paquete sigue al 100% la [especificación oficial de Plugins de Google Antigravity](https://antigravity.google/docs/plugins) y vive en **`.agents/plugins/retail-platform-kit/`** para su autodescubrimiento inmediato al clonar el repositorio.

## Estructura Oficial del Paquete

```text
.agents/plugins/retail-platform-kit/
├── plugin.json               # Manifiesto validado ($schema https://antigravity.google/schemas/v1/plugin.json)
├── README.md                 # Documentación mostrada en la tarjeta del plugin
├── assets/
│   └── logo.svg              # Ícono cuadrado 128x128 con margen transparente compatible con Light/Dark
├── hooks.json                # Lifecycle Hooks (SessionStart, PreToolUse y PostToolUse)
├── scripts/                  # Scripts ejecutables (0755) invocados por hooks.json
│   ├── session_handoff.py
│   ├── pre_tool_guardrail.py
│   └── contract_drift_check.py
├── rules/
│   └── AGENTS.md             # Reglas siempre activas del Comité ARB 2026
├── agents/                   # Subagentes especialistas (subagent: true, mainAgent: true)
│   ├── arb-spec-reviewer.md
│   └── security-iam-auditor.md
└── skills/                   # 5 Skills invocables con /<skill-name>
    ├── resume-from-spec/
    ├── spec-architect/
    ├── model-armor-dlp-shield/
    ├── mcp-registry-publisher/
    └── agent-runtime-a2a-deployer/
```

## Validación e Instalación Global con `agy plugin`

```bash
# Validar manifiesto, frontmatter, logo y hooks en modo estricto
agy plugin validate --strict ./.agents/plugins/retail-platform-kit

# Instalar en ~/.gemini/config/plugins/retail-platform-kit para reutilizarlo en todos tus proyectos
agy plugin install ./.agents/plugins/retail-platform-kit

# Listar componentes cargados
agy plugin list
```
