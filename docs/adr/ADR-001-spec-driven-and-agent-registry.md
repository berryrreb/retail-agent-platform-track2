# ADR-001: Adopción de Desarrollo Spec-Driven (SDD) y Descubrimiento Dinámico vía Google Cloud Agent Registry

- **Estado:** Aprobado por el Comité de Arquitectura de IA (ARB)
- **Fecha:** Noviembre 2026
- **Contexto:** Evolución del Track 1 (Agente Monolítico) hacia el Track 2 (Plataforma Multi-Agente Reutilizable)

---

## 1. Problema Detectado en el Track 1 (Por qué cambiamos nuestra forma de trabajar)

Durante el despliegue inicial del Agente PSA en el Track 1 observamos tres fricciones reales de escalabilidad entre desarrolladores:
1. **Deriva de Contratos (*Contract Drift*) por "Vibe Coding"**: Cuando el backend (`main.py`) y el frontend (`app.js`) se generaron con prompts conversacionales separados sin un esquema previo compartido, ocurrieron errores `HTTP 500` y botones inactivos porque un componente devolvía `{"cases": [...]}` y el otro leía `state.samples[key]`.
2. **Pérdida de Contexto al Colaborar**: El razonamiento arquitectónico quedaba atrapado dentro de la sesión local de Antigravity de una sola persona; otro miembro del equipo no podía retomar una funcionalidad a mitad de camino sin re-investigar todo el código.
3. **Herramientas Duplicadas y URLs Hardcodeadas**: Las herramientas de BigQuery estaban embebidas como funciones locales dentro de un único agente. Si otro dominio (ej. Expansión o Cadena de Suministro) necesitaba consultar el catálogo de capacidades o registrar una propuesta `L4`, tenía que copiar y pegar el código Python.

---

## 2. Decisión Arquitectónica

1. **Desarrollo Spec-Driven Obligatorio (`specs/` + `HANDOFF.md`)**:
   - Todo servidor MCP, agente de dominio u orquestador se diseña **primero como especificación ejecutable** en `specs/<modulo>/` usando `/grill-me` y `/plan`:
     - `spec.md`: Objetivo, fronteras de dominio, nivel de riesgo `L0–L4` y criterios de aceptación.
     - `toolspec.json` / `contracts/*.schema.json`: Contratos formales de entrada/salida consumidos tanto por los desarrolladores/subagentes como por **Google Cloud Agent Registry**.
     - `evals/*.evalset.json`: Casos de prueba automatizados para `adk eval`.
   - `HANDOFF.md` actúa como bitácora viva de relevo entre sesiones y desarrolladores, inyectada automáticamente por el hook `SessionStart` del plugin corporativo.
2. **Desacoplamiento en `Agent Runtime` + `Cloud Run MCP` + `Agent Registry (GA)`**:
   - Las capacidades deterministas de datos y gobierno viven en un **Servidor MCP Remoto (`mcp-retail-core-<id>`)** sobre Cloud Run (`Streamable HTTP` en `/mcp`, privado con OIDC).
   - El servidor MCP se registra declarativamente en **Google Cloud Agent Registry (`us-west1`)** usando directamente `specs/01-mcp-retail-core/toolspec.json`.
   - Los agentes desplegados en **Gemini Enterprise Agent Platform — Agent Runtime (`us-west1`)** descubren el conjunto de herramientas en tiempo de ejecución mediante `AgentRegistry(project_id, location, header_provider=...).get_mcp_toolset(...)`, eliminando cualquier URL fija en el código de los agentes.
3. **Orquestación en 2 Niveles con Protocolo `A2A v1.0` (Reglas 5 y 7 del Blueprint)**:
   - El **Agente de Dominio Expansión** expone su `AgentCard` (`/.well-known/agent.json`) y encapsula su lógica de dominio; el **Orquestador PSA** delega en él vía `RemoteA2aAgent(..., use_legacy=False)` sin invocar herramientas exclusivas de Expansión por su cuenta.

---

## 3. Consecuencias Positivas
- **Cero deriva entre equipos**: Backend, Frontend, Servidores MCP y Evaluaciones nacen del mismo archivo de contrato en `specs/`.
- **Reutilización inmediata**: Un tercer o cuarto agente futuro reutiliza `mcp-retail-core-<id>` desde `Agent Registry` en 3 líneas de código.
- **Relevos en segundos**: Cualquier integrante del squad puede hacer `git pull`, abrir una sesión limpia en Antigravity y continuar el desarrollo con `@resume-from-spec`.
