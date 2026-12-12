"""Find the installed SolidCraft CLI and forward arguments, including MCP stdio."""
import os
from pathlib import Path
import shutil
import sys


def locate():
    custom = os.environ.get("SOLIDCRAFT_CLI")
    bundle = "Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli"
    candidates = [custom] if custom else ["solidcraft-cli", "/" + bundle, str(Path.home() / bundle)]
    return next((path for name in candidates if (path := shutil.which(name))), None)


if __name__ == "__main__":
    executable = locate()
    if not executable:
        sys.exit("Install SolidCraft or set SOLIDCRAFT_CLI to the executable path.")
    args = sys.argv[1:]
    if args == ["mcp"]:
        workspace = Path(__file__).resolve().parents[1] / "local-data"
        workspace.mkdir(exist_ok=True)
        args.extend(["--allow-path", str(workspace)])
    os.execv(executable, [executable, *args])
