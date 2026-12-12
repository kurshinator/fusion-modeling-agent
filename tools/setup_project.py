"""Prepare the local Codex, Claude, SolidCraft, and Blender project and fetch starter assets."""
import argparse
from solidcraft_cli import locate
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
from tempfile import NamedTemporaryFile
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
LIBRARY = ROOT / "02_Blender_References"


def matches(path, asset):
    if not path.is_file() or path.stat().st_size != asset["bytes"]:
        return False
    digest = hashlib.new(asset["algorithm"])
    with path.open("rb") as file:
        for block in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest() == asset["checksum"]


def download(asset):
    path = LIBRARY / asset["path"]
    label = asset["path"]
    if path.exists():
        if matches(path, asset):
            return f"Ready: {label}"
        raise ValueError(f"Existing file differs and was preserved: {label}")

    path.parent.mkdir(parents=True, exist_ok=True)
    request = Request(asset["url"], headers={"User-Agent": "SolidCraftModelingAgent/1.0"})
    with NamedTemporaryFile(dir=path.parent, delete=False) as output:
        temporary = Path(output.name)
    try:
        with urlopen(request, timeout=45) as response, temporary.open("wb") as output:
            shutil.copyfileobj(response, output)
        if not matches(temporary, asset):
            raise ValueError(f"Download failed verification: {label}")
        try:
            os.link(temporary, path)
        except FileExistsError:
            if not matches(path, asset):
                raise ValueError(f"Another file was placed at {label}; it was preserved.")
    finally:
        temporary.unlink()
    return f"Ready: {label}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline", action="store_true",
                        help="Prepare the folders and check local tools without downloading references.")
    args = parser.parse_args()
    for relative in ("local-data/references", "local-data/renders"):
        (ROOT / relative).mkdir(parents=True, exist_ok=True)

    skills = ROOT / ".claude" / "skills"
    for name in ("solidcraft-modeling", "blender-product-rendering", "solidcraft-preview"):
        if not (skills / name / "SKILL.md").is_file():
            parser.exit(1, f"Project skill missing: {name}. Use a fresh checkout or repository archive.\n")
        print(f"Project skill ready: {name}")

    blender = shutil.which("blender")
    mac_blender = Path("/Applications/Blender.app/Contents/MacOS/Blender")
    if not blender and mac_blender.is_file():
        blender = str(mac_blender)
    print(f"Blender: {blender}" if blender else "Blender: executable not found. Use SolidCraft snapshots for design previews.")
    print(f"Archive extraction: {shutil.which('bsdtar') or 'bsdtar not found; use a 7z archive utility.'}")
    cli = locate()
    print(f"SolidCraft CLI: {cli}" if cli else "CLI unavailable. Set SOLIDCRAFT_CLI or connect SolidCraft MCP separately.")
    print("Verify MCP from your client with inspect_design before editing.")

    if args.offline:
        print("Offline setup complete; starter asset downloads skipped.")
        return

    if not blender:
        print("Project folders ready; Blender starter downloads skipped. Rerun after installing Blender.")
        return

    assets = json.loads((ROOT / "tools" / "starter_assets.json").read_text(encoding="utf-8"))
    errors = []
    with ThreadPoolExecutor(max_workers=4) as pool:
        jobs = [pool.submit(download, asset) for asset in assets]
        for asset, job in zip(assets, jobs):
            try:
                print(job.result())
            except (OSError, ValueError) as exc:
                errors.append(f"{asset['path']}: {exc}")
    if errors:
        parser.exit(1, "Local setup ready; assets pending:\n" + "\n".join(errors) + "\n")
    print("Local setup and starter references ready.")


if __name__ == "__main__":
    main()
