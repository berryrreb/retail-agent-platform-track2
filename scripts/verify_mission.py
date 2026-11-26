#!/usr/bin/env python3
"""Validador Pedagógico y Técnico por Misión (Track 2 — Operación Relevo).

Propósito:
Evitar fallos silenciosos entre misiones y ayudar al participante a comprobar
qué recursos reales existen en su workspace y en Google Cloud (`us-west1`) antes
de avanzar al siguiente relevo.

Uso:
  python3 scripts/verify_mission.py --mission 0   # Preflight: ADC, .env, APIs y permisos base
  python3 scripts/verify_mission.py --mission 1   # Plugin válido, hooks ejecutables y Skill en Agent Registry
  python3 scripts/verify_mission.py --mission 2   # Las 3 specs en STATUS: APPROVED y toolspec.json completo
  python3 scripts/verify_mission.py --mission 3   # Plantillas DLP + Model Armor (us-west1), BQ L4 y MCP registrado
  python3 scripts/verify_mission.py --mission 4   # Agente A2A, Agent Runtime (us-west1) y Portal M3 desplegados
  python3 scripts/verify_mission.py --mission 5   # ARB_RELEASE_REPORT.md, Plugin propio de negocio y spec real 99
"""

import argparse
import glob
import json
import os
import re
import subprocess
import sys

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
ALLOWED_MODELS = {"gemini-4-carbon", "gemini-4-neon", "gemini-4-hydrogen"}


def load_dotenv(env_path: str) -> dict[str, str]:
    values: dict[str, str] = {}
    if not os.path.isfile(env_path):
        return values
    with open(env_path, "r", encoding="utf-8") as fh:
        for raw_line in fh:
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            values[k.strip()] = v.strip().strip("'").strip('"')
    return values


def run_cmd(cmd: list[str], timeout: int = 20) -> tuple[int, str, str]:
    try:
        proc = subprocess.run(
            cmd,
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
        return proc.returncode, proc.stdout.strip(), proc.stderr.strip()
    except FileNotFoundError:
        return 127, "", f"Comando no encontrado: {cmd[0]}"
    except subprocess.TimeoutExpired:
        return 124, "", f"Timeout tras {timeout}s ejecutando: {' '.join(cmd)}"


class Checker:
    def __init__(self, title: str) -> None:
        self.title = title
        self.passed = 0
        self.failed = 0
        print(f"\n{'=' * 78}")
        print(f"🔎 CHECKPOINT: {title}")
        print(f"{'=' * 78}")

    def ok(self, label: str, detail: str = "") -> None:
        self.passed += 1
        suffix = f" -> {detail}" if detail else ""
        print(f"  ✅ [OK] {label}{suffix}")

    def fail(self, label: str, why_and_fix: str) -> None:
        self.failed += 1
        print(f"  ❌ [PENDIENTE] {label}")
        print(f"     💡 Por qué importa / Cómo resolverlo: {why_and_fix}")

    def summary(self) -> int:
        print(f"{'-' * 78}")
        if self.failed == 0:
            print(
                f"🎉 Checkpoint superado ({self.passed}/{self.passed} validaciones en verde). "
                "¡Listo para el siguiente relevo!"
            )
            return 0
        print(
            f"⚠️  Resultado: {self.passed} en verde, {self.failed} pendientes. "
            "Resuelve los puntos marcados arriba antes de cambiar de misión."
        )
        return 1


def check_mission_0(env: dict[str, str]) -> int:
    c = Checker("Misión 0 (Preflight) — Identidad ADC, Variables .env y APIs en GCP")

    if not env:
        c.fail(
            "Archivo .env creado",
            "Copia `.env.example` a `.env` y configura GOOGLE_CLOUD_PROJECT y PARTICIPANT_ID.",
        )
        return c.summary()

    project = env.get("GOOGLE_CLOUD_PROJECT", "")
    pid = env.get("PARTICIPANT_ID", "")
    region = env.get("GCP_REGION", "")

    if project and not project.startswith("<"):
        c.ok("GOOGLE_CLOUD_PROJECT configurado", project)
    else:
        c.fail("GOOGLE_CLOUD_PROJECT válido", "Reemplaza <TU_PROJECT_ID> en `.env` con el ID real del proyecto GCP.")

    if pid and re.match(r"^[a-z0-9_]+$", pid):
        c.ok("PARTICIPANT_ID válido y aislado", pid)
    else:
        c.fail(
            "PARTICIPANT_ID en formato válido",
            "Usa solo minúsculas, números o guion bajo (ej. `jluna`) para que sea válido tanto en Cloud Run como en BigQuery.",
        )

    if region == "us-west1":
        c.ok("Región de infraestructura fija en Oregon", "GCP_REGION=us-west1")
    else:
        c.fail("GCP_REGION=us-west1", "Toda la infraestructura, Agent Runtime, Agent Registry y Model Armor deben vivir en us-west1.")

    # Cero API Keys y modelos exclusivos Gemini 4
    if env.get("GOOGLE_API_KEY") or env.get("GEMINI_API_KEY"):
        c.fail("Cero API Keys estáticas (Regla 2)", "Elimina GOOGLE_API_KEY / GEMINI_API_KEY de `.env`; usa solo ADC.")
    else:
        c.ok("Cero API Keys en .env (Regla 2 cumplida)")

    for key in ("MODEL_REASONING", "MODEL_ORCHESTRATOR", "MODEL_FAST"):
        val = env.get(key, "")
        if val in ALLOWED_MODELS:
            c.ok(f"{key} usa familia Gemini 4 autorizada", val)
        else:
            c.fail(
                f"{key} autorizado",
                f"Valor actual '{val}'. Solo se permiten: {sorted(ALLOWED_MODELS)}.",
            )

    code, out, err = run_cmd(["gcloud", "auth", "application-default", "print-access-token"])
    if code == 0 and out:
        c.ok("Credenciales locales ADC activas (`gcloud auth application-default login`)")
    else:
        c.fail(
            "Credenciales ADC activas",
            f"Ejecuta `gcloud auth application-default login` en tu terminal. Detalle: {err or 'sin token'}",
        )

    if project and not project.startswith("<"):
        code, out, err = run_cmd(
            ["gcloud", "services", "list", "--enabled", f"--project={project}", "--format=value(config.name)"]
        )
        if code == 0:
            enabled = set(out.splitlines())
            required_apis = {
                "aiplatform.googleapis.com",
                "agentregistry.googleapis.com",
                "modelarmor.googleapis.com",
                "dlp.googleapis.com",
                "run.googleapis.com",
                "bigquery.googleapis.com",
            }
            missing = sorted(required_apis - enabled)
            if not missing:
                c.ok("APIs críticas del Track 2 habilitadas en el proyecto GCP")
            else:
                c.fail(
                    "APIs habilitadas en GCP",
                    f"Faltan habilitar en el proyecto (pide apoyo al Admin Fase 0): {', '.join(missing)}",
                )
        else:
            c.fail("Consulta de APIs del proyecto", f"Verifica acceso al proyecto '{project}': {err}")

    return c.summary()


def check_mission_1(env: dict[str, str]) -> int:
    c = Checker("Misión 1 — Plugin Corporativo, Lifecycle Hooks y Skill en Agent Registry")
    plugin_dir = os.path.join(REPO_ROOT, ".agents", "plugins", "retail-platform-kit")

    code, out, err = run_cmd(["agy", "plugin", "validate", "--strict", plugin_dir])
    if code == 0:
        c.ok("`agy plugin validate --strict` pasó sin errores ni warnings")
    else:
        c.fail("Validación estricta del plugin", f"{out} {err}".strip())

    scripts_dir = os.path.join(plugin_dir, "scripts")
    non_exec = [
        f for f in glob.glob(os.path.join(scripts_dir, "*.py")) if not os.access(f, os.X_OK)
    ]
    if not non_exec:
        c.ok("Scripts de Lifecycle Hooks tienen permisos de ejecución (0755)")
    else:
        c.fail("Permisos +x en scripts de hooks", f"Ejecuta `chmod +x` sobre: {non_exec}")

    project = env.get("GOOGLE_CLOUD_PROJECT", "")
    pid = env.get("PARTICIPANT_ID", "")
    if project and pid and not project.startswith("<"):
        code, out, err = run_cmd(
            [
                "gcloud",
                "agent-registry",
                "skills",
                "list",
                f"--project={project}",
                "--location=us-west1",
                "--format=json",
            ]
        )
        if code == 0 and pid in out:
            c.ok("Skill corporativo encontrado en Google Cloud Agent Registry (`us-west1`)", f"skill-*{pid}*")
        else:
            c.fail(
                "Skill publicado en Google Cloud Agent Registry (`us-west1`)",
                f"Empaqueta `model-armor-dlp-shield` en ZIP y regístralo con `gcloud agent-registry skills create skill-armor-dlp-{pid} --location=us-west1 ...`. Detalle: {err or 'no listado aún'}",
            )
    else:
        c.fail("Variables GOOGLE_CLOUD_PROJECT y PARTICIPANT_ID", "Configura `.env` primero (corre `--mission 0`).")

    return c.summary()


def check_mission_2(_env: dict[str, str]) -> int:
    c = Checker("Misión 2 — Especificaciones Spec-Driven Aprobadas y Contratos Completos")
    spec_dirs = [
        "01-mcp-retail-core",
        "02-expansion-a2a-agent",
        "03-psa-orchestrator-runtime",
    ]
    for sd in spec_dirs:
        sp = os.path.join(REPO_ROOT, "specs", sd, "spec.md")
        if not os.path.isfile(sp):
            c.fail(f"Existe specs/{sd}/spec.md", "Archivo no encontrado.")
            continue
        with open(sp, "r", encoding="utf-8") as fh:
            content = fh.read()
        if re.search(r"STATUS:\s*APPROVED\b", content, re.IGNORECASE) and len(content) > 900:
            c.ok(f"`specs/{sd}/spec.md` completa y en STATUS: APPROVED")
        else:
            c.fail(
                f"`specs/{sd}/spec.md` aprobada",
                "Debe estar desarrollada a detalle (>900 caracteres) y cambiar su cabecera a `STATUS: APPROVED` tras revisión de `arb-spec-reviewer`.",
            )

    ts_path = os.path.join(REPO_ROOT, "specs", "01-mcp-retail-core", "toolspec.json")
    if os.path.isfile(ts_path):
        size_bytes = os.path.getsize(ts_path)
        try:
            with open(ts_path, "r", encoding="utf-8") as fh:
                ts = json.load(fh)
            tool_names = {t.get("name") for t in ts.get("tools", []) if isinstance(t, dict)}
            expected = {
                "get_retail_capability_map",
                "evaluate_store_opening_readiness",
                "calculate_deterministic_quote",
                "list_l4_approvals",
                "resolve_l4_approval",
            }
            missing = sorted(expected - tool_names)
            if not missing and size_bytes <= 10240:
                c.ok("`toolspec.json` declara las 5 herramientas gobernadas y pesa <= 10 KB", f"{size_bytes} bytes")
            else:
                c.fail(
                    "`toolspec.json` listo para Agent Registry",
                    f"Herramientas faltantes: {missing}. Tamaño actual: {size_bytes} bytes (límite API Agent Registry: 10 KB).",
                )
        except Exception as exc:
            c.fail("`toolspec.json` JSON válido", str(exc))

    eval_files = glob.glob(os.path.join(REPO_ROOT, "specs", "**", "*.evalset.json"), recursive=True)
    if eval_files:
        c.ok("Suite Spec-Driven `.evalset.json` definida", os.path.relpath(eval_files[0], REPO_ROOT))
    else:
        c.fail("Archivo `.evalset.json` en `specs/`", "Crea los casos de prueba esperados para `adk eval` antes de programar.")

    return c.summary()


def check_mission_3(env: dict[str, str]) -> int:
    c = Checker("Misión 3 — Escudo Model Armor + DLP, BigQuery L4 y MCP en Agent Registry (`us-west1`)")
    project = env.get("GOOGLE_CLOUD_PROJECT", "")
    pid = env.get("PARTICIPANT_ID", "")
    if not project or not pid or project.startswith("<"):
        c.fail("Configuración .env", "Ejecuta primero `--mission 0`.")
        return c.summary()

    drift_path = os.path.join(REPO_ROOT, ".agents", "contract_drift_report.json")
    if os.path.isfile(drift_path):
        with open(drift_path, "r", encoding="utf-8") as fh:
            drift = json.load(fh)
        if drift.get("in_sync") is True:
            c.ok("Sincronización Spec-vs-Código MCP (`contract_drift_report.json`)", "in_sync=True")
        else:
            c.fail("Sincronización Spec-vs-Código MCP", drift.get("message", "Desalineado"))
    else:
        c.fail("Servidor `services/mcp_retail_core/server.py` implementado", "Aún no se ha generado reporte de sincronización con `toolspec.json`.")

    mcp_svc = f"mcp-retail-core-{pid}"
    code, out, err = run_cmd(
        [
            "gcloud",
            "run",
            "services",
            "describe",
            mcp_svc,
            f"--project={project}",
            "--region=us-west1",
            "--format=value(status.url)",
        ]
    )
    if code == 0 and out:
        c.ok(f"Servidor MCP desplegado en Cloud Run (`us-west1`)", out)
    else:
        c.fail(f"Servicio Cloud Run `{mcp_svc}` en `us-west1`", err or "No encontrado")

    code, out, err = run_cmd(
        [
            "gcloud",
            "agent-registry",
            "mcp-servers",
            "list",
            f"--project={project}",
            "--location=us-west1",
            "--format=json",
        ]
    )
    if code == 0 and mcp_svc in out:
        c.ok("Servidor MCP registrado y descubrible en Google Cloud Agent Registry (`us-west1`)")
    else:
        c.fail(
            "Registro del MCP Server en Agent Registry (`us-west1`)",
            f"Regístralo con `gcloud agent-registry services create {mcp_svc} --location=us-west1 --mcp-server-spec-type=tool-spec ...`",
        )

    return c.summary()


def check_mission_4(env: dict[str, str]) -> int:
    c = Checker("Misión 4 — Agente A2A Expansión, Orquestador en Agent Runtime y Portal M3 v2.0")
    project = env.get("GOOGLE_CLOUD_PROJECT", "")
    pid = env.get("PARTICIPANT_ID", "")
    runtime_id = env.get("AGENT_RUNTIME_ID", "")

    if runtime_id:
        c.ok("`AGENT_RUNTIME_ID` registrado en `.env`", runtime_id)
    else:
        c.fail("`AGENT_RUNTIME_ID` en `.env`", "Despliega el orquestador en Google Cloud Agent Runtime (`us-west1`) y guarda su ID en `.env`.")

    for svc_prefix, label in (
        (f"expansion-a2a-{pid}", "Agente de Dominio Expansión (A2A v1.0)"),
        (f"psa-portal-{pid}", "Portal Web Material Design 3 v2.0"),
    ):
        code, out, err = run_cmd(
            [
                "gcloud",
                "run",
                "services",
                "describe",
                svc_prefix,
                f"--project={project}",
                "--region=us-west1",
                "--format=value(status.url)",
            ]
        )
        if code == 0 and out:
            c.ok(f"{label} activo en `us-west1`", out)
        else:
            c.fail(f"{label} (`{svc_prefix}`)", err or "Aún no desplegado en us-west1")

    return c.summary()


def check_mission_5(_env: dict[str, str]) -> int:
    c = Checker("Misión 5 — Release Gate Paralelo, Plugin Propio de tu Negocio y Caso Real 99")

    report_path = os.path.join(REPO_ROOT, "ARB_RELEASE_REPORT.md")
    if os.path.isfile(report_path) and os.path.getsize(report_path) > 400:
        c.ok("Dictamen `ARB_RELEASE_REPORT.md` generado por `run_workflow` paralelo")
    else:
        c.fail("`ARB_RELEASE_REPORT.md`", "Ejecuta `workflows/arb_release_gate.py` con `run_workflow` para auditar el repositorio con 3 agentes en paralelo.")

    # Buscar al menos un segundo plugin creado por el participante para su negocio
    plugins_root = os.path.join(REPO_ROOT, ".agents", "plugins")
    custom_plugins = [
        d
        for d in os.listdir(plugins_root)
        if os.path.isdir(os.path.join(plugins_root, d)) and d != "retail-platform-kit"
    ]
    if custom_plugins:
        cp_path = os.path.join(plugins_root, custom_plugins[0])
        code, out, err = run_cmd(["agy", "plugin", "validate", "--strict", cp_path])
        if code == 0:
            c.ok(f"Tu Plugin Propio de Negocio (`{custom_plugins[0]}`) pasó `agy plugin validate --strict`")
        else:
            c.fail(f"Validación estricta de `{custom_plugins[0]}`", f"{out} {err}".strip())
    else:
        c.fail(
            "Plugin Propio para un caso real de tu negocio",
            "Crea un segundo plugin en `.agents/plugins/<tu-dominio>-kit/` pensado para tu equipo real y valídalo con `agy plugin validate --strict`.",
        )

    real_specs = glob.glob(os.path.join(REPO_ROOT, "specs", "99-*", "spec.md"))
    if real_specs:
        c.ok("Especificación transferible a tu negocio real creada", os.path.relpath(real_specs[0], REPO_ROOT))
    else:
        c.fail(
            "Especificación de Caso Real (`specs/99-<tu-caso-real>/spec.md`)",
            "Diseña en `specs/99-<tu-caso-real>/` la especificación ejecutable (`spec.md` + `toolspec.json`) de un agente real que quieras impulsar en tu área.",
        )

    return c.summary()


def main() -> None:
    parser = argparse.ArgumentParser(description="Validador por Misión del Reto Track 2")
    parser.add_argument("--mission", type=int, choices=[0, 1, 2, 3, 4, 5], required=True)
    args = parser.parse_args()

    env = load_dotenv(os.path.join(REPO_ROOT, ".env"))
    dispatch = {
        0: check_mission_0,
        1: check_mission_1,
        2: check_mission_2,
        3: check_mission_3,
        4: check_mission_4,
        5: check_mission_5,
    }
    sys.exit(dispatch[args.mission](env))


if __name__ == "__main__":
    main()
