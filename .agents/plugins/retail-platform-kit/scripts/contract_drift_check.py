#!/usr/bin/env python3
"""PostToolUse Hook: Detector de Deriva de Contrato (Spec-vs-Código) para el Servidor MCP.

Compara los nombres de herramientas declarados en `specs/01-mcp-retail-core/toolspec.json`
contra las funciones decoradas con `@mcp.tool` en `services/mcp_retail_core/`.
Guarda el reporte en `.agents/contract_drift_report.json` y devuelve siempre `{}` en stdout
conforme al contrato oficial PostToolUse de Antigravity.
"""

import ast
import glob
import json
import os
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


def extract_mcp_tools_from_py(py_dir: str) -> set[str]:
    found: set[str] = set()
    for py_file in glob.glob(os.path.join(py_dir, "*.py")):
        if os.path.basename(py_file) == "server_draft.py" and os.path.isfile(
            os.path.join(py_dir, "server.py")
        ):
            continue
        try:
            with open(py_file, "r", encoding="utf-8") as fh:
                tree = ast.parse(fh.read(), filename=py_file)
            for node in ast.walk(tree):
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    for dec in node.decorator_list:
                        dec_str = ast.unparse(dec) if hasattr(ast, "unparse") else ""
                        if "mcp.tool" in dec_str:
                            found.add(node.name)
        except Exception:
            continue
    return found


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

    toolspec_path = os.path.join(workspace, "specs", "01-mcp-retail-core", "toolspec.json")
    mcp_dir = os.path.join(workspace, "services", "mcp_retail_core")
    if not (os.path.isfile(toolspec_path) and os.path.isdir(mcp_dir)):
        print("{}")
        return

    try:
        with open(toolspec_path, "r", encoding="utf-8") as fh:
            spec_data = json.load(fh)
        spec_tools = {
            t.get("name")
            for t in (spec_data.get("tools") or [])
            if isinstance(t, dict) and t.get("name")
        }
        code_tools = extract_mcp_tools_from_py(mcp_dir)

        missing_in_code = sorted(spec_tools - code_tools)
        undeclared_in_spec = sorted(code_tools - spec_tools)
        in_sync = not missing_in_code and not undeclared_in_spec and len(spec_tools) > 0

        report = {
            "in_sync": in_sync,
            "spec_tools": sorted(spec_tools),
            "code_tools": sorted(code_tools),
            "missing_in_code": missing_in_code,
            "undeclared_in_spec": undeclared_in_spec,
            "message": (
                "Contratos toolspec.json y código MCP sincronizados."
                if in_sync
                else f"Faltan en código: {missing_in_code}; No declaradas en toolspec.json: {undeclared_in_spec}"
            ),
        }
        agents_dir = os.path.join(workspace, ".agents")
        os.makedirs(agents_dir, exist_ok=True)
        with open(
            os.path.join(agents_dir, "contract_drift_report.json"),
            "w",
            encoding="utf-8",
        ) as out_fh:
            json.dump(report, out_fh, indent=2, ensure_ascii=False)
    except Exception:
        pass

    print("{}")


if __name__ == "__main__":
    main()
