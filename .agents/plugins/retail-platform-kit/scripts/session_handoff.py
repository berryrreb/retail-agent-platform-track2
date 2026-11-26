#!/usr/bin/env python3
"""SessionStart Hook: Inyecta automáticamente el contexto de HANDOFF.md al abrir una nueva conversación.

Cumple el contrato oficial de Antigravity Lifecycle Hooks (stdin JSON camelCase -> stdout JSON).
Si el workspace activo no contiene HANDOFF.md, devuelve {} sin afectar otros proyectos.
"""

import json
import os
import subprocess
import sys


def resolve_workspace(payload: dict) -> str:
    cwd = payload.get("cwd")
    if cwd and os.path.isdir(cwd):
        return cwd
    workspaces = payload.get("workspacePaths") or []
    for path in workspaces:
        if path and os.path.isdir(path):
            return path
    return ""


def main() -> None:
    try:
        raw = sys.stdin.read().strip()
        payload = json.loads(raw) if raw else {}
    except Exception:
        print("{}")
        return

    workspace = resolve_workspace(payload)
    if not workspace:
        print("{}")
        return

    handoff_path = os.path.join(workspace, "HANDOFF.md")
    if not os.path.isfile(handoff_path):
        print("{}")
        return

    try:
        with open(handoff_path, "r", encoding="utf-8") as fh:
            lines = fh.readlines()
        handoff_excerpt = "".join(lines[:45]).strip()
    except Exception:
        handoff_excerpt = "HANDOFF.md detectado pero no pudo leerse."

    git_summary = ""
    try:
        log_proc = subprocess.run(
            ["git", "-C", workspace, "log", "--oneline", "-n", "3"],
            capture_output=True,
            text=True,
            timeout=3,
            check=False,
        )
        if log_proc.returncode == 0 and log_proc.stdout.strip():
            git_summary = f"\nÚltimos commits en Git:\n{log_proc.stdout.strip()}"
    except Exception:
        pass

    drift_notice = ""
    drift_file = os.path.join(workspace, ".agents", "contract_drift_report.json")
    if os.path.isfile(drift_file):
        try:
            with open(drift_file, "r", encoding="utf-8") as df:
                drift = json.load(df)
            if not drift.get("in_sync", True):
                drift_notice = (
                    f"\n⚠️ ALERTA DE CONTRATO DETECTADA: {drift.get('message', '')}"
                )
        except Exception:
            pass

    message = (
        "[Retail Platform Kit — Relevo Automático SessionStart]\n"
        "Se detectó HANDOFF.md activo en este repositorio. Usa esta bitácora y la carpeta specs/ "
        "como fuente de verdad para retomar el trabajo sin pedir contexto repetido al usuario:\n\n"
        f"{handoff_excerpt}{git_summary}{drift_notice}"
    )

    output = {
        "injectSteps": [
            {
                "systemMessage": {
                    "systemMessage": message
                }
            }
        ]
    }
    print(json.dumps(output, ensure_ascii=False))


if __name__ == "__main__":
    main()
