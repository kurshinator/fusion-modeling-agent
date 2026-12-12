"""Build Claude's upload ZIP with a single skill folder at the archive root."""
import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill", nargs="?", default="solidcraft-modeling",
                        choices=("solidcraft-modeling", "blender-product-rendering", "solidcraft-preview"))
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    source = ROOT / ".claude" / "skills" / args.skill
    destination = args.output or ROOT / f"{args.skill}-skill.zip"
    destination.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(destination, "w", ZIP_DEFLATED) as package:
        package.write(ROOT / "LICENSE", Path(args.skill) / "LICENSE")
        for file in sorted(source.rglob("*")):
            if file.is_file() and file.suffix in {".md", ".json", ".py"}:
                package.write(file, file.relative_to(source.parent))
    print(destination)


if __name__ == "__main__":
    main()
