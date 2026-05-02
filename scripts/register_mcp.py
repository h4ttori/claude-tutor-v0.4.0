"""
register_mcp.py — Registra el server notebooklm-bridge en claude_desktop_config.json.

Uso (desde install.bat):
    python register_mcp.py <config_path> <server_py_path>

Comportamiento:
  - Si claude_desktop_config.json no existe → lo crea.
  - Si existe → hace backup (.bak) y mergea sin pisar otros mcpServers.
  - Si "notebooklm-bridge" ya existe → lo sobreescribe.
  - Usa sys.executable como command, así apunta al Python que esté ejecutando este script
    (el mismo que tiene notebooklm-py instalado).
"""

import json
import shutil
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 3:
        print("Uso: python register_mcp.py <config_path> <server_py_path>", file=sys.stderr)
        return 2

    config_path = Path(sys.argv[1])
    server_path = Path(sys.argv[2]).resolve()
    python_exe = sys.executable

    if not server_path.exists():
        print(f"ERROR: server.py no existe en {server_path}", file=sys.stderr)
        return 1

    config: dict = {}
    if config_path.exists():
        backup = config_path.with_suffix(config_path.suffix + ".bak")
        shutil.copy2(config_path, backup)
        print(f"  backup creado: {backup}")
        try:
            config = json.loads(config_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            print(f"  AVISO: config existente esta corrupto ({exc}); lo voy a reemplazar.")
            config = {}

    config.setdefault("mcpServers", {})
    already = "notebooklm-bridge" in config["mcpServers"]
    config["mcpServers"]["notebooklm-bridge"] = {
        "command": python_exe,
        "args": [str(server_path).replace("\\", "/")],
        "env": {},
    }

    config_path.parent.mkdir(parents=True, exist_ok=True)
    config_path.write_text(
        json.dumps(config, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    verbo = "actualizado" if already else "registrado"
    print(f"  notebooklm-bridge {verbo} en {config_path}")
    print(f"    command: {python_exe}")
    print(f"    args:    [{server_path}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
