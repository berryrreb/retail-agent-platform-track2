#!/usr/bin/env python3
"""PreToolUse Hook: Guardrail ARB Shift-Left en tiempo de desarrollo.

Bloquea automáticamente:
1. Uso de API Keys estáticas (GOOGLE_API_KEY / GEMINI_API_KEY con valor real) o creación de llaves JSON de Service Account.
2. Comandos `gcloud run deploy` que omitan `--min-instances` (0) o `--service-account`.
3. Creación o edición de código productivo bajo `services/<modulo>/` mientras su `specs/<spec>/spec.md` siga en STATUS: DRAFT o STATUS: TODO.
"""

import json
import os
import re
import sys


SERVICE_TO_SPEC_MAP = {
    "mcp_retail_core": os.path.join("specs", "01-mcp-retail-core", "spec.md"),
    "expansion_a2a": os.path.join("specs", "02-expansion-a2a-agent", "spec.md"),
    "psa_orchestrator": os.path.join("specs", "03-psa-orchestrator-runtime", "spec.md"),
    "psa_portal": os.path.join("specs", "03-psa-orchestrator-runtime", "spec.md"),
}


def resolve_workspace(payload: dict) -> str:
    cwd = payload.get("cwd")
    if cwd and os.path.isdir(cwd):
        return cwd
    workspaces = payload.get("workspacePaths") or []
    for path in workspaces:
        if path and os.path.isdir(path):
            return path
    return ""


def deny(reason: str) -> None:
    print(json.dumps({"decision": "deny", "reason": reason}, ensure_ascii=False))
    sys.exit(0)


def allow() -> None:
    print(json.dumps({"decision": "allow"}))
    sys.exit(0)


def contains_live_api_key(text: str) -> bool:
    if not text:
        return False
    if re.search(r"AIza[0-9A-Za-z\-_]{20,}", text):
        return True
    for var in ("GOOGLE_API_KEY", "GEMINI_API_KEY"):
        match = re.search(rf"{var}\s*=\s*['\"]?([^\s'\"#]+)", text)
        if match:
            val = match.group(1).strip()
            if val and val.upper() not in ("NONE", "FALSE", "EMPTY", "<PROHIBIDO>"):
                return True
    return False


def check_spec_approved(workspace: str, target_path: str) -> None:
    if not workspace or not target_path:
        return
    abs_ws = os.path.abspath(workspace)
    abs_target = (
        os.path.abspath(target_path)
        if os.path.isabs(target_path)
        else os.path.abspath(os.path.join(abs_ws, target_path))
    )
    if not abs_target.startswith(os.path.join(abs_ws, "services") + os.sep):
        return
    if not abs_target.endswith(".py"):
        return

    rel_parts = os.path.relpath(abs_target, os.path.join(abs_ws, "services")).split(os.sep)
    service_dir = rel_parts[0] if rel_parts else ""
    spec_rel = SERVICE_TO_SPEC_MAP.get(service_dir)
    if not spec_rel:
        return

    spec_abs = os.path.join(abs_ws, spec_rel)
    if not os.path.isfile(spec_abs):
        deny(
            f"[ARB Spec-Driven Gate] Bloqueado: No existe '{spec_rel}'. "
            "Primero diseña la especificación antes de escribir código en services/."
        )

    try:
        with open(spec_abs, "r", encoding="utf-8") as fh:
            header = fh.read(2000)
    except Exception:
        return

    if not re.search(r"STATUS:\s*APPROVED\b", header, re.IGNORECASE):
        deny(
            f"[ARB Spec-Driven Gate] Bloqueado: '{spec_rel}' aún no tiene 'STATUS: APPROVED'. "
            "Completa primero la especificación (Misión 2), audítala con 'arb-spec-reviewer' y cambia su estado a STATUS: APPROVED."
        )


def main() -> None:
    try:
        raw = sys.stdin.read().strip()
        payload = json.loads(raw) if raw else {}
    except Exception:
        allow()

    workspace = resolve_workspace(payload)
    # Solo aplicar reglas estrictas de proyecto si estamos en un repo del reto (contiene HANDOFF.md)
    is_challenge_repo = bool(
        workspace and os.path.isfile(os.path.join(workspace, "HANDOFF.md"))
    )
    if not is_challenge_repo:
        allow()

    tool_call = payload.get("toolCall") or {}
    tool_name = tool_call.get("name", "")
    args = tool_call.get("args") or {}

    if tool_name == "run_command":
        cmd = args.get("CommandLine") or args.get("command") or ""
        if contains_live_api_key(cmd):
            deny(
                "[Regla 2 ARB — Seguridad] Bloqueado: Se detectó GOOGLE_API_KEY / GEMINI_API_KEY o llave AIza. "
                "Usa exclusivamente ADC local o Service Account dedicada en GCP."
            )
        if re.search(r"gcloud\s+iam\s+service-accounts\s+keys\s+create", cmd):
            deny(
                "[Regla 2 ARB — Seguridad] Bloqueado: Está prohibido descargar llaves JSON estáticas de Service Accounts."
            )
        if re.search(r"gcloud\s+run\s+deploy\b", cmd):
            if "--min-instances" not in cmd:
                deny(
                    "[FinOps Well-Architected Gate] Bloqueado: Todo 'gcloud run deploy' debe incluir '--min-instances 0' o '--min-instances=0' para garantizar $0 costo en reposo."
                )
            if "--service-account" not in cmd:
                deny(
                    "[Regla 2 ARB — Identidad Propia] Bloqueado: Todo 'gcloud run deploy' debe adjuntar '--service-account sa-psa-<PARTICIPANT_ID>@<PROJECT_ID>.iam.gserviceaccount.com'."
                )

    elif tool_name in ("write_file", "edit_file", "write_to_file", "replace_file_content"):
        target_path = (
            args.get("Path")
            or args.get("TargetFile")
            or args.get("path")
            or ""
        )
        content_blob = " ".join(
            str(args.get(k, ""))
            for k in ("Content", "Replacement", "CodeContent", "ReplacementContent")
        )
        # No bloquear archivos de documentación o datos de red-teaming
        if target_path.endswith((".py", ".env", ".sh", ".yaml", ".yml")):
            if contains_live_api_key(content_blob):
                deny(
                    "[Regla 2 ARB — Seguridad] Bloqueado: No se permite escribir API Keys estáticas en archivos de código o configuración."
                )
            allowed_models = {"gemini-4-carbon", "gemini-4-neon", "gemini-4-hydrogen"}
            for found_model in re.findall(r"gemini-[0-9a-zA-Z\.\-]+", content_blob):
                if found_model.lower() not in allowed_models:
                    deny(
                        f"[Portafolio Gobernado ARB] Bloqueado modelo '{found_model}': En Track 2 solo están autorizados gemini-4-carbon, gemini-4-neon y gemini-4-hydrogen."
                    )
        check_spec_approved(workspace, target_path)

    allow()


if __name__ == "__main__":
    main()
