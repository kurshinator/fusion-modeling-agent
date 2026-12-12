"""Exercise the local CAD engine without touching the user's active design."""
import json
from math import isclose
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from solidcraft_cli import locate

ROOT = Path(__file__).resolve().parents[1]


def check(cli, *args, length=60):
    result = subprocess.run([cli, *args], check=True, stdout=subprocess.PIPE, text=True)
    bodies = json.loads(result.stdout)["bodies"]
    if len(bodies) != 1 or not bodies[0]["closed"]:
        raise ValueError("Expected one closed plate")
    box = bodies[0]["bbox"]
    sizes = [hi - lo for hi, lo in zip(box["max"], box["min"])]
    if len(sizes) != 3 or not all(isclose(a, b, abs_tol=1e-5)
                                  for a, b in zip(sizes, [length, 40, 4])):
        raise ValueError(f"Unexpected plate dimensions in mm: {sizes}")
    print(args[0], args[1], sizes, "mm")


def main():
    cli = locate()
    if not cli:
        raise SystemExit("Set SOLIDCRAFT_CLI to your SolidCraft CLI executable.")
    with TemporaryDirectory() as tmp:
        sc, step, png = [Path(tmp) / ("plate." + ext) for ext in ("sc", "step", "png")]
        check(cli, "run", ROOT / "examples/plate.json", "--param-check", "strict",
              "--save", sc, "--out", step)
        check(cli, "eval", sc, "--param", "plate_length=75 mm", length=75)
        check(cli, "eval", sc)
        check(cli, "eval", step)
        subprocess.run([cli, "snapshot", sc, "--out", png, "--width", "800",
                        "--height", "600", "--no-grid", "--no-axes"], check=True)
        if png.read_bytes()[:8] != b"\x89PNG\r\n\x1a\n":
            raise ValueError("Invalid snapshot")
        print("PASS: native rebuild, baseline, STEP round trip and PNG signature")


if __name__ == "__main__":
    main()
